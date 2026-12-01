"""Check five axiom lists, either from a published receipt or a local original build."""
import argparse
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TARGETS = ("riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
           "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive")
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
ORIGINAL = "40e56bab026552e089d7afcfeff08d2defb9c005"


def check_report(text):
    matches = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", text)
    for name in TARGETS:
        hits = [set(v.strip() for v in values.split(",")) for found, values in matches if found == name]
        if hits != [ALLOWED]:
            raise ValueError(f"Missing, duplicate or unexpected axiom report for {name}: {hits}")
    print("Five target axiom lists match propext, Classical.choice and Quot.sound.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--log", type=Path, help="inspect an existing receipt")
    group.add_argument("--build", action="store_true", help="build the pinned original locally and inspect its exports")
    args = parser.parse_args()
    if args.log:
        check_report(args.log.read_text(encoding="utf-8"))
        return
    checkout = ROOT / "lean/original"
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout, text=True).strip()
    if head != ORIGINAL or subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=checkout):
        raise ValueError("A clean tracked checkout of the pinned original is required.")
    subprocess.run(["lake", "build", "Main"], cwd=checkout, check=True)
    report = subprocess.check_output(["lake", "env", "lean", str(ROOT / "lean/CheckEndpoints.lean")],
                                     cwd=checkout, text=True, encoding="utf-8")
    print(report)
    check_report(report)


if __name__ == "__main__":
    main()
