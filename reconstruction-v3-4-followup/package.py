"""Package and replay the edition 3.4a addendum against the frozen 3.4 archive."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
ED=HERE.name
BASE="reconstruction-v3-4/rh-historical-reconstruction-v3-4.zip"
DIGEST="2bda7316f1a95adc8a75489384775cb696447801731170df457e1e1eddb48323"
NAME="rh-historical-reconstruction-v3-4a.zip"
NOTES=("adjoint-seven.md","prime-449.md","monomial.md","common-miss.md","outcome.md")
JOBS=("adjoint-seven.gp","ordinary-prime.gp")

def digest(b):
    return hashlib.sha256(b).hexdigest()

def ledger(archive):
    with ZipFile(archive) as z:
        data=z.read("reconstruction-v3-4/ledger.csv").decode("utf-8")
    rows=list(csv.DictReader(io.StringIO(data)))
    assert len(rows)==len({r["id"] for r in rows})==100
    for row in rows:
        row["v34a"]=row["v34"]
        row["v34a_evidence"]=""
        row["v34a_scope"]="Edition 3.4 disposition retained."
        if row["id"] in ("G13","G14","J09","J14","G17","J16"):
            row["v34a_evidence"]="adjoint-seven.md|prime-449.md|monomial.md|common-miss.md"
            row["v34a_scope"]=("Positive K=Q(sqrt(-11)), N=602, prime 19, e=6 mod 18: "
                "four admitted rank-three adjoints pay on 2940/3780 abelian classes. An ordinary "
                "rank-two witness pays on a further Frobenius class containing 449. In each of 210 abelian "
                "coordinates a refinement misses every type II and the four adjoint families. Cubic algebraic "
                "Hecke induction fails the requisite local flag. Universal trace and host bounds remain open.")
    buf=io.StringIO(newline="")
    writer=csv.DictWriter(buf,fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode("utf-8")

def graph():
    sys.path.insert(0,str(ROOT/"reconstruction-v3-4"))
    import replay34
    replay34.HERE=HERE
    replay34.ANCHORS={499775,488587,471191,500724,500723,500574}
    replay34.JOINS=[(499775,500724),(488587,499775),(500724,500574),(500723,500574)]
    d=replay34.compiled_routes()
    (HERE/"routes.json").write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")

def build():
    base=ROOT/BASE
    assert digest(base.read_bytes())==DIGEST
    (HERE/"ledger-3-4a.csv").write_bytes(ledger(base))
    paths=[BASE]+[ED+"/"+p for p in (*NOTES,*JOBS,"routes.json","package.py","ledger-3-4a.csv")]
    files={p:(ROOT/p).read_bytes() for p in paths}
    files["README.md"]=(HERE/"outcome.md").read_bytes()
    manifest={p:{"bytes":len(b),"sha256":digest(b)} for p,b in files.items()}
    files["MANIFEST.json"]=(json.dumps(manifest,indent=2)+"\n").encode()
    with ZipFile(HERE/NAME,"w") as z:
        for p,b in sorted(files.items()):
            item=ZipInfo(p,(2026,11,30,0,0,0))
            item.external_attr=0o100644<<16
            item.compress_type=ZIP_DEFLATED
            z.writestr(item,b,compresslevel=9)

def verify(archive,gp):
    with TemporaryDirectory(prefix="rh-34a-") as td:
        root=Path(td).resolve()
        with ZipFile(archive) as z:
            mf=json.loads(z.read("MANIFEST.json"))
            assert len(z.namelist())==len(mf)+1 and set(z.namelist())==set(mf)|{"MANIFEST.json"}
            for p,row in mf.items():
                rel=PurePosixPath(p)
                target=(root/rel).resolve()
                assert not rel.is_absolute() and target.is_relative_to(root)
                b=z.read(p)
                assert len(b)==row["bytes"] and digest(b)==row["sha256"]
                target.parent.mkdir(exist_ok=True,parents=True)
                target.write_bytes(b)
        base=root/BASE
        assert digest(base.read_bytes())==DIGEST
        assert ledger(base)==(root/ED/"ledger-3-4a.csv").read_bytes()
        routes=json.loads((root/ED/"routes.json").read_bytes())
        assert routes["pin"]=="40e56bab026552e089d7afcfeff08d2defb9c005"
        for name,entry in routes["paths"].items():
            path=entry["path"]
            if path:
                assert [path[0],path[-1]]==list(map(int,name.split(">"))) and len(path)==len(entry["type_body"])+1
        assert all(routes["paths"][f"500724>{t}"]["path"] for t in range(1022210,1022215))
        assert len(routes["locators"])>5
        # Verify the signed predecessor from its own authenticated replay script.
        with ZipFile(base) as z:
            script=root/"bundle34.py"
            script.write_bytes(z.read("reconstruction-v3-4/bundle34.py"))
        cmd=[sys.executable,"-X","utf8",str(script),"--verify",str(base)]
        if gp:
            cmd+=["--gp",gp]
        prev=json.loads(subprocess.run(cmd,check=True,capture_output=True,text=True).stdout)
        runs={}
        if gp:
            for f in JOBS:
                job=subprocess.run([gp,"-fq",str(root/ED/f)],stdin=subprocess.DEVNULL,
                                   capture_output=True,text=True,timeout=600)
                errors=[s for s in job.stderr.splitlines() if "***" in s and "Warning:" not in s]
                assert job.returncode==0 and not errors,(f,errors,job.stderr[-400:])
                lines=[s for s in job.stdout.splitlines() if s.strip()]
                if f==JOBS[0]:
                    assert "four adjoints: zero total/covered, three total/covered [2520, 2240, 1260, 700]" in lines
                    assert any("ratio orders [449, 1, [0, 6, 19], 1, 7, 0, [15, 15, 1, 6, 2, 6]]" in s for s in lines)
                    assert "common-miss abelian coordinates 210" in lines
                else:
                    assert any(s.startswith('["witness", t^2 + 4*t + 1, 13*z + 6, 12*z + 4, 30,') and s.endswith(", 1, 11]") for s in lines)
                    assert '["prime character", 11, 10, 1, 1, 1]' in lines
                runs[f]={"lines":lines,"sha256":digest(("\n".join(lines)+"\n").encode())}
        return {"edition":"3.4a","bytes":archive.stat().st_size,"sha256":digest(archive.read_bytes()),
                "rows":100,"derived_operations":60,"open_operations":5,"corrected_scope":1,
                "derived_junctions":28,"open_junctions":6,"conditional_exports":5,"fully_reconstructed_exports":0,
                "parent_hash":prev["sha256"],"parent_gp":prev.get("previous_pari_runs",0)+int("new_pari_odd_characters" in prev["checks"]),
                "new_gp":runs,"directed_path_tests":len(routes["paths"]),"source_locators":len(routes["locators"]),
                "covered_abelian_classes":2940,"all_abelian_classes":3780,"coordinates_with_an_excluded_refinement":210,
                "extra_lower_density_denominator":3780*(361**2-1)*(361**2-361)}

if __name__=="__main__":
    args=argparse.ArgumentParser()
    args.add_argument("--graph",action="store_true")
    args.add_argument("--verify",type=Path)
    args.add_argument("--gp")
    args.add_argument("--receipt",type=Path)
    opt=args.parse_args()
    if opt.graph:
        graph()
    if not opt.verify:
        build()
    receipt=verify((opt.verify or HERE/NAME).resolve(),opt.gp)
    if opt.receipt:
        opt.receipt.write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v if k!="new_gp" else list(v) for k,v in receipt.items()}))
