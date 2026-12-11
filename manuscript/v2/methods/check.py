"""Rebuild and check the 58 method comparisons. Uses only Python 3.10+ standard libraries."""
import argparse, collections, csv, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
RELEASE = "40e56bab026552e089d7afcfeff08d2defb9c005"
SOURCE = "https://github.com/leanprover-community/riemann-hypothesis/blob/" + RELEASE + "/src/"
PARTS = [
    ("01-windows", "Windows, smoothing and character families", "A01 A02 A03 A04 A05 A06 A07"),
    ("02-moments", "Moments, signs and the nearest pole", "A08 A09 A10 A11 A12 A13 A14 A15"),
    ("03-endpoints", "Primitive characters, reflection and endpoint statements", "A16 A17 A18 A19 A20 A21"),
    ("04-fields", "Changing fields, auxiliary primes and Galois data", "G01 G02 G03 G04 G05 G06 G07"),
    ("05-obstructions", "Cohomology, exceptional intervals and prime costs", "G08 G09 G10 G11 G12 G13 G14"),
    ("06-matching", "A common host, local comparisons and matching", "G15 G16 G17 G18 G19 G20 G21 G22"),
    ("07-height", "Theta averages, sections, divisibility and height", "G23 G24 G25 G26 G27 G29 G30 G31"),
    ("08-assembly", "Main terms, summation, admissibility and transfer", "G32 G33 G34 G35 G49 G50 G51"),
]
STEPS = ["A13 A17 G13", "A01 A06 A10 A11 G03 G06 G25 G30 G32 G34 G49",
         "G12 G21", "G10", "G22", "A07", "G17", "A21", "G14", "G01", "G31"]
def check(test, message):
    if not test:
        raise ValueError(message)
def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def by_id(rows):
    result = {x["id"]:x for x in rows}
    check(len(result)==len(rows), "duplicate operation")
    return result
def numbered(rows, key):
    out = collections.defaultdict(list)
    for r in rows:
        out[r[key]].append({k:v for k,v in r.items() if k!=key})
    return out
def from_checkout(root, extra):
    base = root/"manuscript/v1/anc"
    old = by_id(read(base/"operations.csv"))
    candidates = numbered(read(base/"historical-evidence.csv"),"operation")
    worked = numbered(read(base/"worked-evidence.csv"),"operation")
    rh = by_id(read(root/"reconstruction-v3-1/operations-v31.csv"))
    ledger = by_id(read(root/"reconstruction-v3-4-followup/ledger-3-4a.csv"))
    cards = []
    check(set(old)==set(candidates)=={k for k,v in ledger.items() if v["historical_uses"]}, "IDs differ between snapshots")
    for k,r in sorted(old.items()):
        earlier = ledger[k]
        check(r["original_58_whole_use_bin"]==earlier["historical_uses"], k+" count mismatch")
        check(r["reconstruction_status"]==earlier["v34a"], k+" status mismatch")
        check(r["producer_source"]==rh[k]["source"] and r["consumer_source"]==rh[k]["consumer_source"], k+" source mismatch")
        check(r["prerequisite_id"]==earlier["producer"] and r["consumer_id"]==earlier["consumer"], k+" graph ID mismatch")
        later = rh[k]["v3_derived_at_stated_inputs"] if k in {"G04","G05","G06","G19","G20","G21","G22","G23","G27","G51"} else ""
        if k=="G06":
            later += " "+rh[k]["v31_deduction"]
        cards.append(dict(id=k, name=r["name"], prerequisite=r["prerequisite_id"], consumer=r["consumer_id"],
            producer_source=r["producer_source"], consumer_source=r["consumer_source"], anchors=json.loads(r["source_lines"]),
            frozen=r["original_58_whole_use_bin"], status=r["reconstruction_status"], argument=later or rh[k]["summary"],
            original_limit=r["historical_limit"], candidates=candidates[k], worked=worked[k]))
    return cards
def link(title,url):
    return "["+title.replace("[","(").replace("]",")")+"]("+url.replace("(","%28").replace(")","%29")+")"
def plain(t):
    return " ".join(t.strip().split()).replace(";",".").replace("..",".")
def safe_link(u):
    p=urlsplit(u)
    return p.scheme=="https" and p.netloc and not ("notion." in p.netloc or p.username or p.password)
