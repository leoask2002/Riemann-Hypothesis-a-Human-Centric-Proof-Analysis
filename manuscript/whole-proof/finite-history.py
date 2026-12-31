"""Compare explicit orders in three applied proofs against each historical target."""
from collections import Counter
import json
from pathlib import Path
import sys
from connections import write
from second import read

HERE=Path(__file__).resolve().parent
# Moves number the left binder of each adjacent exchange from one. A vertical
# bar in a note can indicate that the order was read backwards on the RHS.
DATA=[
 ("H","John Harrison","2010-02-13","PRODUCT_ASSOCIATIVE","clifford.ml#L403","clifford.ml#L466",
  4,"21323","Powersets coincide. Real components. No arbitrary additive monoid or empty factor."),
 ("O","Odd Order contributors","2018-04-17","invDade_seqInd_sum (7.7)","PFsection7.v#L321","PFsection7.v#L426",
  3,"12","Group subset and two copies of a sequence, algC coefficients and Dade hypotheses."),
 ("A","Affeldt, Hagiwara and Sénizergues","2019-12-29","second_summand","channel_coding_direct.v#L557","channel_coding_direct.v#L753",
  4,"132","Real sums in a coding argument. Last two moves read in reverse from the right hand side.")]


def orders(n,word):
    seq=["12345"[:n]]
    for c in word:
        j=int(c)-1
        assert 0<=j<n-1
        s=seq[-1]
        seq.append(s[:j]+s[j+1]+s[j]+s[j+2:])
    return seq


def relate(seq,p):
    # A contiguous subchain may be read either way. Allow only a common,
    # pointwise fixed prefix or suffix OUTSIDE the interval of moving binders.
    n=len(seq[0])
    for a,left in enumerate(seq):
        for b,right in enumerate(seq):
            if a==b:
                continue
            for i in range(n-len(p)+1):
                j=i+len(p)
                if any(s[:i]!=left[:i] or s[j:]!=left[j:] for s in seq[min(a,b):max(a,b)+1]):
                    continue
                if "".join(str(left.index(x)-i+1) for x in right[i:j])==p:
                    return f"{a} to {b} on {i+1}-{j}"
    return ""


def run(out):
    uses=read(out/"finite-consumers.csv")
    methods=read(out/"finite-methods.csv")
    consumers={a['producer']:a for a in uses if a['nearest']=='True'}
    pins=[r["source"] for r in read(HERE/"receipts"/"applied-pins.csv") if r["note"]=="finite-history"]
    def pin(s):
        url,=[x for x in pins if s in x]
        return url
    src=[]
    matches=[]
    support=Counter()
    patterns={}
    for key,authors,date,theorem,step,use,n,w,loss in DATA:
        seq=orders(n,w)
        assert seq[-1]==dict(H="3421",O="231",A="2413")[key]
        src.append(dict(key=key,authors=authors,date=date,version=pin(step).split("/blob/")[1].split("/")[0],
              theorem=theorem,application=pin(step),later_consumer=pin(use),orders=" ".join(seq),
              preserved="Finite exchange under congruence, unchanged summand.",missing=loss+" No RH consumer argument.",
              independent="unverified"))
        for row in methods:
            i=row["declaration_id"]
            p=row["permutation"]
            relation=relate(seq,p)
            if relation:
                support[i]+=1
                patterns.setdefault(p,[]).append(key)
            matches.append(dict(producer=i,permutation=p,consumer=consumers[i]["consumer"],key=key,
                    order_grade="W" if relation else "C",chain=relation or "adjacent exchange only",
                    missing="context" if relation else "context and full order"))
    assert len(matches)==168
    missing=[r["declaration_id"] for r in methods if r["declaration_id"] not in support]
    assert sorted(map(int,missing))==[211236,252214,568618,1061032]
    assert len([t for t in support.values() if t>1])==9
    assert len({m['producer'] for m in matches})==len(consumers)==56
    assert {r["declaration_id"] for r in methods if r["printed_sum_comm"]!=r["minimum_swaps"]}=={"110041","705329"}
    # Two negative controls for the mathematical operation.
    assert sum(j+1 for i in range(2) for j in range(i+1))!=sum(j+1 for j in range(2) for i in range(j+1))
    assert "".join("abcd"[2*i+j] for i in range(2) for j in range(2))!="".join(
        "abcd"[2*i+j] for j in range(2) for i in range(2))
    report=dict(methods=len(methods),distinct_sources=len(src),comparisons=len(matches),order_matches=len(support),
        multiple=sum(t>1 for t in support.values()),by_order={k:sorted(set(v)) for k,v in sorted(patterns.items())},
        missing_order=sorted(map(int,missing)),all_contexts_ungraded=len(methods))
    write(out/"finite-sources.csv",src)
    write(out/"finite-matches.csv",matches)
    (out/"finite-history.json").write_text(json.dumps(report,indent=2)+"\n")
    print(report)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(Path(sys.argv[4]))
