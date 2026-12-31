"""Review records that did not pass the name-position screen, including placeholder legs."""
from collections import Counter,defaultdict
from pathlib import Path
import hashlib
import json
import re
import sys
from connections import write
from second import read

HERE=Path(__file__).resolve().parent
ROOT="https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/"
# Per-supplier labels are restricted to the unlocated routes below.
LABELS={
 "field notation":{967954,173759,173760,173761,177754,177771},
 "body token":{145188,1484715,1344260,1359335,110171,1391804,173724,173723,1359347,1359367,
               204371,630364,1065959,1065960,1362909},
 "generated owner":{110293,110296,89051},
 "statement token":{1052957,324385,88181,1334326,1334409},
 "definition body":{90165},
 "no terminal token":{237886,1359655,82851,1052949,89148,110332,110333}}


def run(base,out,src):
    ix={int(a["id"]):a for a in read(HERE/"receipts"/"leg-nodes.csv")}
    hashes={a["file"]:a["sha256"] for a in read(base/"files.csv")}
    result=[]
    old=read(out/"route-bodies.csv")
    for a in old:
        if a["unique_suffix"]=="1":
            continue
        if not a["p"]:
            assert a["marker_scope"]=="no edge"
            continue
        p,c=int(a["p"]),int(a["c"])
        s,r=ix[p],ix[c]
        assert r["name"]==a["consumer"] and s["name"]==a["producer"]
        file=r["file"].removeprefix("src/")
        data=(src/file).read_bytes()
        assert hashlib.sha256(data).hexdigest()==hashes[file]
        lo,hi=int(r["start_line"]),int(r["end_line"])
        lines=data.decode().split("\n")[lo-1:hi]
        token=s["name"].rsplit(".",1)[-1]
        matches=[j for j,line in enumerate(lines,lo) if re.search(r"(?<![\w'])"+re.escape(token)+r"(?![\w'])",line)]
        label,=[label for label,ids in LABELS.items() if p in ids]
        assert bool(matches)==(label!="no terminal token")
        if label=="generated owner":
            assert r["aux_rule"]!="self"
        result.append(dict(id=a['id'],left=a['left'],right=a['right'],side=a["side"],p=p,c=c,
                           token=token,receiver=r["name"],role=label,lines=" ".join(map(str,matches)),
                           source=ROOT+s["file"]+"#L"+s["start_line"]+"-L"+s["end_line"],caller=a["caller"]))
    write(out/"unmarked-legs.csv",result)
    counts={}
    for pop in ("operation","junction","forwarding"):
        data=[a for a in old if a["population"]==pop]
        stats=Counter()
        for r in data:
            stats["placeholder" if not r["p"] else "unique" if r["unique_suffix"]=="1" else "review"]+=1
        counts[pop]=dict(ids=len({z["id"] for z in data}),records=len(data),**stats)
    assert len(result)==54 and len({(r["p"],r["c"]) for r in result})==44
    prior={"G08","G13","G14","G17","G31","J09","J12","J14","J16","J18","J20"}
    by_id=defaultdict(Counter)
    for a in old:
        if a["id"] in prior:
            by_id[a["id"]]["unique" if a["unique_suffix"]=="1" else "review"]+=1
    counts["priorities"]=dict(sorted(by_id.items()))
    counts["reviews"]=dict(sorted(Counter(a["role"] for a in result).items()))
    print(counts)
    (out/"leg-review.json").write_text(json.dumps(counts,indent=2)+"\n")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path,sys.argv[1:]))
