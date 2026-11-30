"""Package the new reports with the exact immutable v3 archive and verify both."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
BASE = "reconstruction-v3/rh-historical-reconstruction-v3.zip"
TARGET = "rh-historical-reconstruction-v3-1.zip"
BASE_HASH = "b8b6294933dd685f983d26064a041bdc62045499fa776f8c57c4206f43147098"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(z):
    m = json.loads(z.read("MANIFEST.json"))
    assert set(z.namelist()) == {r["path"] for r in m["files"]} | {"MANIFEST.json"}
    for r in m["files"]:
        b = z.read(r["path"])
        assert len(b) == r["bytes"] and sha(b) == r["sha256"], r["path"]
    return len(m["files"])


def build():
    files = {BASE:(HERE.parent/BASE).read_bytes()}
    assert sha(files[BASE]) == BASE_HASH
    for path in sorted(HERE.iterdir()):
        if path.is_file() and path.suffix in {".md",".py",".json",".csv"} and path.name not in {
                "attachment-readback.json","extracted-replay.json"}:
            files["reconstruction-v3-1/"+path.name] = path.read_bytes()
    files["README.md"] = (HERE/"REPLAY.md").read_bytes()
    cone = "reconstruction-v3-1/cone-replay/cone-receipt.json"
    files[cone] = (HERE.parent/cone).read_bytes()
    m = {"edition":"3.1","release":PIN,"previous_archive_sha256":BASE_HASH,
         "files":[{"path":p,"bytes":len(b),"sha256":sha(b)} for p,b in sorted(files.items())]}
    files["MANIFEST.json"] = (json.dumps(m,indent=2)+"\n").encode()
    with ZipFile(HERE/TARGET,"w") as z:
        for p,b in sorted(files.items()):
            item=ZipInfo(p,(2026,11,29,0,0,0))
            item.compress_type=ZIP_DEFLATED
            item.external_attr=0o100644<<16
            z.writestr(item,b,compresslevel=9)
    with ZipFile(HERE/TARGET) as z:
        print("Verified v3.1 manifest files:",verify(z))


def clean_replay(path):
    with TemporaryDirectory(prefix="rh31-") as tmp:
        root=Path(tmp)
        with ZipFile(path) as z:
            count=verify(z)
            z.extractall(root)
        with ZipFile(root/BASE) as z:
            prior=verify(z)
            z.extractall(root)
        def run(*args):
            return subprocess.run([sys.executable,"-X","utf8",*map(str,args)],cwd=root,
                    capture_output=True,text=True,encoding="utf-8",check=True).stdout.strip()
        score=root/"reconstruction-v3-1/scoreboard.json"
        before=json.loads(score.read_bytes())
        run("reconstruction-v3-1/build_crosswalk.py")
        assert before==json.loads(score.read_bytes())
        # CSV files are read as text because Windows and Unix may use different native newlines.
        for table in ("operations-v31","junctions-v31","open-crosswalk","additional-operations-v31"):
            name="reconstruction-v3-1/"+table+".csv"
            with ZipFile(path) as z:
                assert (root/name).read_text(encoding="utf-8-sig").splitlines()==z.read(name).decode("utf-8-sig").splitlines()
        new=run("reconstruction-v3-1/replay.py","--ledger")
        old=json.loads(run("reconstruction-v3/check_v3.py"))
        samples=json.loads(run("reconstruction-v3-1/sample_window.py"))
        assert samples==json.loads((root/"reconstruction-v3-1/sample-window.json").read_bytes())
        return {"sha256":sha(path.read_bytes()),"bytes":path.stat().st_size,"edition_files":count,
                "frozen_files":prior,"v31_controls":new,"v3_negative_controls":old["negative_controls"],
                "sample_receipt_identical":True}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify",type=Path)
    parser.add_argument("--receipt",type=Path)
    args=parser.parse_args()
    if args.verify:
        proof=clean_replay(args.verify.resolve())
        if args.receipt:
            args.receipt.write_text(json.dumps(proof,indent=2)+"\n",encoding="utf-8")
        print(json.dumps(proof))
    else:
        build()
