"""Render the measured calibration numbers into a package README.

The probe already records every number the review asks for - reference,
alternative, wrong-mechanism and best-constant error, plus the gate. Writing
them into the README used to be a hand copy, and a missed copy cost one review
round. This renders the same table from the same file, so the prose cannot drift
from the measurement.

Usage
    python tools/tb200b/render_docs.py <package-dir> [--check] [--show]

--check exits 1 when the rendered block would change the file, so a build step
        can refuse to ship a stale README.
"""

import json
import sys
from pathlib import Path

BEGIN = "<!-- BEGIN GENERATED:calibration -->"
END = "<!-- END GENERATED:calibration -->"
VERIFY_HEADING = "## Verification"


def load_controls(pkg):
    for rel in ("authoring/evidence/controls.json", "authoring/controls.json"):
        path = pkg / rel
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8")), rel
    raise SystemExit(f"no controls.json under {pkg}")


def ratios(controls):
    sep = controls.get("separation") or {}
    gate = controls.get("gate")
    if not gate:
        raise SystemExit("controls.json records no gate")
    rows = [
        ("reference", "the shipped reference solution", sep.get("reference_rmse")),
        ("alternative", "an independent correct solution", sep.get("alternative_rmse")),
        ("wrong mechanism", "the rejected mechanism, fitted just as well",
         sep.get("naive_rmse")),
        ("best constant", "one constant for every unknown", sep.get("constant_rmse")),
    ]
    out = []
    for label, what, value in rows:
        if value is None:
            out.append((label, what, None, None))
        else:
            out.append((label, what, value, value / gate))
    return out, gate, controls.get("noise")


def render(controls):
    rows, gate, noise = ratios(controls)
    lines = [
        BEGIN,
        "",
        f"Measured on the shipped data with a gate of **{gate:g}** "
        f"(single-reading noise {noise:g}). Every number below is written by "
        "`tools/tb200b/render_docs.py` from `authoring/evidence/controls.json`, "
        "not copied by hand, so it always matches the shipped control run.",
        "",
        "| route | what it represents | measured error | fraction of the gate | verdict |",
        "|---|---|---:|---:|---|",
    ]
    for label, what, value, frac in rows:
        if value is None:
            lines.append(f"| {label} | {what} | not recorded | - | - |")
            continue
        verdict = "passes" if frac <= 1.0 else "fails"
        lines.append(f"| {label} | {what} | {value:.4g} | {frac:.2f}x | {verdict} |")
    tight = [frac for _, _, _, frac in rows if frac is not None]
    if tight:
        lines += [
            "",
            f"The tightest correct route sits at {min(tight):.2f}x the gate and the "
            "cheapest wrong route at "
            f"{min([f for f in tight if f > 1.0], default=float('nan')):.2f}x, "
            "so the gate is not drawn around one implementation.",
        ]
    lines += ["", END, ""]
    return "\n".join(lines)


def apply(pkg, block, check_only=False, show=False):
    readme = pkg / "README.md"
    text = readme.read_text(encoding="utf-8")
    if BEGIN in text and END in text:
        head, rest = text.split(BEGIN, 1)
        _, tail = rest.split(END, 1)
    else:
        if VERIFY_HEADING not in text:
            raise SystemExit("README has no Verification section to anchor to")
        head, tail = text.split(VERIFY_HEADING, 1)
        head = head + VERIFY_HEADING
    # normalise the seam so a re-render is a byte-for-byte no-op
    new = head.rstrip("\n") + "\n\n" + block.strip("\n") + "\n\n" + tail.lstrip("\n")
    changed = new != text
    if show:
        print(block)
    if not check_only and changed:
        readme.write_text(new, encoding="utf-8")
    return changed


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit("usage: render_docs.py <package-dir> [--check] [--show]")
    pkg = Path(args[0]).resolve()
    controls, source = load_controls(pkg)
    block = render(controls)
    dry = "--check" in sys.argv or "--show" in sys.argv
    changed = apply(pkg, block, dry, "--show" in sys.argv)
    print(f"{pkg.name}: {'would change' if changed else 'already current'} "
          f"(source {source})")
    if "--check" in sys.argv and changed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
