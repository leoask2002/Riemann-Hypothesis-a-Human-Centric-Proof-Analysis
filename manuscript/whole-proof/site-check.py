"""Additional negative controls and receipt replay. These are source checks."""
from pathlib import Path
import sys
from paths import connection
from second import read

HERE=Path(__file__).resolve().parent
FILES="""multi-sites.csv pruned.csv register-sites.json route-sites.csv sites.json slots.json
wider-chains.csv wider-sites.csv wider-targets.csv finite-methods.csv finite-consumers.csv
finite-sites.json finite-added.csv finite-history.json finite-matches.csv finite-sources.csv final.json""".split()


def run(inputs,base,prev,out,src):
    for f in FILES:
        assert (out/f).read_bytes()==(HERE/"receipts"/f).read_bytes(),f
    db=connection(inputs)
    for f,v in [("subjects","s"),("direct","d"),("theorem-screen","t")]:
        db.read_parquet(str(out/(f+".parquet"))).create_view(v)
    assert db.sql("select countif(thm_mask=31) from s").fetchone()==(651756,)
    assert db.sql("select sum(anchored),countif(anchored=total and anchored>=2) from t").fetchone()==(1474618,552)
    assert not db.sql("select * from d group by c,p having count(*)>1 limit 1").fetchall()
    assert db.sql("""select a.id,b.id from s a join s b on a.nearest_next_consumer=b.declaration_id
                     where a.declaration_id=61281 and b.declaration_id=544078 and a.thm_mask=31 and b.thm_mask=31""").fetchone()==(277725,1480690)
    expected={277725:{75541,76799,277724},277724:{49817},1480690:{277725,277715,1059678,277733}}
    refs=db.sql("""select src_id,dst_id from e where src_id in (277725,277724,1480690)
                         and via='value'""").fetchall()
    for c,ids in expected.items():
        assert ids<={p for e,p in refs if e==c},c
    assert db.sql("select name from k where id=49817").fetchone()==("Prod.t2Space",)
    rows=read(out/"pruned.csv")
    nested=[r for r in rows if r["shape"]=="nested"]
    tests={(3595,1):"by intro _ I", (503036,5):"by intro hPl hPf hPO hLC _",
           (539807,1):"by intro _ hB", (542924,1):"fun _ _ =>", (542924,2):"fun _ _ =>",
           (544014,1):"by intro _ hIH", (655523,1):"fun _ _ =>", (655523,2):"fun _ _ =>",
           (684239,1):"by intro _ E", (687313,1):"by intro _ m", (687313,3):"by intro hC hS _"}
    assert len(tests)==len(nested)==11
    def rhs(r):
        f,ll=r["parent"].split("/src/")[1].split("#L")
        a,b=map(int,ll.split("-L"))
        lines=(src/f).read_text().split("\n")[a-1:b]
        return " ".join(" ".join(lines).partition(":=")[2].split())
    for r in nested:
        c,j=int(r["consumer"]),int(r["position"])
        assert rhs(r).startswith(tests.pop((c,j))) and r["binders"]==r["deadlet"]=="slot"
        if c in (542924,655523):
            text=rhs(r).replace("_root_.PositivityTheory.SiegelWeilFormula.Act.","").replace("_k","")
            assert text=="fun _ _ => ctSplit_of_parts indepDom cptDom absConv firstEq (secLaw_of (secUnf_of absConv))"
    diff,=[r for r in rows if r["deadlet"]!=r["binders"]]
    assert diff["consumer"]=="533533" and "(htCochar_of hJ)" in rhs(diff)
    print(len(FILES),"receipts matched. Product references and 11 nested slots checked.")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path,sys.argv[1:]))
