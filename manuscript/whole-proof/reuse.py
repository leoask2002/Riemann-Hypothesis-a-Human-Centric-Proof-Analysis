"""Enumerate maximum sets of pairs without source-address reuse. No inference of independence."""
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys

from second import HERE,read


def maximum(candidates):
    # Operations with a resource in common must be optimized together.
    unseen=set(candidates)
    components=[]
    while unseen:
        component={min(unseen)}
        while True:
            used=set.union(*(candidates[i] for i in component))
            added={i for i in unseen-component if used & candidates[i]}
            if not added:
                break
            component.update(added)
        unseen-=component
        best=()
        counts=[]
        for n in range(len(component)+1):
            good=[]
            for selection in combinations(sorted(component),n):
                keys=[k for i in selection for k in candidates[i]]
                if len(keys)==len(set(keys)):
                    good.append(selection)
            counts.append(len(good))
            if good:
                best=good[0]
        components.append(dict(members=sorted(component),selected=best,counts=counts))
    chosen=[i for x in components for i in x['selected']]
    assert len(set.union(*(candidates[i] for i in chosen)))==sum(len(candidates[i]) for i in chosen)
    return dict(eligible=len(candidates),maximum=len(chosen),chosen=sorted(chosen),
                conflicts=[x for x in components if len(x["members"])>1],
                keys={i:sorted(v) for i,v in sorted(candidates.items())})


def key(url,group):
    bare=url.partition("#")[0]
    return bare.partition("/blob/")[0] if group else bare


def test(rows,supplement,early=False,group=False,whole=False):
    sources=defaultdict(list)
    for r in rows:
        if r["pool"]=="fixed" and r["grade"] in ("W" if whole else "WCT"):
            if not early or int(r["date_as_recorded"][:4])<=2019:
                sources[r["id"]].append(key(r["url"],group))
    for r in supplement:
        if (whole and r["grade"]!="W") or (early and r["date"][:4]>"2019"):
            continue
        sources[r["id"]].append(key(r["applied_at"],group))
    assert max(map(len,sources.values()))==2
    pairs={i:set(v) for i,v in sources.items() if len(v)==2}
    assert all(len(v)==2 for v in pairs.values())
    return maximum(pairs)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    base,out=map(Path,sys.argv[1:])
    rows=read(base/"history-passages.csv")
    more=read(HERE/"second-uses.csv")
    data={}
    for label,add,early,group,whole in [
        ("fixed",[],False,False,False),("early",more,True,False,False),
        ("all",more,False,False,False),("github_project",more,False,True,False),
        ("whole",more,False,False,True)]:
        result=test(rows,add,early,group,whole)
        data[label]=result
        print(label,result["eligible"],result["maximum"])
    assert (data["fixed"]["eligible"],data["fixed"]["maximum"])==(55,39)
    assert [(data[i]["eligible"],data[i]["maximum"]) for i in ("early","all","github_project","whole")]==[(52,38),(65,49),(65,45),(11,11)]
    (out/"reuse.json").write_text(json.dumps(data,indent=2)+"\n")
