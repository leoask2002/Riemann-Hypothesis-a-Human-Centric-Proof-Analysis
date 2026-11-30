"""Build and independently verify the edition 3.3 archive from an empty directory."""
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
ED="reconstruction-v3-3"
NAME="rh-historical-reconstruction-v3-3.zip"
BASE="reconstruction-v3-2/rh-historical-reconstruction-v3-2.zip"
COMP="reconstruction-v3-2-postscript/rh-reconstruction-v3-2-historical-comparisons.zip"
FROZEN={BASE:"7d3be9d3d1e0e89677ac439a1a38b6b5d643b994af355602fec509032f22f9f7",
        COMP:"3acbf36a9b61e231f6a760200b11fbe717f3b47051db307a24510ad1685929b8"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build():
    files={f:(ROOT/f).read_bytes() for f in FROZEN}
    assert all(sha(files[f])==d for f,d in FROZEN.items())
    files["README.md"]=(HERE/"REPLAY.md").read_bytes()
    for f in sorted(HERE.iterdir()):
        if f.suffix in {".md",".json",".gp",".py",".csv"} and f.name not in {
            "attachment-readback.json","notion-readback.json","extracted-replay.json",
        }:
            files[f"{ED}/{f.name}"]=f.read_bytes()
    manifest={"edition":"3.3","release":"40e56bab026552e089d7afcfeff08d2defb9c005",
              "frozen":FROZEN,"files":[{"path":f,"bytes":len(b),"sha256":sha(b)}
                                       for f,b in sorted(files.items())]}
    files["MANIFEST.json"]=(json.dumps(manifest,indent=2)+"\n").encode()
    with ZipFile(HERE/NAME,"w") as z:
        for f,b in sorted(files.items()):
            item=ZipInfo(f,(2026,11,29,0,0,0))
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
    with TemporaryDirectory(prefix="rh33-") as tmp:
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
        score=run(ED+"/build33.py")
        assert ledger.read_text(encoding="utf-8")==before
        checks=run(ED+"/replay33.py","--ledger")
        assert all(checks["ledger"][k]==score[k] for k in ("operation","junction"))
        if gp:
            pari=run(ED+"/replay_gp.py","--gp",gp)
            assert pari==json.loads((root/ED/"pari-replay.json").read_bytes())
            checks["independent_pari_scripts"]=len(pari)
        previous=run("reconstruction-v3-2/bundle32.py","--verify",root/BASE)
        with ZipFile(root/COMP) as z:
            helper=root/"bundle_postscript.py"
            helper.write_bytes(z.read("bundle_postscript.py"))
        companion=run(helper.name,"--verify",root/COMP)
        return {"archive":path.name,"bytes":path.stat().st_size,"sha256":sha(path.read_bytes()),
                "edition_files":n,"identical_ledger":True,"checks":checks,
                "edition_32_verified":previous["sha256"],"companion_verified":companion["sha256"]}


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