def render(base,extra):
    added=numbered(extra["new_comparisons"],"id")
    extension=extra["locator_extensions"]
    limits=extra["scope_updates"]
    ids=[k for f,t,keys in PARTS for k in keys.split()]
    cards=by_id(base)
    expected={k for k in ids if cards[k]["frozen"]!="2+"}
    check(set(cards)==set(ids) and len(ids)==len(set(ids))==58, "58-operation partition")
    check(sum(len(c["candidates"]) for c in base)==121, "frozen candidates")
    check(sum(len(c["worked"]) for c in base)==14, "worked evidence")
    check(set(added)==expected==set(" ".join(STEPS).split()) and len(added)==24, "supplement scope")
    check(set(extension)<=set(ids) and set(limits)<=set(ids), "unexpected override")
    check(collections.Counter(c["status"] for c in base)=={"derived":52,"open":5,"scope":1},"method statuses")
    check({c["id"] for c in base if c["status"]=="open"}=={"G08","G13","G14","G17","G31"},"open methods")
    check(cards["G07"]["status"]=="scope", "G07 scope")
    check(collections.Counter(c["frozen"] for c in base)=={"2+":34,"1":14,"0":10},"historical bins")
    stages=[]
    counts={k:{"2+":2,"1":1,"0":0}[v["frozen"]] for k,v in cards.items()}
    for group in STEPS:
        for k in group.split():
            check(len(added[k])==2-counts[k],k+" unexpected new count")
            counts[k]+=len(added[k])
        stages.append(sum(v==2 for v in counts.values()))
    check(stages==[37,48,50,51,52,53,54,55,56,57,58],"historical progression")
    chapters={}
    records=[]
    for name,title,keys in PARTS:
        lines=["# "+title,"The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors."]
        for k in keys.split():
            r=cards[k]
            n={"0":0,"1":1,"2+":2}[r["frozen"]]
            check(r["producer_source"].startswith(SOURCE) and r["consumer_source"].startswith(SOURCE),k+" wrong revision")
            entries=[]
            for i,c in enumerate(r["candidates"][:n]):
                locs=extension.get(k,[])
                loc=locs[i] if i<len(locs) else ""
                entries.append({**c, "locator":c["locator"]+(", "+loc if loc else ""), "basis":"frozen", "slot":i+1})
            for c in added[k]:
                entries.append({**c, "basis":"supplement", "slot":len(entries)+1})
            check(len(entries)==len({e["url"] for e in entries})==2, k+" duplicate URL")
            for e in entries:
                check(safe_link(e["url"]) and safe_link(e["date_evidence_url"]),k+" linked source")
                check(e["locator"] and e["comparison"] and re.fullmatch(r"(?:1[0-9]{3}|20[0-2][0-9])(?:-\d\d){0,2}",e["date"]) and e["date"][:4]<"2026",k+" missing or late evidence")
            for u in [r["producer_source"],r["consumer_source"]]+[SOURCE+x for x in r["anchors"]]:
                check(re.fullmatch(r".+\.lean#L\d+(?:-L\d+)?",u),k+" bad anchor "+u)
            scope=limits.get(k,r["original_limit"])
            argument=extra["role_updates"].get(k,r["argument"])
            records.append(dict(id=k,name=r["name"],status=r["status"],chapter=name,frozen=r["frozen"],prerequisite=r["prerequisite"],consumer=r["consumer"],
                producer_source=r["producer_source"],consumer_source=r["consumer_source"],anchors=r["anchors"],argument=argument,comparisons=entries,limit=scope))
            label={"derived":"derived from stated inputs","open":"open on original inputs","scope":"upstream input consumed by a wrapper"}[r["status"]]
            lines.append("## "+k+" · "+r["name"])
            anchor=[link("Input "+r["prerequisite"],r["producer_source"]),link("Consumer "+r["consumer"],r["consumer_source"])]
            for i,t in enumerate(r["anchors"],1):
                u=SOURCE+t
                if u not in (r["producer_source"],r["consumer_source"]):
                    anchor.append(link(t.split("/")[-1].replace(".lean#L",", line "),u))
            lines.append(" · ".join(anchor)+" · **"+label+"**")
            lines.append("**Role in the argument.** "+plain(argument))
            for i,e in enumerate(entries,1):
                label=link(e["locator"],e["url"])
                d=e["date"] if e["date_evidence_url"]==e["url"] else link(e["date"],e["date_evidence_url"])
                desc=plain(e["comparison"])
                if k=="G49" and i==2:
                    desc=desc.replace("https://math.stanford.edu/~conrad/BSDseminar/refs/equivariant.pdf",link("the exposition","https://math.stanford.edu/~conrad/BSDseminar/refs/equivariant.pdf"))
                if k=="G31" and i==1:
                    desc=desc.replace("at https://doi.org/10.4064/aa-42-3-327",link("published in 1983","https://doi.org/10.4064/aa-42-3-327"))
                lines.append("**"+str(i)+".** "+label+" ("+d+"). "+desc)
            if k=="G16":
                w=next(w for w in r["worked"] if w["record"]=="G16-AS")
                lines.append("**Additional bounded-ratio use.** "+link("Alon and Shapira (2003), "+w["locator"],w["source_url"])+". "+plain(w["earlier_input_and_output"]+" "+w["target_substitution_or_failure"]))
            lines.append("**Scope.** "+plain(scope))
        content="\n\n".join(lines)+"\n"
        check(len(content)<30000,name+" exceeds publication limit")
        chapters[name+".md"]=content
    return chapters,records
def main():
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--repo",type=Path,help="Optional repository checkout containing v1 ancillaries and prior registers")
    arg.add_argument("--write",action="store_true",help="Rebuild the derived register and all chapters")
    args=arg.parse_args()
    extras=json.loads((HERE/"additions.json").read_text(encoding="utf-8"))
    snapshot=HERE/"frozen.json"
    encode=lambda obj:json.dumps(obj,ensure_ascii=False,indent=2)+"\n"
    if args.repo:
        upstream=from_checkout(args.repo,extras)
        if args.write:
            snapshot.write_text(encode(upstream),encoding="utf-8")
        check(upstream==json.loads(snapshot.read_text(encoding="utf-8")), "upstream snapshot mismatch")
    base=json.loads(snapshot.read_text(encoding="utf-8"))
    chapters,rows=render(base,extras)
    for file,content in {**chapters,"register.json":encode(rows)}.items():
        path=HERE/file
        check("notion.com" not in content and "C:\\" not in content and "notion.so" not in content,"private reference")
        if args.write:
            path.write_text(content,encoding="utf-8")
        check(path.read_text(encoding="utf-8")==content,"stale "+file)
    print("58 methods, 121 frozen candidates, 14 worked records. 82 selections from the original bins plus 34 supplementary comparisons. 116 selections across eight chapters.")
    print("Local inferences on the selected methods only: 52 derived with inputs, five open, one scope correction.")
    print("Checked record structure, counts, source anchors and reproducibility. Mathematical fit and source interpretation require reading.")
if __name__=="__main__":
    main()

