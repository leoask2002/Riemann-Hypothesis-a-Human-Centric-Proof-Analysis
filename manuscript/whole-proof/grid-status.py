"""Keep the two reconstruction criteria separate from historical credit."""
from collections import Counter,defaultdict
import csv
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
RECEIPTS=HERE/"receipts"
DECISIONS={
    "J16":("design-twenty-four.md companions-twenty-four.md",
           "Same eligible host and table per scale, conditional one-sided bound with exponent 1/2+4 epsilon.",
           "Reconstruct the uniform row, design, prime window and analytic suppliers at that host."),
    "J18":("grid-twenty-four.md volume-twenty-four.md",
           "At the selected point, period factorization, integral tests and covolume bounds across its lifts.",
           "Rebuild the common functional, lift covers, arithmetic generation, geometric estimates and comparison inputs."),
    "G31":("ranks-twenty-four.md","Additional integer rank and wordwise comparison on the retained witnesses.",""),
    "J20":("ranks-twenty-four.md","Additional slope comparison before projection.","")
}


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write(path,data):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,list(data[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(data)


def statuses(out):
    data=read(RECEIPTS/"signed-status.csv")
    assert len(set(r["id"] for r in data))==len(data)==297
    for r in data:
        status,notes,scope,rest=[r[k+"_23"] for k in ("consumer","notes","scope","remaining")]
        if r["id"] in DECISIONS:
            n,s,t=DECISIONS[r["id"]]
            assert status in {"conditional","open"}
            status="conditional"
            notes=(notes+" "+n).strip()
            scope=s if t else scope+" "+s
            rest=t or rest
        for filename in notes.split():
            assert (HERE/filename).is_file()
        r.update(consumer_24=status,notes_24=notes,scope_24=scope,remaining_24=rest)
    core=[r for r in data if r["population"]=="operation"]
    junction=[r for r in data if r["population"]=="junction"]
    wider=[r for r in data if r["population"]=="wider"]
    for rows,n,k in [(core,60,5),(junction,28,6)]:
        assert Counter(r["local"] for r in rows)=={"derived":n,"open":k}
        assert Counter(r["consumer_24"] for r in rows)=={"derived":n,"conditional":k}
        assert all(r["remaining_24"] for r in rows if r["local"]=="open")
    for field,result in zip(["fixed_2019","fixed_all","G16_G35","supplemental_or_provisional",
                             "if_reconstruction_accepted"],[(30,33,2),(32,31,2),(33,31,1),(34,30,1),(35,29,1)]):
        assert Counter(r[field] for r in core)==dict(zip("WCT",result))
    assert sum(int(r["missing_two_whole"]) for r in core)==54
    assert Counter(r["supplemental_or_provisional"] for r in wider)=={"W":98,"C":99}
    assert {r["id"] for r in junction if r["junction_uses"]!="0"}=={"J24","J26"}
    assert all(r["enclosing"]=="open" for r in junction)
    write(out/"grid-status.csv",data)
    print(len(data),"earlier records retained. Conditional operations 5, conditional checks 6.")
    return {r["id"] for r in wider}


def domains(out,wider):
    mapping={"M17":"integrated_rank","M18":"common_scale",
             "M19":"transform_window","M20":"integral_window"}
    entries=defaultdict(list)
    for r in read(RECEIPTS/"wider-targets.csv"):
        entries[r["id"]].append(r)
    assert set(entries)==wider
    later={r["name"]:r for r in read(out/"companion-targets.csv") if r["project"]=="ThreeSimplifications"}
    domains=[]
    for i,group in sorted(entries.items()):
        [reach]=set(g["reach"] for g in group)
        [scope]=set(g["scope"] for g in group)
        target=mapping.get(i,"")
        if target:
            assert reach=="no pinned Lean target" and scope=="alternative"
            assert later[target]["comparison"]=="same-text"
            domain="later formal comparison"
        elif reach=="no pinned Lean target":
            domain=scope
        else:
            domain=reach
        domains.append(dict(id=i,title=group[0]["title"],catalogue=group[0]["catalogue_span"],
                            addresses=len(group),prior_reach=reach,domain=domain,
                            later_name=target,later_span=later[target]["solution"] if target else ""))
    counts=Counter(r["domain"] for r in domains)
    assert counts=={"project":142,"discovery":18,"alternative":16,"later formal comparison":4,
                    "in all five":12,"outside five":5}
    write(out/"grid-domains.csv",domains)
    print(len(domains),"wider methods",dict(counts))


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    out=Path(sys.argv[1])
    out.mkdir(parents=True,exist_ok=True)
    domains(out,statuses(out))
