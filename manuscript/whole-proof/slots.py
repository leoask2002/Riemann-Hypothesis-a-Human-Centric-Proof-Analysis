"""Compare argument positions on the closed-expression subset under two relevance criteria."""
from collections import Counter,defaultdict
from pathlib import Path
import argparse
import csv
import json
from diagnostics import tables
from paths import connection
from connections import write
from second import read

ROOT="https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/"


def slot_set(s):
    return {int(b.partition(":")[0])+1 for b in s.split()} if s else set()


def main(inputs,base,previous,out,src):
    db=connection(inputs)
    tables(db,inputs)
    db.read_csv(str(previous/"arguments.csv"),header=True).create_view("slots")
    db.read_csv(str(previous/"applications.csv"),header=True).create_view("apps")
    meta={i:(name,file,lo,hi,slot_set(b),slot_set(d),int(n) if n else 0)
          for i,name,file,lo,hi,b,d,n in db.sql("""select id,k.name,k.file,k.start_line,k.end_line,
                   hb.removable,hd.removable,coalesce(hb.binders,hd.binders)
              from k semi join slots s on k.id=s.kernel
              left join hb on hb.name=k.name left join hd on hd.name=k.name""").fetchall()}
    cases=defaultdict(dict)
    for r in read(previous/"arguments.csv"):
        i,k=int(r["consumer"]),int(r["kernel"])
        assert r["name"]==meta[k][0] and k not in cases[i]
        cases[i][k]=r
    detail=[]
    all_stats={}
    for row in read(previous/"applications.csv"):
        c=int(row["consumer"])
        terms=cases[c]
        head=int(row["head_kernel"])
        args=Counter(int(t['applied_to']) for t in terms.values() if t['applied_to'])
        assert not terms[head]["applied_to"] and len(terms)==int(row['n'])
        for k,t in terms.items():
            par=t['applied_to']
            if not par:
                continue
            h=int(par)
            name,file,lo,hi,b,d,n=meta[h]
            assert b<=d and (not d or args[h]<=n)
            path=[]
            z=k
            while z!=head:
                a=int(terms[z]['argument_position'])
                z=int(terms[z]['applied_to'])
                assert z in terms and len(path)<len(terms)
                path.append((z,a))
            assert len(path)==int(t["depth"])+1
            position=path[0][1]
            keep=[]
            for group in [4,5]:
                drop=next(((u,j) for u,j in path if j in meta[u][group]),None)
                keep.append("retained" if not drop else "slot" if drop==path[0] else "ancestor")
            detail.append(dict(consumer=c,shape=row["form"],caller_name=row["name"],
                        input_kernel=k,producer=t["producer"],input_name=t["name"],
                        parent_kernel=h,parent_id=terms[h]['producer'],parent_name=name,position=position,
                        written_arity=args[h],reported_binders=n or "",binders=keep[0],deadlet=keep[1],
                        caller=ROOT+row["file"]+"#L"+row["start"]+"-L"+row["end"],
                        parent=ROOT+file.removeprefix("src/")+f"#L{lo}-L{hi}"))
    assert len(detail)==9377
    write(out/"slots.csv",detail)
    write(out/"pruned.csv",[r for r in detail if r["deadlet"]!="retained"])
    # A residual tree is nested iff some retained argument link is to a non-root parent.
    summaries=[]
    for group in ["binders","deadlet"]:
        by=defaultdict(list)
        for r in detail:
            by[r["consumer"]].append(r)
        for i,rows in by.items():
            live=[r for r in rows if r[group]=="retained"]
            remaining="flat" if live else "head"
            if any(cases[i][r["parent_kernel"]]["applied_to"] for r in live):
                remaining="nested"
            summaries.append(dict(consumer=i,criterion=group,shape=rows[0]["shape"],remaining=remaining,
                                  original_args=len(rows),surviving_args=len(live),
                                  direct=sum(r[group]=="slot" for r in rows),
                                  indirect=sum(r[group]=="ancestor" for r in rows)))
        res=[s for s in summaries if s['criterion']==group]
        all_stats[group]=dict(links=dict(Counter(r[group] for r in detail)),
            changes=dict(Counter(s['shape']+" to "+s['remaining'] for s in res)),
            affected=sum(s['direct']>0 for s in res),affected_nested=sum(s['direct']>0 and s["shape"]=="nested" for s in res),
            distinct_supplying_names=len({r['input_name'] for r in detail if r[group]!="retained"}))
    write(out/"shapes.csv",summaries)
    (out/"slots.json").write_text(json.dumps(all_stats,indent=2)+"\n")
    print(all_stats)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("inputs","base","previous","out","src"):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    main(a.inputs,a.base,a.previous,a.out,a.src)
