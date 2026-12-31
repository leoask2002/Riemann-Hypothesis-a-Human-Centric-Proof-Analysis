"""Cross-check second-use proposals against unmodified fixed placements and pinned source spans."""
import argparse
from collections import Counter
import csv
from datetime import date
from pathlib import Path

HERE=Path(__file__).resolve().parent


def read(f):
    with f.open(newline="") as fp:
        return list(csv.DictReader(fp))


def anchors(rows,i,side):
    refs=[(r["declaration_id"]+" "+r["declaration"]+" "+r["source"].split("#")[0]+
           "#L"+r["start_line"]+"-L"+r["end_line"])
          for r in rows if r["id"]==i and r["side"]==side]
    assert refs
    return " | ".join(refs)


def score(ops,placements,cutoff,drop=()):
    col="2019" if cutoff==2019 else "all"
    out=Counter()
    for i,r in ops.items():
        broad,whole=(int(r[k+"_"+col]) for k in ("broad","whole"))
        if i in placements and i not in drop:
            p=placements[i]
            if date.fromisoformat(p["date"]).year<=cutoff:
                broad+=1
                whole+=int(p["grade"]=="W")
        out["qualifying"]+=broad
        out["unmatched"]+=broad==0
        out["paired"]+=broad>=2
        out["two_W"]+=whole>=2
        out["without_W"]+=whole==0
    return tuple(out[k] for k in ("qualifying","unmatched","paired","two_W","without_W"))


def main(base):
    ops={r["id"]:r for r in read(base/"history.csv") if r["population"]=="operation"}
    proposals=read(HERE/"second-uses.csv")
    fixed=[r for r in read(base/"history-passages.csv") if r["pool"]=="fixed"]
    pins={(r["note"],r["source"]) for r in read(HERE/"receipts/second-pins.csv")}
    spans=read(base/"anchor-spans.csv")
    p={r["id"]:r for r in proposals}
    assert len(ops)==65 and len(p)==len(proposals)==10 and len(fixed)==122
    assert set(p)=={i for i in ops if ops[i]["broad_all"]=="1"}
    assert Counter(r["grade"] for r in proposals)=={"C":7,"W":3}
    for i,r in p.items():
        earlier,=[v for v in fixed if v["id"]==i and v["grade"]!="U"]
        assert r["prior"]==earlier["locator"] and r["prior_grade"]==earlier["grade"]
        assert r["target"]==anchors(spans,i,"left") and r["consumer_or_anchor"]==anchors(spans,i,"right")
        assert all(r.values()) and r["independence"]=="unverified"
        assert date.fromisoformat(r["date"])<date(2026,11,20)
        assert r["applied_at"]!=earlier["url"]
        for key in ("step","applied_at","target_focus","consumer_focus"):
            assert (r["note"],r[key]) in pins,(i,key)
        assert "/riemann-hypothesis/" in r["target_focus"] and "/riemann-hypothesis/" in r["consumer_focus"]
        assert "/riemann-hypothesis/" not in r["step"]+r["applied_at"]
        assert r["revision"]==r["applied_at"].split("/blob/")[1].split("/")[0]
    print("year, proposals, exclusions -> qualifying, unmatched, broad pairs, two W, without W")
    for y,d,drop,expected in [
       (2019,{},(),(112,0,47,6,35)),(2026,{},(),(120,0,55,8,33)),
       (2019,p,(),(117,0,52,7,35)),(2026,p,(),(130,0,65,11,33)),
       (2026,p,("G50",),(129,0,64,11,33)),(2026,p,("G50","R04","R06"),(127,0,62,11,33))]:
        result=score(ops,d,y,drop)
        print(y,len(d),drop,result)
        assert result==expected
    for i in ("R03","G18","R01"):
        adjusted={**p,i:{**p[i],"grade":"C"}}
        assert score(ops,adjusted,2026)==(130,0,65,10,33)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("base",type=Path)
    main(arg.parse_args().base)
