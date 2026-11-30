"""Read the small, pinned public proof wrapper and its dated submission records."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import urllib.request

HERE = Path(__file__).resolve().parent
REPO = "GTimG/QuasiRiemannTracker"
HEAD = "03a1e5ad0cab777969313090ee78b35d232ef355"
PATH = "submissions/2026-11-13-continuum-anchor/src/Candidate/Main.lean"
OTHER = "50a933d719e4adf2775fabe9774a53000dfea522"
CONTACT = "c74d855c3bdfceeee059501aea76c8b1627b9abd"
CONTACT_PATH = "submissions/2026-11-13-continuum-exact-contact/src/Candidate/Main.lean"
API = "https://api.github.com/repos/" + REPO


def read(url):
    req = urllib.request.Request(url, headers={"User-Agent": "historical-reconstruction-audit"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def collect():
    result = {}
    for num, sha in ((141,HEAD),(143,CONTACT),(144,OTHER)):
        pr = json.loads(read(f"{API}/pulls/{num}"))
        assert pr["head"]["sha"] == sha
        runs = json.loads(read(f"{API}/commits/{sha}/check-runs"))["check_runs"]
        result[str(num)] = {
            "head": sha, "pr_url": pr["html_url"], "created": pr["created_at"],
            "merged": pr["merged_at"],
            "bound": re.search(r"QRH-Bound:\s*([0-9]+/[0-9]+)", pr["body"])[1],
            "checks": sorted(({"name":r["name"], "conclusion":r["conclusion"],
                                "completed":r["completed_at"], "url":r["html_url"]} for r in runs),
                             key=lambda r:r["completed"] or ""),
        }
        if num == 143:
            result["143"]["exact"] = re.search(r"QRH-Exact:\s*([^\r\n]+)", pr["body"])[1]
    for num, sha, path in (("141",HEAD,PATH),("143",CONTACT,CONTACT_PATH)):
        raw=read(f"https://raw.githubusercontent.com/{REPO}/{sha}/{path}")
        result[num]["wrapper"] = raw
        result[num]["wrapper_path"] = path
        result[num]["wrapper_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    return result


def verify(data):
    a, b = data["141"], data["144"]
    assert a["head"]==HEAD and b["head"]==OTHER
    assert a["merged"]=="2026-11-13T08:28:53Z" and a["created"]=="2026-11-13T04:04:27Z"
    assert b["created"]=="2026-11-20T05:57:05Z"
    raw = a["wrapper"]
    assert hashlib.sha256(raw.encode()).hexdigest()==a["wrapper_sha256"]
    assert a["bound"] in raw and "[NeZero q]" in raw and "χ = 1 ∧ s = 1" in raw
    assert "Qrh.TwoSlot.AnchorContinuum.ClosestRational.bound" in raw
    assert any(r["name"]=="verify (continuum-anchor)" and r["conclusion"]=="success"
               and r["completed"]<"2026-11-14" for r in a["checks"])
    assert any(r["name"]=="verify (hailey-collet-cycle092)" and r["conclusion"]=="failure"
               for r in b["checks"])
    beta = Fraction(a["bound"])
    assert Fraction(b["bound"]) < beta < Fraction(10499,12000)
    assert Fraction(87,100)<beta
    assert Fraction("0.873345856106718") < beta < Fraction("0.873345856106719")
    assert Fraction("0.041482872900746") < (beta-Fraction(1,2))/9 < Fraction("0.041482872900747")
    c=data["143"]
    assert c["head"]==CONTACT and c["merged"]=="2026-11-15T22:38:11Z"
    assert c["bound"]==a["bound"] and "bound_isolated" in c["wrapper"] and "bound_le" in c["wrapper"]
    assert hashlib.sha256(c["wrapper"].encode()).hexdigest()==c["wrapper_sha256"]
    assert any(t["name"]=="verify (continuum-exact-contact)" and t["conclusion"]=="success"
               for t in c["checks"])
    coefficients = json.loads(re.search(r"root\((\[.*?\]),13/15,7/8\)", c["exact"])[1])
    def poly(t):
        v=0
        for a in reversed(coefficients):
            v=a+v*t
        return v
    assert poly(Fraction("0.873345856106718"))*poly(beta)<0
    return {"verified_historical_submissions":[141,143], "unadmitted_submission":144,
            "beta_rounded_outwards": "0.873345856106719",
            "threshold_epsilon_upper_bound": "0.041482872900747",
            "wrapper_sha256":a["wrapper_sha256"]}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fetch",action="store_true")
    args=p.parse_args()
    f=HERE/"earlier-records.json"
    if args.fetch:
        f.write_text(json.dumps(collect(),indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(verify(json.loads(f.read_bytes()))))
