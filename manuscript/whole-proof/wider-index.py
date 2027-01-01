"""Audit the 197 wider entries, their original two URLs and the D-series implementations."""
from collections import defaultdict, Counter
from functools import lru_cache
from pathlib import Path
import csv, json, hashlib, re, sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def hash256(b):return hashlib.sha256(b).hexdigest()


def table(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))


def label(loc):
    m=re.fullmatch(r"([A-Za-z0-9._/+-]+)#L(\d+)-L(\d+)",loc)
    assert m and ".." not in m.group(1).split("/") and not loc.startswith("/"),loc
    file,lo,hi=m.groups()
    data=(ROOT/file).read_bytes()
    lines=data.splitlines()
    assert 1<=int(lo)<=int(hi)<=len(lines),loc
    part=b"\n".join(lines[int(lo)-1:int(hi)])
    assert part.strip()
    return hash256(data),hash256(part)


def write(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def capacities(urls,ids):
    # Each ID joins two distinct catalogue URLs in an undirected multigraph.
    adj=defaultdict(list)
    for i in sorted(ids):
        a,b=urls[i]
        assert a!=b and a and b
        adj[a].append((b,i))
        adj[b].append((a,i))
    seen=set()
    components=[]
    pairs=set()
    assignment={}
    for key in sorted(adj):
        if key in seen: continue
        fringe=[key]
        vertices={key}
        ids_here=set()
        while fringe:
            for b,i in adj[fringe.pop()]:
                ids_here.add(i)
                if b not in vertices:
                    vertices.add(b)
                    fringe.append(b)
        seen.update(vertices)
        # One URL per ID. An augmenting path is a witness. Each ID and
        # each address have capacity one. This reaches the smaller count.
        matched={}
        def grow(i,visited):
            for a in urls[i]:
                if a in visited: continue
                visited.add(a)
                if a not in matched or grow(matched[a],visited):
                    matched[a]=i
                    return True
            return False
        for i in sorted(ids_here): grow(i,set())
        m,n=len(ids_here),len(vertices)
        assert len(matched)==min(m,n)
        assignment.update({i:urls[i].index(a)+1 for a,i in matched.items()})
        # Both URLs per ID. Exhaust exact possibilities within this component.
        @lru_cache(None)
        def best(s):
            if len(s)<2:return ()
            a=min(s,key=lambda v:(sum(b in s for b,_ in adj[v]),v))
            options=[best(s-{a})]
            for b,i in adj[a]:
                if b in s: options.append((i,)+best(s-{a,b}))
            return max(options,key=lambda z:(len(z),z))
        both=best(frozenset(vertices))
        pairs.update(both)
        components.append(dict(component=len(components)+1,entries=m,urls=n,one=len(matched),both=len(both),
                         ids=" ".join(sorted(ids_here)),unassigned_one=" ".join(sorted(ids_here-set(matched.values()))),
                         selected_both=" ".join(sorted(both))))
    assert len({a for i in pairs for a in urls[i]})==2*len(pairs)
    assert len({urls[i][j-1] for i,j in assignment.items()})==len(assignment)
    return components,pairs,assignment


def optimize(ids,options,weight):
    """Rectangular assignment. Dual row & address prices certify the upper bound."""
    left={i:max(weight(g) for g in d.values()) for i,d in options.items()}
    right={a:0 for d in options.values() for a in d}
    occupant={}
    for start in ids:
        rows={start:None}
        visited={}
        while True:
            slack,a,i=min((left[i]+right[a]-weight(g),a,i)
                          for i in rows for a,g in options[i].items() if a not in visited)
            assert slack>=0
            for j in rows:left[j]-=slack
            for b in visited:right[b]+=slack
            visited[a]=i
            if a not in occupant:break
            rows[occupant[a]]=a
        while a is not None:
            i=visited[a]
            occupant[a]=i
            a=rows[i]
    selected={i:a for a,i in occupant.items()}
    assert len(selected)==len(occupant)==len(ids) and min(right.values())>=0
    assert all(left[i]+right[a]>=weight(g) for i in ids for a,g in options[i].items())
    assert sum(left.values())+sum(right.values())==sum(weight(options[i][selected[i]]) for i in ids)
    return selected


def run(out):
    if not __debug__:raise ValueError("Enable assertions")
    out.mkdir(exist_ok=True,parents=True)
    targets=table(HERE/"receipts/wider-targets.csv")
    grades={r["id"]:r for r in json.loads((HERE.parent/"trace/wider.json").read_text())}
    cat={r["id"]:r for r in json.loads((HERE.parent/"v2/ideas/catalogue.json").read_text())}
    ids=sorted({r["id"] for r in targets})
    assert len(targets)==200 and len(ids)==197 and set(grades)-set(ids)=={f"R{i:02}" for i in range(1,9)}
    assert all(grades[r["id"]]["grade"]==r["wider_candidate"] for r in targets)
    assert all(len(cat[i]["sources"])==2 for i in ids)
    comp=Counter((cat[i]["verdict"],grades[i]["grade"]) for i in ids)
    assert comp=={("Pre-existent","W"):98,("Pre-existent","C"):47,("Earlier components","C"):52}
    methods=table(HERE/"early-methods.csv")+table(HERE/"later-methods.csv")
    assert [r["id"] for r in methods]==[f"D{i:02}" for i in range(1,56)]
    spans=[]
    for r in methods:
        for k in ("target","consumer"):
            if not r[k]:
                assert r["id"]=="D55" and k=="consumer"
                continue
            h,s=label(r[k])
            spans.append(dict(id=r["id"],role=k,span=r[k],file_sha256=h,lines_sha256=s))
    assert len(spans)==109 and Counter(r["scope"] for r in methods)=={"implemented":52,"exposition":3}
    write(out/"method-spans.csv",spans)
    urls={i:[s["url"] for s in cat[i]["sources"]] for i in ids}
    comp,pairs,one=capacities(urls,ids)
    write(out/"address-components.csv",comp)
    selected={i:urls[i][grades[i]["slot"]-1] for i in ids}
    index=[]
    for i in ids:
        r=cat[i]
        g=grades[i]
        for j,s in enumerate(r["sources"],1):
            index.append(dict(id=i,scope=r["scope"],slot=j,catalogue=r["verdict"],
                chosen_grade=g["grade"] if g["slot"]==j else "",url=s["url"],locator=s["locator"],
                assigned_one=one.get(i)==j,assigned_both=i in pairs))
    write(out/"wider-addresses.csv",index)
    totals=dict(ids=len(ids),slots=len(index),urls=len({r["url"] for r in index}),
         selected_urls=len(set(selected.values())),whole_urls=len({selected[i] for i in ids if grades[i]["grade"]=="W"}),
         distinct_one=len(one),distinct_both=len(pairs),components=len(comp),trees=sum(r["urls"]>r["entries"] for r in comp),
         deficient=[r for r in comp if r["entries"]>r["urls"]],grade_changes=47,method_spans=len(spans),
         files=len({s["span"].split("#")[0] for s in spans}))
    assert (totals["urls"],totals["selected_urls"],totals["whole_urls"])==(308,173,90)
    additions={r["id"]:r for r in table(HERE/"additional-uses.csv") if r["id"] in ids}
    assigned={i:urls[i][j-1] for i,j in one.items()}
    assert set(ids)-set(assigned)==set(additions)=={"V08","V09"}
    for i,r in additions.items():
        assert r["application"] not in {a for aa in urls.values() for a in aa}
        assigned[i]=r["application"]
    assert len(set(assigned.values()))==len(assigned)==197
    options={i:{a:(grades[i]["grade"] if a==selected[i] else "") for a in urls[i]} for i in ids}
    for i,r in additions.items():options[i][r["application"]]=r["assessment"]
    any_first=optimize(ids,options,lambda g:198*bool(g)+(g=="W"))
    whole_first=optimize(ids,options,lambda g:198*(g=="W")+bool(g))
    def summary(z):
        return dict(Counter(options[i][a] or "lead" for i,a in z.items()))
    allocation=[]
    for i in ids:
        a,b=any_first[i],whole_first[i]
        allocation.append(dict(id=i,slot=urls[i].index(a)+1 if a in urls[i] else 3,
                url=a,grade=options[i][a],whole_first_url=b,whole_first_grade=options[i][b]))
    write(out/"wider-choice.csv",allocation)
    totals.update(augmented_one=len(assigned),any_first=summary(any_first),whole_first=summary(whole_first))
    print(totals)
    (out/"address-results.json").write_text(json.dumps(totals,indent=2)+"\n")


if __name__=="__main__":
    run(Path(sys.argv[1]))
