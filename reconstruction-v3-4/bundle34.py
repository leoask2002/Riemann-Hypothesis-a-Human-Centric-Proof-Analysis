"""Build and independently verify the edition 3.4 archive from an empty directory."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
ED="reconstruction-v3-4"
NAME="rh-historical-reconstruction-v3-4.zip"
BASE="reconstruction-v3-3/rh-historical-reconstruction-v3-3.zip"
COMP="reconstruction-v3-3-companion/noncritical.md"
FROZEN={BASE:"bf57c28f1c0d91d7637bc3592a7fdcf443aa7fbc697e65cef1d202d2719602ff",
        COMP:"ef1c194fb688c84eb1217c2957ac949a1a4b3cefd3095f004c190f1555a33903"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build():
    files={f:(ROOT/f).read_bytes() for f in FROZEN}
    assert all(sha(files[f])==d for f,d in FROZEN.items())
    files["README.md"]=(HERE/"REPLAY.md").read_bytes()
    for note in ("exceptional.md","absolute-height.md"):
        path="reconstruction-v3-4-companion/"+note
        files[path]=(ROOT/path).read_bytes()
        expected={"exceptional.md":"29bc25d1fd5d75082272cc70cb4e5f48cc52860970cdb35782607c1023cc30b5",
                  "absolute-height.md":"d81910b73d14144364cc987b2b67f7479bbff95b04bb9aed46b03f6d542dea81"}
        assert sha(files[path])==expected[note]
    for f in sorted(HERE.iterdir()):
        if f.suffix in {".md",".json",".gp",".py",".csv"} and f.name not in {
            "attachment-readback.json","notion-readback.json","extracted-replay.json",
        }:
            files[f"{ED}/{f.name}"]=f.read_bytes()
    manifest={"edition":"3.4","release":"40e56bab026552e089d7afcfeff08d2defb9c005",
              "frozen":FROZEN,"files":[{"path":f,"bytes":len(b),"sha256":sha(b)}
                                       for f,b in sorted(files.items())]}
    files["MANIFEST.json"]=(json.dumps(manifest,indent=2)+"\n").encode()
    with ZipFile(HERE/NAME,"w") as z:
        for f,b in sorted(files.items()):
            item=ZipInfo(f,(2026,11,30,0,0,0))
            item.compress_type=ZIP_DEFLATED
            item.external_attr=0o100644<<16
            z.writestr(item,b,compresslevel=9)


def unpack(path,root):
    with ZipFile(path) as z:
        rows=json.loads(z.read("MANIFEST.json"))["files"]
        assert len(z.namelist())==len(rows)+1
        assert set(z.namelist())=={r["path"] for r in rows}|{"MANIFEST.json"}
        for r in rows:
            p=PurePosixPath(r["path"])
            dest=(root/p).resolve()
            assert not p.is_absolute() and dest.is_relative_to(root)
            b=z.read(r["path"])
            assert sha(b)==r["sha256"] and len(b)==r["bytes"]
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(b)
    return len(rows)


def verify(path, gp=None):
    with TemporaryDirectory(prefix="rh34-") as tmp:
        root=Path(tmp).resolve()
        n=unpack(path,root)
        assert all(sha((root/f).read_bytes())==d for f,d in FROZEN.items())
        unpack(root/BASE,root)
        def run(script,*args):
            out=subprocess.run([sys.executable,"-X","utf8",str(root/script),*map(str,args)],
                               cwd=root,check=True,capture_output=True,encoding="utf-8")
            return json.loads(out.stdout)
        ledger=root/ED/"ledger.csv"
        before=ledger.read_text(encoding="utf-8")
        score=run(ED+"/build34.py")
        assert ledger.read_text(encoding="utf-8")==before
        checks=run(ED+"/replay34.py")
        assert all(checks["ledger"][k]==score[k] for k in ("operation","junction"))
        opts=["--gp",gp] if gp else []
        previous=run("reconstruction-v3-3/bundle33.py","--verify",root/BASE,*opts)
        if gp:
            job=subprocess.run([gp,"-fq",str(root/ED/"solvable-bernoulli.gp")],
                               stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=360)
            assert job.returncode==0 and not any("***" in s and "Warning:" not in s for s in job.stderr.splitlines()),job.stderr
            results=[json.loads(s) for s in job.stdout.splitlines() if s.strip().startswith("[")]
            assert results==[[7,3,0],[11,5,0],[77,22,0],[43,21,0],[301,102,0],[473,184,0],[3311,923,0]],results
            checks["new_pari_odd_characters"]=sum(row[1] for row in results)
            checks["new_pari_vanishing"]=sum(row[2] for row in results)
        return {"archive":path.name,"bytes":path.stat().st_size,"sha256":sha(path.read_bytes()),
                "edition_files":n,"identical_ledger":True,"checks":checks,
                "edition_33_verified":previous["sha256"],"edition_32_verified":previous["edition_32_verified"],
                "companion_verified":FROZEN[COMP],"previous_pari_runs":previous["checks"].get("independent_pari_scripts",0)}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify",type=Path)
    parser.add_argument("--receipt",type=Path)
    parser.add_argument("--gp", help="Optional PARI/GP 2.19.1 executable to repeat the six arithmetic checks.")
    args=parser.parse_args()
    if not args.verify:
        build()
    receipt=verify((args.verify or HERE/NAME).resolve(),args.gp)
    if args.receipt:
        args.receipt.write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(receipt))
