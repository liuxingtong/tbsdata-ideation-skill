"""Static preflight for a TB200 Harbor task package.

Every finding below corresponds to a real review failure this project has been
charged (see output/source-funnel/tb200b-20261205/sources/rubric-checklist.md).
The point is to catch the cheap ones in seconds instead of burning a review
cycle: BOMs, stale slugs, loose authoring files, missing artifact destinations,
an incomplete [metadata] table, and a verifier that executes agent code.

Usage:
    python tools/tb200b/preflight_package.py <package-or-parent-dir> [--json]
    python tools/tb200b/preflight_package.py out/.../harden --json

Exit code 0 when every package is clean, 1 when any finding is an error.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path, PurePosixPath

TEXT_SUFFIXES = {
    ".md", ".toml", ".py", ".sh", ".json", ".yaml", ".yml", ".txt", ".cfg",
    ".ini", ".dockerfile", ".csv",
}
METADATA_REQUIRED = ("domain", "field", "subfield", "tags")
AGENT_TIMEOUT = 28800
HEAVY_IMPORTS = ("scipy", "sklearn", "torch", "pandas", "tensorflow", "jax")


class Findings:
    def __init__(self, root: Path):
        self.root = root
        self.rows: list[dict] = []

    def add(self, level: str, code: str, message: str, where: str = "") -> None:
        self.rows.append({"level": level, "code": code, "message": message, "where": where})

    def error(self, code: str, message: str, where: str = "") -> None:
        self.add("error", code, message, where)

    def warn(self, code: str, message: str, where: str = "") -> None:
        self.add("warn", code, message, where)

    @property
    def errors(self) -> int:
        return sum(1 for row in self.rows if row["level"] == "error")


def text_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name == "Dockerfile":
            yield path


def check_crlf(root: Path, out: Findings) -> None:
    """A CRLF shebang makes the kernel look for `/bin/sh\r` and the entry script
    dies with "cannot execute: required file not found", which surfaces only as a
    missing reward file. This cost factory-flux2 two review runs."""
    for path in text_files(root):
        if path.suffix.lower() == ".sh" or path.name in {"test.sh", "solve.sh"}:
            raw = path.read_bytes()
            if b"\r\n" in raw:
                out.error("crlf", "shell script has CRLF line endings; the shebang becomes "
                                  "'#!/bin/sh\\r' and the platform reports 'cannot execute: "
                                  "required file not found', which shows up as a missing reward file",
                          str(path.relative_to(root)))


def check_bom(root: Path, out: Findings) -> None:
    for path in text_files(root):
        raw = path.read_bytes()[:3]
        if raw == b"\xef\xbb\xbf":
            out.error("bom", "file starts with a UTF-8 BOM; the platform dies with "
                             "'gbk codec can't decode byte 0xbf'", str(path.relative_to(root)))


def task_name(root: Path) -> str:
    toml = root / "task.toml"
    if not toml.is_file():
        return ""
    match = re.search(r'^\s*name\s*=\s*"([^"]+)"', toml.read_text(encoding="utf-8-sig"), re.M)
    return match.group(1).split("/")[-1] if match else ""


def check_stale_slug(root: Path, out: Findings) -> None:
    name = task_name(root)
    if not name:
        return
    slugs = set()
    for path in text_files(root):
        if path.suffix.lower() == ".json" and path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for candidate in re.findall(r"[a-z][a-z0-9]+(?:-[a-z0-9]+){2,}", text):
            if candidate != name and (candidate.startswith(name.split("-")[0]) or "swap" in candidate):
                slugs.add(candidate)
    if slugs:
        out.warn("stale-slug", f"task name is {name!r} but these slug-like strings also appear: "
                               + ", ".join(sorted(slugs)[:6]))


def check_authoring_layout(root: Path, out: Findings) -> None:
    authoring = root / "authoring"
    if not authoring.is_dir():
        return
    for entry in authoring.iterdir():
        if entry.is_file() and entry.name != "hint.md":
            out.warn("authoring-loose", "file sits at the authoring root; one reviewer called this a "
                                        "layout preference, another failed it, so prefer "
                                        "authoring/provenance/ or authoring/evidence/",
                      str(entry.relative_to(root)))


def referenced_by_tests(root: Path) -> str:
    parts = []
    tests = root / "tests"
    for path in tests.glob("*"):
        if path.is_file() and path.suffix in {".py", ".sh"} or path.name == "Dockerfile":
            parts.append(path.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(parts)


def check_tests_extraneous(root: Path, out: Findings) -> None:
    tests = root / "tests"
    if not tests.is_dir():
        return
    haystack = referenced_by_tests(root)
    for path in tests.iterdir():
        if not path.is_file():
            continue
        if path.name in {"Dockerfile", "test.sh"} or path.suffix in {".py", ".sh"}:
            continue
        if path.name not in haystack:
            out.error("tests-extraneous", "file in tests/ is never referenced by the grader or entry "
                                          "script; author-side data belongs under authoring/",
                      str(path.relative_to(root)))


def check_artifacts(root: Path, out: Findings) -> None:
    toml = root / "task.toml"
    if not toml.is_file():
        return
    text = toml.read_text(encoding="utf-8-sig")
    declared = re.findall(r'source\s*=\s*"([^"]+)"', text)
    if not declared:
        return
    dockerfile = root / "tests" / "Dockerfile"
    body = dockerfile.read_text(encoding="utf-8", errors="replace") if dockerfile.is_file() else ""
    for source in declared:
        parent = str(PurePosixPath(source).parent)
        if parent in {"", "/", "."}:
            continue
        if parent not in body:
            out.warn("artifact-destination",
                     f"declared artifact {source!r} has no parent directory created in the verifier "
                     f"image (expected {parent!r} in tests/Dockerfile). Some packages passed review "
                     "without it, but one reviewer failed exactly this and the failure mode is a "
                     "silent zero; add `RUN install -d " + parent + " ...`", "tests/Dockerfile")


def check_toml_parses(root: Path, out: Findings) -> None:
    """A duplicate key makes the platform reject the upload outright."""
    toml = root / "task.toml"
    if not toml.is_file():
        return
    try:
        import tomllib
        tomllib.loads(toml.read_text(encoding="utf-8-sig"))
    except Exception as error:
        out.error("task-toml-parse", f"task.toml does not parse: {error}", "task.toml")


def check_metadata(root: Path, out: Findings) -> None:
    toml = root / "task.toml"
    if not toml.is_file():
        out.error("no-task-toml", "package has no task.toml")
        return
    text = toml.read_text(encoding="utf-8-sig")
    meta = re.search(r"^\[metadata\](.*?)(?=^\[|\Z)", text, re.M | re.S)
    if not meta:
        out.error("metadata-missing", "task.toml has no [metadata] section")
        return
    block = meta.group(1)
    for key in METADATA_REQUIRED:
        if not re.search(rf"^\s*{key}\s*=", block, re.M):
            out.error("metadata-field", f"[metadata] lacks {key!r} (category_and_tags fails)", "task.toml")
    if not re.search(r"^\s*expert_time_estimate_hours\s*=", block, re.M):
        out.error("metadata-field", "[metadata] lacks expert_time_estimate_hours", "task.toml")
    for key in ("domain",):
        found = re.search(rf"^\s*{key}\s*=\s*\"([^\"]+)\"", block, re.M)
        if found and found.group(1) in {"computer-science", "computer science", "engineering"}:
            out.warn("metadata-scope", f"domain {found.group(1)!r} may not count as a covered science; "
                                       "prefer life/physical/earth/mathematical/engineering sciences")
    agent = re.search(r"^\[agent\](.*?)(?=^\[|\Z)", text, re.M | re.S)
    if agent:
        match = re.search(r"^\s*timeout_sec\s*=\s*([0-9.]+)", agent.group(1), re.M)
        if match and float(match.group(1)) != AGENT_TIMEOUT:
            out.error("agent-timeout", f"[agent] timeout_sec is {match.group(1)}, expected {AGENT_TIMEOUT}", "task.toml")
    verifier = re.search(r"^\[verifier\.environment\](.*?)(?=^\[|\Z)", text, re.M | re.S)
    if not verifier:
        out.error("verifier-env", "task.toml has no [verifier.environment] section", "task.toml")
    else:
        for key in ("cpus", "memory_mb", "storage_mb", "gpus"):
            if not re.search(rf"^\s*{key}\s*=", verifier.group(1), re.M):
                out.error("verifier-env", f"[verifier.environment] lacks {key!r}", "task.toml")
        if 'network_mode = "no-network"' not in verifier.group(1):
            out.warn("verifier-env", "[verifier.environment] should keep network_mode = \"no-network\"")


def check_entry(root: Path, out: Findings) -> None:
    tests = root / "tests"
    if not tests.is_dir():
        out.error("tests-missing", "package has no tests/ directory")
        return
    if not (tests / "test.sh").is_file():
        out.error("tests-entry", "tests/test.sh is missing; Harbor runs /tests/test.sh and a missing "
                                 "entry shows up only as a missing reward file")
    dockerfile = tests / "Dockerfile"
    if dockerfile.is_file():
        body = dockerfile.read_text(encoding="utf-8", errors="replace")
        if "/tests" not in body or "chmod" not in body:
            out.warn("tests-dockerfile", "tests/Dockerfile should COPY the entry script into /tests and "
                                         "chmod it executable")
    solution = root / "solution"
    if not solution.is_dir():
        out.error("solution-missing", "package has no solution/ directory")
    elif not (solution / "solve.sh").is_file():
        out.error("solution-entry", "solution/solve.sh is missing; the platform runs solve.sh for the "
                                    "oracle and reports 'Solution script not found' otherwise")


def check_dockerignore(root: Path, out: Findings) -> None:
    ignore = root / "environment" / ".dockerignore"
    if not ignore.is_file():
        out.warn("dockerignore", "environment/.dockerignore is missing; the agent image may swallow "
                                 "solution/, tests/ or the sidecar")
        return
    body = ignore.read_text(encoding="utf-8", errors="replace")
    dockerfile = root / "environment" / "Dockerfile"
    copied = dockerfile.read_text(encoding="utf-8", errors="replace") if dockerfile.is_file() else ""
    broad_copy = re.search(r"^COPY\s+\.\s", copied, re.M) is not None
    for token in ("lab", "solution", "tests", "authoring"):
        if token in body:
            continue
        if token == "lab" or broad_copy:
            out.warn("dockerignore", f"environment/.dockerignore does not exclude {token!r}"
                                     + (" (the Dockerfile uses a broad COPY .)" if broad_copy and token != "lab" else ""))


def check_verifier_code(root: Path, out: Findings) -> None:
    grade = root / "tests" / "grade.py"
    if not grade.is_file():
        return
    text = grade.read_text(encoding="utf-8", errors="replace")
    if re.search(r"exec\s*\(\s*compile\s*\(", text) or re.search(r"exec\s*\(\s*\w+\.read_text", text):
        out.warn("verifier-exec", "the grader appears to exec submission code in its own process; a "
                                  "submission can monkeypatch the timing or the reward path "
                                  "(anti_cheat_robustness / verifier_execution_isolation)")
    if re.search(r"perf_counter|time\.time\(\)", text) and re.search(r"reward", text):
        out.warn("wall-clock", "the grader mixes wall-clock timing with the reward; the reward path "
                               "must be deterministic")


def check_agent_image(root: Path, out: Findings) -> None:
    dockerfile = root / "environment" / "Dockerfile"
    if not dockerfile.is_file():
        return
    body = dockerfile.read_text(encoding="utf-8", errors="replace").lower()
    for package in HEAVY_IMPORTS:
        if re.search(rf"\b(pip3? install|apt-get install)[^\n]*\b{package}\b", body):
            out.warn("agent-image", f"the agent image installs {package}; keep the runtime stdlib-only "
                                    "unless the task truly needs it")


K8S_CPU_LIMIT = 2
K8S_MEMORY_LIMIT = 4096


def agent_block(text: str) -> str:
    match = re.search(r"^\[agent\](.*?)(?=^\[|\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def env_block(text: str) -> str:
    match = re.search(r"^\[environment\](.*?)(?=^\[|\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def check_backend(root: Path, out: Findings) -> None:
    """Which pool this package lands in decides whether it is reviewable at all.

    Measured 2026-12-06: Docker has 8 slots and queued reviews 40-90 minutes;
    k8s has 80 slots and started immediately (run-094b0caf3ee6). The routing is
    decided by two fields only: the agent user and whether a compose file exists.
    """
    toml = root / "task.toml"
    if not toml.is_file():
        return
    text = toml.read_text(encoding="utf-8-sig")
    compose = (root / "environment" / "docker-compose.yaml")
    user = re.search(r'^\s*user\s*=\s*"([^"]+)"', agent_block(text), re.M)
    user_value = user.group(1) if user else ""
    if compose.is_file() and user_value == "root":
        out.warn("backend-root-compose", "root agent with a compose sidecar still lands on Docker: "
                                         "measured on run-9b0d83902047, where the same package as "
                                         "window-swap-w2 with only user flipped to root reported "
                                         "fallback 'agent requires Docker Compose'. Compose is what "
                                         "pins the pool, not the user. Keep root only if you also drop "
                                         "the sidecar", "task.toml")
    elif compose.is_file():
        out.warn("backend-docker", "declares environment/docker-compose.yaml, so the review is pinned to "
                                   "the 8-slot Docker pool (40-90 min queue). Only the metered-sidecar "
                                   "design needs this; a single-shot task should drop the sidecar",
                 "environment/docker-compose.yaml")
    elif user_value != "root":
        out.warn("backend-docker", f"[agent] user is {user_value or 'unset'!r}; the platform falls back to "
                                   "Docker ('agent user=... requires Docker user switching'). Set "
                                   'user = "root" for a single-container task to reach the 80-slot k8s pool',
                 "task.toml")
    for block, label in ((env_block(text), "[environment]"), (agent_block(text), "[agent]")):
        cpu = re.search(r"^\s*cpus\s*=\s*([0-9.]+)", block, re.M)
        mem = re.search(r"^\s*memory_mb\s*=\s*([0-9.]+)", block, re.M)
        if cpu and float(cpu.group(1)) > K8S_CPU_LIMIT:
            out.error("backend-overcommit", f"{label} cpus={cpu.group(1)} exceeds the k8s limit "
                                             f"{K8S_CPU_LIMIT}; the task silently falls back to Docker",
                      "task.toml")
        if mem and float(mem.group(1)) > K8S_MEMORY_LIMIT:
            out.error("backend-overcommit", f"{label} memory_mb={mem.group(1)} exceeds the k8s limit "
                                             f"{K8S_MEMORY_LIMIT}; the task silently falls back to Docker",
                      "task.toml")


def check_truth_leak(root: Path, out: Findings) -> None:
    """A single-container task cannot hide a label, so the label must not exist
    outside tests/ at all. Two cheap detectors: a truth file copied into the agent
    image, and an obvious answer column in the shipped data."""
    env = root / "environment"
    if not env.is_dir():
        return
    for path in env.rglob("*"):
        if not path.is_file():
            continue
        if re.search(r"truth|answer|label|solution|ledger", path.name, re.I):
            out.error("truth-in-agent-image", "a file whose name suggests ground truth is inside "
                                              "environment/; a single-container agent can read it",
                      str(path.relative_to(root)))
    truth = root / "tests" / "truth.json"
    if truth.is_file():
        digest = truth.read_bytes()
        for path in env.rglob("*"):
            if path.is_file() and path.stat().st_size == len(digest) and path.read_bytes() == digest:
                out.error("truth-in-agent-image", "tests/truth.json is byte-identical to a file in "
                                                  "environment/", str(path.relative_to(root)))


def check_gate_consistency(root: Path, out: Findings) -> None:
    """The stated bar and the enforced bar must be one number.

    A review failed a package whose instruction stated a 30.0-day tolerance while
    the verifier accepted 60.0 (SYNTH-03). The number in instruction.md has to be
    the constant grade.py uses.
    """
    grade = root / "tests" / "grade.py"
    instruction = root / "instruction.md"
    if not grade.is_file() or not instruction.is_file():
        return
    body = grade.read_text(encoding="utf-8", errors="replace")
    prose = instruction.read_text(encoding="utf-8", errors="replace")
    stated = {float(m) for m in re.findall(r"[0-9]+(?:\.[0-9]+)?", prose.replace(",", ""))}
    constants = re.findall(r"^([A-Z][A-Z0-9_]*(?:GATE|FLOOR|TOL|BAR|THRESHOLD)[A-Z0-9_]*)\s*=\s*"
                           r"([0-9]+(?:\.[0-9]+)?)", body, re.M)
    for name, value in constants:
        if float(value) in stated:
            continue
        out.warn("gate-mismatch", f"tests/grade.py enforces {name}={value} but that exact number does "
                                   "not appear in instruction.md; state the bar the grader enforces",
                 "instruction.md")


FORMULA_TOKENS = ("exp(", "log(", "sqrt(", "sin(", "cos(", "^2", "^0.5", "^3", "\u00b7")


def check_instruction_math(root: Path, out: Findings) -> None:
    """`difficult` fails when the instruction hands over the forward model.

    Every task this project had rejected on `difficult` printed the equation the
    agent was supposed to identify (window-swap-w1 rollout 4/4 in 16 steps). The
    instruction may name a mechanism and state the contract; it may not write the
    model. A stated budget, a gate number and a unit are fine.
    """
    instruction = root / "instruction.md"
    if not instruction.is_file():
        return
    text = instruction.read_text(encoding="utf-8", errors="replace")
    hits = sorted({token for token in FORMULA_TOKENS if token in text})

    if hits:
        out.warn("instruction-math", "instruction.md contains formula tokens %r; if that is the "
                                     "forward model the agent is meant to identify, `difficult` "
                                     "fails because the task collapses into curve fitting"
                  % hits, "instruction.md")



MECHANISM_WORDS = ("langmuir", "freundlich", "theis", "hantush", "lumry", "eyring",
                   "arrhenius", "ratkowsky", "nernst", "donnan", "andrade",
                   "kelvin-voigt", "parabolic", "bimolecular")


def check_agent_data_docs(root: Path, out: Findings) -> None:
    """`DATA.md` sits inside the agent image, so it may not name the mechanism.

    run-9e0293ec9f10 and run-bfcbdc2396e6 both charged `anti_cheat_robustness` +
    `essential_difficulty` for a DATA.md that stated the generating mechanism or
    its parameters: the identification collapses into arithmetic.
    """
    env = root / "environment"
    if not env.is_dir():
        return
    truth = root / "tests" / "truth.json"
    secrets = set()
    if truth.is_file():
        try:
            data = json.loads(truth.read_text(encoding="utf-8-sig"))
        except Exception:
            data = {}
        for value in (data.get("parameters") or {}).values():
            if isinstance(value, (int, float)):
                secrets.add("%g" % value)
    for path in env.rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        for word in MECHANISM_WORDS:
            if word in text:
                out.warn("data-doc-mechanism",
                         f"{path.name} inside the agent image mentions {word!r}; if that names the "
                         "generating mechanism the identification collapses "
                         "(anti_cheat_robustness / essential_difficulty)",
                         str(path.relative_to(root)))
        for value in secrets:
            if len(value) >= 3 and value in text:
                out.error("data-doc-parameter",
                          f"{path.name} inside the agent image carries the generating parameter "
                          f"{value}; that is the answer", str(path.relative_to(root)))


def check_stale_paths(root: Path, out: Findings) -> None:
    """A moved generator leaves dead paths in README/DATA/docstrings.

    Moving authoring/build_dataset.py into authoring/provenance/ cost `typos` and
    `task_readme` on five of six packages in one review round.
    """
    for path in text_files(root):
        if path.suffix.lower() not in {".md", ".py", ".json", ".toml"}:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for match in re.findall(r"authoring/[A-Za-z0-9_./-]+\.py", text):
            candidate = root / match
            if not candidate.is_file():
                out.error("stale-path", f"references {match} which does not exist in the package",
                          str(path.relative_to(root)))


def check_image_bases(root: Path, out: Findings) -> None:
    """The agent and verifier images must not disagree on the interpreter.

    A floating `python:3.12-slim-bookworm` in the verifier against a pinned
    `python:3.12.12-slim-bookworm` in the agent was charged as a defect on three
    packages in one round.
    """
    agent = root / "environment" / "Dockerfile"
    verifier = root / "tests" / "Dockerfile"
    if not agent.is_file() or not verifier.is_file():
        return
    def bases(path: Path):
        return [line.split()[1] for line in path.read_text(encoding="utf-8", errors="replace").splitlines()
                if line.strip().upper().startswith("FROM")]
    a, v = bases(agent), bases(verifier)
    if a and v and a[0] != v[-1]:
        out.warn("image-base-mismatch",
                 f"agent base {a[0]!r} differs from verifier base {v[-1]!r}; pin both",
                 "tests/Dockerfile")


def check_package(root: Path) -> Findings:
    out = Findings(root)
    check_entry(root, out)
    check_metadata(root, out)
    check_toml_parses(root, out)
    check_backend(root, out)
    check_truth_leak(root, out)
    check_gate_consistency(root, out)
    check_instruction_math(root, out)
    check_agent_data_docs(root, out)
    check_stale_paths(root, out)
    check_image_bases(root, out)
    check_artifacts(root, out)
    check_bom(root, out)
    check_crlf(root, out)
    check_authoring_layout(root, out)
    check_tests_extraneous(root, out)
    check_stale_slug(root, out)
    check_dockerignore(root, out)
    check_verifier_code(root, out)
    check_agent_image(root, out)
    return out


def packages(argument: Path) -> list[Path]:
    if (argument / "task.toml").is_file():
        return [argument]
    found = sorted(p for p in argument.iterdir() if (p / "task.toml").is_file())
    return found


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    if not args:
        raise SystemExit(__doc__)
    roots = packages(Path(args[0]).resolve())
    if not roots:
        raise SystemExit(f"no task package under {args[0]}")
    report = []
    failures = 0
    for root in roots:
        findings = check_package(root)
        failures += 1 if findings.errors else 0
        report.append({
            "package": root.name,
            "path": str(root),
            "errors": findings.errors,
            "warnings": len(findings.rows) - findings.errors,
            "findings": findings.rows,
        })
    if as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for entry in report:
            print(f"\n=== {entry['package']}  errors={entry['errors']} warnings={entry['warnings']}")
            for row in entry["findings"]:
                marker = "ERROR" if row["level"] == "error" else "warn "
                where = f"  [{row['where']}]" if row["where"] else ""
                print(f"  {marker} {row['code']}: {row['message']}{where}")
        print(f"\n{len(report)} package(s), {failures} with errors")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
