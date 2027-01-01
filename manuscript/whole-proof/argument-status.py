"""Export named gaps at fixed, supplemental and stricter readings from history.py tables."""
from collections import Counter
import csv
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def report(history,out):
    rows=read(history/"history.csv")
    assert len(rows)==len({x["id"] for x in rows})==297
    extra={x["id"]:x["grade"] for x in read(HERE/"second-uses.csv")}
    assert len(extra)==10
    assert [(x["assessment"],x["version"]) for x in read(HERE/"antecedents-eighteen-uses.csv")
            if x["id"]=="A16"]==[("W","6d297a4172e6c37d3bf82e68924c45d72621ac5d")]
    joins={x["id"]:x for x in read(HERE/"receipts/route-junctions.csv")}
    assert len(joins)==34
    ops=[x for x in rows if x['population']=='operation']
    assert len(ops)==65
    for col,n in [('best_2019',(30,33,2)),('fixed_all',(32,31,2)),('with_G16_G35',(33,31,1))]:
        assert Counter(r[col] for r in ops)==dict(zip('WCT',n))
    assert Counter(r["wider_candidate"] for r in rows if r["population"]=="wider")=={'W':98,'C':99}
    assert Counter(r["grade"] for r in read(history/"history-passages.csv") if r['pool']=="fixed")["U"]==2
    result=[]
    for r in rows:
        i,pop=r["id"],r["population"]
        status=r["local_status"]
        grade=missing=second=independent=enclosing=count=""
        if pop=="operation":
            assert r['independent_pair']=='unverified'
            # Only count two at most. No new address is credited for a rereading.
            all_dates=r["grades_all"]+extra.get(i,"")
            assert sum(x in "WCT" for x in all_dates)>=2
            grade="W" if i=="A16" else r["with_G16_G35"]
            missing=int(grade!="W")
            second=int(all_dates.count("W")<2)
            independent="unverified"
        elif pop=="junction":
            j=joins[i]
            assert j["local"]==status
            count=len(j["whole_sources"].split())
            missing=int(not count)
            second=int(count<2)
            independent=j["independent"]
            enclosing="open"
        elif pop=="wider":
            grade=r["wider_candidate"]
            missing=int(grade!="W")
            independent="unverified"
        else:
            assert i=="G07" and pop=="forwarding"
        result.append([pop,i,r["title"],status,r["best_2019"],r["fixed_all"],r["with_G16_G35"],
                       grade,count,missing,second,independent,enclosing])
    for pop,a,b in (("operation",31,54),("junction",32,33),("wider",99,None)):
        group=[v for v in result if v[0]==pop]
        assert sum(v[9] for v in group)==a
        if b is not None:
            assert sum(v[10] for v in group)==b
        print(pop,len(group),a,b)
    assert {r[1] for r in result if r[3]=="open"}==set("G31 G08 G13 G14 G17 J09 J12 J14 J16 J18 J20".split())
    with (out/"argument-status.csv").open("w",newline="") as stream:
        w=csv.writer(stream,lineterminator="\n")
        w.writerow("population id title local fixed_2019 fixed_all G16_G35 supplemental_or_provisional junction_uses missing_whole missing_two_whole independence enclosing".split())
        w.writerows(result)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    report(*map(Path,sys.argv[1:]))
