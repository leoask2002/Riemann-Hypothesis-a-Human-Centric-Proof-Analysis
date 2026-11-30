"""Assemble the historical postscript and authenticate its local source links."""
import argparse
import hashlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUTS = ("comparison.md","earlier-window.md","phase-test.md")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--original-source",action="store_true")
    args = ap.parse_args()
    sources = json.loads((HERE / "source-register.json").read_bytes())
    chunks = []
    for i,name in enumerate(INPUTS):
        doc = (HERE / name).read_text(encoding="utf-8").strip()
        if i:
            doc = re.sub(r"^(#+) ", r"#\1 ",doc,flags=re.MULTILINE)
        doc = doc.replace("(../reconstruction-v3-1/window.md)", "([workspace reference])")
        chunks.append(doc)
    md = "\n\n".join(chunks) + "\n"
    output = HERE / "historical-comparisons.md"
    output.write_bytes(md.encode("utf-8"))
    assert Fraction(7,8) - Fraction(10499,12000) == Fraction(1,12000)
    assert Fraction(10499,12000) - Fraction(1,2) == Fraction(4499,12000)
    assert Fraction(11,12) > Fraction(7,8)
    pattern = r"https://github\.com/leanprover-community/riemann-hypothesis/blob/([^/]+)/src/([^\s)#]+)(?:#L(\d+)(?:-L(\d+))?)?"
    pins = sorted(set(re.findall(pattern,md)))
    assert pins and all(p[0] == sources["original_release"] for p in pins)
    if args.original_source:
        sys.path.insert(0, str(HERE.parent / "reconstruction-v3"))
        from inspect_release import lines
        for _,name,start,end in pins:
            text = lines(name)
            assert 1 <= int(start or 1) <= int(end or start or 1) <= len(text)
    print(json.dumps({"original_source_lines_reopened":args.original_source,
                      "pinned_RH_locations":len(pins),"parts":{k:digest(HERE / k) for k in INPUTS},
                      "combined_sha256":digest(output),"utf8_bytes":output.stat().st_size},indent=2))


if __name__ == "__main__":
    main()

