"""Check the boundary between what the agent sees and what only the grader sees.

Two directions fail, and they failed in opposite ways in this project:

  too much   a mechanism name or a held-out truth value is readable from the
             agent image (the review calls it a leak)
  too little the instruction leans on a document ("the certificate states ...")
             that is not in the agent image, so the task cannot be solved
             without guessing (stray-light lost exactly this way)

The agent-visible set is `instruction.md` plus everything under `environment/`,
minus the Dockerfile. Anything under `tests/`, `solution/` or `authoring/` is not
visible.

Usage
    python tools/tb200b/visibility_check.py <package-dir> [...] [--quiet]
Exit code 1 when any package has an error.
"""

import json
import re
import sys
from pathlib import Path

DOC_WORDS = {
    "certificate": ("certificate", "cert ", "coa"),
    "sop": ("sop",),
    "site sheet": ("site sheet", "well construction", "well-construction"),
    "datasheet": ("datasheet", "data sheet", "spec sheet"),
}
NUMBER = re.compile(r"(?<![\w.])-?\d+\.\d{3,}(?![\w])")
FILE_TOKEN = re.compile(r"[A-Za-z_][\w./-]*\.(csv|json|md|txt)")


def visible_files(pkg):
    files = [pkg / "instruction.md"] if (pkg / "instruction.md").is_file() else []
    env = pkg / "environment"
    if env.is_dir():
        for path in env.rglob("*"):
            if path.is_file() and path.suffix.lower() in {
                    ".md", ".csv", ".json", ".txt", ".yaml", ".yml"}:
                files.append(path)
    return [p for p in files if p.is_file()]


def read(path):
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""


def mechanism_names(pkg):
    """Names the task must not reveal, taken from the truth file and the model."""
    names = set()
    truth = pkg / "tests" / "truth.json"
    if truth.is_file():
        try:
            data = json.loads(read(truth))
        except json.JSONDecodeError:
            data = {}
        if isinstance(data, dict):
            for key in ("mechanism", "supported_mechanism", "truth"):
                value = data.get(key)
                if isinstance(value, str) and len(value) > 3:
                    names.add(value)
    models = pkg / "solution" / "models.py"
    if models.is_file():
        for match in re.finditer(r"[\"']([a-z][a-z0-9]+(?:-[a-z0-9]+){2,})[\"']",
                                 read(models)):
            names.add(match.group(1))
    return names


def truth_numbers(pkg):
    truth = pkg / "tests" / "truth.json"
    return set(NUMBER.findall(read(truth))) if truth.is_file() else set()


def check(pkg):
    errors, warnings = [], []
    files = visible_files(pkg)
    blob = {path: read(path) for path in files}

    # direction 1: the *supported* mechanism must not be derived from agent files.
    # Both candidate names may appear - the instruction has to name them so the
    # agent can answer "which one" - but the true label alone, or next to a
    # verdict word, gives the answer away.
    names = mechanism_names(pkg)
    if names:
        texts = [(p, t) for p, t in blob.items() if p.name != "instruction.md"]
        present = {n for n in names if any(n.lower() in t.lower() for _, t in texts)}
        verdict = re.compile(r"(supported|true|actual|correct|underlying)\s+mechanism",
                             re.I)
        for name in sorted(present):
            others = present - {name}
            if not others:
                warnings.append(f"agent-visible files name '{name}' but not the other "
                                f"candidate; it hints at the answer without stating it")
        for path, text in texts:
            if verdict.search(text):
                errors.append(f"{path.relative_to(pkg)} states which mechanism is "
                              f"supported")
    leaked = [token for token in truth_numbers(pkg)
              if any(token in text for text in blob.values())]
    if leaked:
        warnings.append("held-out values appear verbatim in agent-visible files: "
                        + ", ".join(sorted(leaked)[:5]))

    instruction_path = pkg / "instruction.md"
    instruction = (blob.get(instruction_path) or "").lower()

    # direction 2: a document the instruction leans on must actually be shipped
    data_dir = pkg / "environment" / "data"
    shipped = ([p.name.lower().replace("_", " ") for p in data_dir.rglob("*")]
               if data_dir.is_dir() else [])
    for label, words in DOC_WORDS.items():
        if not any(word in instruction for word in words):
            continue
        if not any(any(word in name for word in words) for name in shipped):
            errors.append(f"instruction leans on a {label} but environment/data "
                          f"ships no matching file")

    # direction 2b: a file the instruction names must actually ship
    quoted = set(re.findall(r"`([^`]{2,40})`", blob.get(instruction_path) or ""))
    env = pkg / "environment"
    shipped_names = {p.name for p in env.rglob("*")} if env.is_dir() else set()
    for token in sorted(quoted):
        if FILE_TOKEN.fullmatch(token):
            if token.split("/")[-1] not in shipped_names:
                warnings.append(f"instruction names '{token}' but no such file ships "
                                f"under environment/")
    return errors, warnings, len(files)


def main():
    quiet = "--quiet" in sys.argv
    targets = [a for a in sys.argv[1:] if not a.startswith("--")]
    bad = 0
    for target in targets:
        pkg = Path(target).resolve()
        errors, warnings, count = check(pkg)
        status = "FAIL" if errors else "ok"
        print(f"=== {pkg.name}: {status}  ({count} agent-visible files)")
        for item in errors:
            print(f"  ERROR   {item}")
        if not quiet:
            for item in warnings:
                print(f"  warn    {item}")
        bad += 1 if errors else 0
    print(f"{len(targets)} package(s), {bad} with errors")
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
