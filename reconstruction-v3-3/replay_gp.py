"""Run the actual PARI source from the versioned notes and compare its output."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def replay(binary):
    results = {}
    with TemporaryDirectory(prefix="rh33-pari-") as tmp:
        for name in ("trace-search.gp", "detecting-primes.md", "trace-review.md",
                     "second-packet.md", "orbit-coverage.md", "composite-packet.gp"):
            source = (HERE / name).read_text(encoding="utf-8")
            code = source if name.endswith(".gp") else re.search(
                r"^\x60{3}gp\n(.*?)^\x60{3}", source, re.M | re.S).group(1)
            gpfile = Path(tmp) / "check.gp"
            gpfile.write_text(code.rstrip()+"\nquit;\n", encoding="utf-8")
            job = subprocess.run([binary, "-fq", str(gpfile)], stdin=subprocess.DEVNULL,
                                 capture_output=True, timeout=360, encoding="utf-8",
                                 errors="replace")
            errors = [s for s in job.stderr.splitlines() if "***" in s and "Warning:" not in s]
            if job.returncode or errors:
                raise RuntimeError(f"{name}: {job.stderr[-900:]}")
            lines = [s.strip() for s in job.stdout.splitlines() if s.strip()]
            expected = re.search(r"^\x60{3}text\n(.*?)^\x60{3}", source, re.M | re.S)
            if expected:
                assert lines == expected.group(1).strip().splitlines(), (name,lines)
            if name == "orbit-coverage.md":
                assert len(lines) == 17 and "[2, 2, 2]" in lines, lines
            if name == "second-packet.md":
                assert len(lines) == 2 and lines[0].startswith("[3, 43,") and lines[1].startswith("[31, 11,"), lines
            if name == "trace-search.gp":
                assert '["local dimension, ordinary rank", 2, 2]' in lines
            if name == "composite-packet.gp":
                assert lines == ["[[2, 19, 1], 32, 94, 7, 2, 2, x^2 + 1]"], lines
            results[name] = {"output_lines":len(lines),
                             "sha256":hashlib.sha256(("\n".join(lines)+"\n").encode()).hexdigest()}
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    data = json.dumps(replay(args.gp), indent=2)
    if args.receipt:
        args.receipt.write_text(data+"\n", encoding="utf-8")
    print(data)
