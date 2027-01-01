"""Cross-check the review totals against the archive and preserve the compatibility denominator."""
import csv,json,zipfile,sys
from pathlib import Path
import duckdb
from bridge import ZIPHASH,AUDIT
from paths import check

HERE=Path(__file__).resolve().parent

def read(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))

def run(work,out):
    if not __debug__:raise ValueError("Enable assertions")
    archive=AUDIT/"rh-backwards-audit.zip"
    check(archive,ZIPHASH)
    with zipfile.ZipFile(archive) as z:
        old=json.loads(z.read("graph-receipt.json"))
    nums=json.loads((out/"synthetic-checks.json").read_text())
    assert nums["typed_archived"]==[old["edge_kind_histogram"][str(i)] for i in (1,2,3)]
    db=duckdb.connect()
    db.sql("set threads=3;set memory_limit='4GB'")
    for name,file in [("t","env-tests"),("q","queue"),("p","credits"),("r","reconcile")]:
        db.read_parquet(str(out/(file+".parquet"))).create_view(name)
    db.read_parquet(str(work/"edges.parquet")).create_view("e")
    def one(s):return db.sql(s).fetchone()
    assert one("select count(*) from e where src_id=1336198 and dst_id=462921 and via='value'")== (1,)
    assert one("select count(*) from e where src_id=1336213 and dst_id=1336198 and via='value'")== (1,)
    assert list(one("select countif(f=1),countif(f=2),countif(f=3) from t"))==nums["typed_candidate"]
    assert one("""select countif(bad_distance),countif(bad_tie),countif(bad_mask),countif(bad_cut),countif(bad_body),
         countif(bad_explicit),countif(bad_explicit and explicit=2 and f=3),
         countif((bad_distance or bad_tie) and f=2),countif(explicit is not null and not successor) from t""")==(
         2,1,0,0,0,4,4,3,672)
    assert one("select count(*),count(f) from r")== (806998,806978)
    assert one("select count(*) from p")== (807309,)
    assert one("select countif(env_scope='pending') from q")== (345,)
    assert old["union_pairs"]-807309==7390336
    assert old["declarations_unassigned_to_operations"]-345==803183
    leads=read(HERE/"receipts/junction-review.csv")
    assert len(leads)==68
    new=read(HERE/"end-combined-uses.csv")+read(HERE/"j26-second-uses.csv")
    summaries=[]
    for key in sorted({r["junction"] for r in leads}):
        a,b=[r for r in leads if r["junction"]==key]
        assert a["target_test"]==b["target_test"] and a["local"]==b["local"]
        whole=[r for r in new if r["id"]==key and r["assessment"]=="W"]
        local=[r for r in new if r["id"]==key and r["assessment"]=="C"]
        summaries.append(dict(id=key,local=a["local"],target_test=a["target_test"],old_leads=2,
            new_whole=len(whole),new_constituents=len(local),
            whole_sources=" ".join(r["application"] for r in whole),independent="unverified",
            limitation="Exterior exclusion only. No inference of RH from all characters." if whole else
              "No new whole placement at this scope in this review."))
    assert len(summaries)==34 and sum(r["local"]=="derived" for r in summaries)==28
    assert [(r["id"],r["new_whole"]) for r in summaries if r["new_whole"]]==[("J26",2)]
    with (out/"env-junctions.csv").open("w",newline="") as stream:
        w=csv.DictWriter(stream,fieldnames=list(summaries[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(summaries)
    print("Checked typed totals, remaining work, both diagAll links and 34 compatibility tests")

if __name__=="__main__":run(*map(Path,sys.argv[1:]))
