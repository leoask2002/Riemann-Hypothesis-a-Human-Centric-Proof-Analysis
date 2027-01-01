"""Compare 3,300 supplier pairs without merging the two readings."""
import csv
from hashlib import sha256
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations
from string import ascii_lowercase,ascii_uppercase
import re
import sys

HERE=Path(__file__).resolve().parent
R=HERE/"receipts"
LETTERS=ascii_uppercase+ascii_lowercase


def read(n):
    with (R/(n+".csv")).open(newline="") as f:
        return list(csv.DictReader(f))


def write(out,n,header,data):
    with (out/("nesting-"+n+".csv")).open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(data)


def digest(lines,a,b):
    return sha256("\n".join(lines[a-1:b]).encode()).hexdigest()


def mode(x,y):
    return "context" if "context" in (x,y) else ("same" if x==y else "different")


def compare(lean,out):
    out.mkdir(exist_ok=True,parents=True)
    with (HERE/"nesting-decisions.tsv").open(newline="") as f:
        policy={int(r["c"]):(set(r["same_among_disputed"].split())-{"-"},r["reason"])
                for r in csv.DictReader(f,delimiter="\t")}
    one={(int(r["c"]),int(r["p"])):r["step"] for n in ("signed-roles","address-roles") for r in read(n)}
    two={(int(r["c"]),int(r["p"])):r for r in read("nesting-roles")}
    assert len(two)==len(read("nesting-roles"))==597 and set(two)<set(one)
    assert sum(r["role"]=="context" for r in two.values())==14
    sites={int(r["c"]):r for r in read("address-sites")}
    supply={(int(r["c"]),int(r["p"])):r for r in read("address-inputs")}
    suppliers=defaultdict(list)
    for c,p in sorted(two):
        suppliers[c].append(p)
    assert len(suppliers)==92
    old={(int(r["c"]),int(r["left_id"]),int(r["right_id"])):r
         for n in ["address-descent","signed-pairs"] for r in read(n)}
    assert len(old)==3300
    results,checks,spans,summary=[],[],[],[]
    observed=set()
    for c,ps in suppliers.items():
        site=sites[c]
        path=site["file"]
        lines=(lean/path).read_text().splitlines()
        start,end=int(site["start"]),int(site["end"])
        assert len(ps)==int(site["inputs"])
        for j,p in enumerate(ps):
            r=two[c,p]
            a,b=int(r["lo"]),int(r["hi"])
            assert start<=a<=b<=end and r["label"]==LETTERS[j]
            assert re.fullmatch("[a-z][a-z0-9_]*",r["role"]) and r["reason"].strip()
            assert (r["role"]=="context")==(one[c,p]=="context")
            assert int(supply[c,p]["d"])==1
            spans.append([c,p,r["label"],a,b,digest(lines,a,b)])
        shared,why=policy.get(c,(set(),""))
        changed=set()
        decisions={}
        for i,j in combinations(ps,2):
            oldrow=old[c,i,j]
            o=int(oldrow["ordinal"])
            a,b=two[c,i],two[c,j]
            x=mode(one[c,i],one[c,j])
            raw=oldrow["comparison"]
            assert x==("different" if raw=="separate" else raw)
            y=mode(a["role"],b["role"])
            letters=a["label"]+b["label"]
            z=x
            if x!=y:
                assert why and "context" not in (x,y)
                observed.add(c)
                changed.add(letters)
                z="same" if letters in shared else "different"
                low=min(int(a["lo"]),int(b["lo"]))
                high=max(int(a["hi"]),int(b["hi"]))
                checks.append([o,c,letters,i,j,x,y,z,low,high,digest(lines,low,high),why])
            results.append([o,c,i,j,letters,raw,y,z])
            decisions[i,j]=z
        assert shared<=changed
        # Equality of stages must be transitive within a named consumer.
        for i,j,k in combinations(ps,3):
            assert sum(decisions[p]=="same" for p in ((i,j),(i,k),(j,k)))!=2,(c,i,j,k)
        summary.append([c,site["name"],path,start,end,len(ps),len(decisions),len(changed),
                        sum(x=="same" for x in decisions.values()),digest(lines,start,end)])
    assert observed==set(policy) and len(checks)==165 and len(results)==3300
    previous={(int(r["c"]),int(r["left"]),int(r["right"])) for r in read("review-disposition")}
    inputs=read("address-pairs")
    index={(int(r["c"]),int(r["left_id"]),int(r["right_id"])):int(r["ordinal"]) for r in inputs}
    assert not previous&old.keys() and previous|old.keys()==index.keys()
    assert len(inputs)==len(index)==len(set(index.values()))==4980
    assert all(index[c,i,j]==o for o,c,i,j,*_ in results)
    write(out,"pairs","ordinal c left_id right_id labels prior second proposed",sorted(results))
    write(out,"disputes","ordinal c labels left_id right_id prior second proposed lo hi span_sha256 reason",sorted(checks))
    write(out,"spans","c p label lo hi span_sha256",spans)
    write(out,"sites","c name file lo hi inputs pairs changed proposed_same sha256",summary)
    print("Comparisons",Counter((x[5],x[6]) for x in results))
    print(len(checks),"disputed across",len(observed),"consumers. Proposed",Counter(x[7] for x in results))
    print("Of disputed",Counter(x[5]==x[7] for x in checks),"favor first")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    compare(*map(Path,sys.argv[1:]))
