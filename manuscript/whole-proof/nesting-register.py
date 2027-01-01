"""One row per twice-read use. Keep the two historical coding schemes distinct."""
import sys
from collections import Counter
import csv
from pathlib import Path
from paths import connection, ROOTS

R=Path(__file__).resolve().parent/"receipts"


def records(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def build(work,index,out):
    db=connection(work)
    old=records(R/"address-pairs.csv")
    judged={}
    prior={(r["c"],r["left"],r["right"]):r for r in records(R/"reading-pairs.csv")}
    places={(r["c"],r["left_id"],r["right_id"]):int(r["ordinal"]) for r in old}
    for r in records(R/"review-disposition.csv"):
        n=places[r["c"],r["left"],r["right"]]
        x,y=r["mode_a"],r["mode_b"]
        p=prior[r["c"],r["left"],r["right"]]
        assert (x,y)==(p["mode_a"],p["mode_b"])
        changed=x!="context" and (x!=y or p["identical_supports"]=="0")
        assert changed==bool(int(r["differs"])) and n not in judged
        judged[n]=("priority",x,y,r["decision"] or r["review"],x=="context",changed)
    for extended in [False,True]:
        for r in records(out/("nesting-extra.csv" if extended else "nesting-pairs.csv")):
            n=int(r["ordinal"])
            assert n not in judged
            x,y=r["first" if extended else "prior"],r["second"]
            judged[n]=("extension" if extended else "remaining",x,y,r["proposed"],
                       x=="context",("different" if x=="separate" else x)!=y)
    assert len(judged)==5016 and sum(z[4] for z in judged.values())==371
    assert sum(z[5] for z in judged.values())==608
    db.read_csv(str(index/"pairs.csv"),header=True).create_view("idx")
    db.read_csv(str(out/"distances.csv"),header=True).create_view("dist")
    db.execute("create temp table selected as select unnest(?) as ordinal",[sorted(judged)])
    db.sql("""create temp table joint as select i.*,right_to_left hops from idx i
             join dist using(ordinal) join selected using(ordinal)""")
    assert db.sql("select count(*),count(distinct c),countif(hops>0) from joint").fetchone()==(5016,120,435)
    assert db.sql("""select count(*) from (select c,left_id from joint union select c,right_id from joint)""").fetchone()==(861,)
    assert db.sql("select countif(full_mask!=body_mask) from joint").fetchone()==(0,)
    with (out/"nesting-register.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow("ordinal c left_id right_id mask hops batch first second disposition context disagreement".split())
        for row in db.sql("select ordinal,c,left_id,right_id,body_mask,hops from joint order by ordinal").fetchall():
            w.writerow([*row,*judged[row[0]]])
    with (out/"nesting-coverage.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow("root population read context disagreement positive read_positive missing missing_positive".split())
        for i,name in enumerate([*ROOTS,"union"]):
            mask=1<<i if i<5 else 31
            n,p=db.sql(f"""select count(*), countif(right_to_left>0) from idx join dist using(ordinal)
                        where body_mask & {mask} != 0""").fetchone()
            keys=db.sql(f"select ordinal,hops from joint where body_mask & {mask} != 0").fetchall()
            r=len(keys)
            v=sum(h>0 for k,h in keys)
            w.writerow([name,n,r,sum(judged[k][4] for k,h in keys),sum(judged[k][5] for k,h in keys),p,v,n-r,p-v])
    print("Reviewed combinations",db.sql("select count(*) from (select distinct left_id,right_id from joint)").fetchone())
    print("Review dispositions",Counter((b,ctxt,differ) for b,x,y,action,ctxt,differ in judged.values()))


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    build(*map(Path,sys.argv[1:]))
