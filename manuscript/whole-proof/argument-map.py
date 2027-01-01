"""Replay the proposed human segmentation of the 36 priority declarations at 40e56bab."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import csv
import re
import string
import sys

HERE = Path(__file__).resolve().parent
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
FOCUS = 'G31 G08 G13 G14 G17 J09 J12 J14 J16 J18 J20'.split()


def table(name):
    with (HERE/"receipts"/(name+".csv")).open(newline="") as f:
        yield from csv.DictReader(f)


def save(out, name, header, rows):
    with (out/("argument-"+name+".csv")).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def read(source=None):
    data = {}
    if source is None:
        source=(HERE/"argument-map.txt").read_text()
    for line in source.splitlines():
        if line.isdigit():
            c = int(line)
            assert c not in data
            data[c] = []
            continue
        span, key, use, needs, role, action = line.split(" ",5)
        a, *b = map(int,span.split("-"))
        data[c].append((a,b[0] if b else a,key,'' if use=='-' else use,
                        [] if needs=='-' else needs.split(','),role,action))
    return data


def replay(lean,out,source=None,positions=None):
    out.mkdir(exist_ok=True,parents=True)
    sites, labels, suppliers = {}, defaultdict(set), defaultdict(dict)
    for r in table("family-sites"):
        if r['id'] in FOCUS:
            c = int(r["kernel"])
            assert c not in sites or sites[c]['name']==r['name']
            sites[c]=r
            labels[c].add(r['id'])
    for r in table("family-priority"):
        suppliers[int(r["c"])][int(r["p"])]=r
    data=read(source)
    assert data.keys()==sites.keys() and len(data)==36
    pairs={(int(r["c"]),int(r["left_id"]),int(r["right_id"])):r for r in table("family-pairs")}
    assert len(pairs)==1680
    steps,uses,meetings,summary,unused=[],[],[],[],[]
    counts={}
    for c, s in sorted(sites.items()):
        rows=data[c]
        aliases=dict(zip(string.ascii_letters[26:]+string.ascii_lowercase,sorted(suppliers[c])))
        assert len(aliases)==int(s['n'] or 0)
        path=lean/s["file"]
        lines=['']+path.read_text().split("\n")
        name=s["name"]
        who=" ".join(sorted(labels[c]))
        start,end=int(s["start_line"]),int(s["end_line"])
        def digest(a,b):
            part="\n".join(lines[a:b+1])
            assert part.strip() and start<=a<=b<=end,(c,a,b)
            return sha256(part.encode()).hexdigest()
        part=digest(start,end)
        direct, need, support, occurrences = {}, {}, {}, defaultdict(list)
        hidden=set()
        marked=set()
        for lo,hi,k,tokens,prev,role,action in rows:
            assert k not in direct and set(prev)<=direct.keys(),(c,k,prev)
            assert len(tokens)==len(set(tokens)) and set(tokens)<=aliases.keys(),(c,k,tokens)
            d=direct[k]={aliases[u] for u in tokens}
            need[k]=prev
            support[k]=d.union(*(support[v] for v in prev))
            if role=="context":
                hidden.update(d)
            else:
                marked.update(range(lo,hi+1))
            for p in d:
                occurrences[p].append((lo,hi,k))
            steps.append([c,k,lo,hi,role," ".join(map(str,sorted(d)))," ".join(prev),action,digest(lo,hi)])
        assert support[k]==set(suppliers[c]),(c,k,support[k]^set(suppliers[c]))
        # Check that every stage (including input-free steps) reaches the output.
        ancestors={k}
        for v in reversed(need):
            if v in ancestors:
                ancestors.update(need[v])
        assert ancestors==need.keys(),(c,ancestors^need.keys())
        blank=[j for j in range(start,end+1) if j not in marked and lines[j].strip()]
        explicit=0
        for letter,p in aliases.items():
            r=suppliers[c][p]
            pattern=r"(?<![\w'])"+re.escape(r['name'].split('.')[-1])+r"(?![\w'])"
            marks=defaultdict(list)
            covered=set()
            for j in range(start,end+1):
                for m in re.finditer(pattern,lines[j]):
                    pos=f'{j}:{m.start()+1}'
                    found=[tag for a,b,tag in occurrences[p] if a<=j<=b and p not in hidden]
                    if found:
                        if len(found)>1 and positions is not None:
                            chosen=positions[c,p,pos]
                            assert chosen in found
                            found=[chosen]
                        assert len(found)==1,(c,p,pos,found)
                        marks[found[0]].append(pos)
                        covered.update(found)
                        explicit+=1
                    else:
                        unused.append([c,p,r["name"],pos,lines[j].strip()])
            tags=[z for _,_,z in occurrences[p]]
            assert p in hidden or covered==set(tags),(c,p,tags,covered,r['name'])
            uses.append([c,letter,p,"context" if p in hidden else "named",r["lo"],r["hi"]," ".join(tags),
                         " ".join(z+"="+",".join(marks[z]) for z in tags if marks[z])])
        # A second computation propagates each input towards the output separately.
        affected=defaultdict(set)
        children=defaultdict(set)
        for z,prev in need.items():
            for v in prev:
                children[v].add(z)
        for p,inv in occurrences.items():
            todo=[z for _,_,z in inv]
            while todo:
                z=todo.pop()
                if z not in affected[p]:
                    affected[p].add(z)
                    todo.extend(children[z])
        stats=Counter()
        for i,j in combinations(sorted(suppliers[c]),2):
            meta=pairs[c,i,j]
            hits=[z for z in need if {i,j}<=support[z] and
                  not any({i,j}<=support[v] for v in need[z])]
            shared=affected[i]&affected[j]
            assert hits and set(hits)==shared-set().union(*(children[v] for v in shared))
            def mode(z):
                if {i,j}&hidden:
                    return "context"
                return ("join","feed","together")[len({i,j}&direct[z])]
            kinds=[mode(z) for z in hits]
            m="context" if "context" in kinds else ("multiple" if len(hits)>1 else kinds[0])
            stats[m]+=1
            stats['uncovered']+=meta['both_maximal']=='false' and meta['both_direct']=='false'
            meetings.append([c,i,j,m," ".join(z+"="+kind for z,kind in zip(hits,kinds))])
        stats.update(dict(sites=1,stages=len(rows),inputs=len(aliases),implicit=len(hidden),matches=explicit,
                          pairs=int(s['forks'] or 0),extra=sum(len(v)-1 for v in occurrences.values())))
        counts[c]=stats
        summary.append([c,who,name,s["file"],start,end,part,len(rows),len(aliases),len(hidden),
                        explicit,stats["pairs"]," ".join(map(str,blank))])
    assert len(uses)==259 and len(meetings)==len(pairs)
    save(out,"sites","c ids declaration file lo hi sha256 stages inputs context suffix_hits pairs outside_noncontext_spans",summary)
    save(out,"steps","c stage lo hi role suppliers depends_on reading span_sha256",steps)
    save(out,"inputs","c letter p kind hop_min hop_max stages suffix_line_column",uses)
    save(out,"rejected","c p name position source",unused)
    save(out,"pairs","c left_id right_id category minimal_meetings",meetings)
    cols="sites stages inputs implicit extra matches pairs context together feed join multiple uncovered"
    totals=[]
    for lab in FOCUS+["union"]:
        stats=sum((v for c,v in counts.items() if lab=="union" or lab in labels[c]),Counter())
        totals.append([lab]+[stats[col] for col in cols.split()])
    save(out,"totals","id "+cols,totals)
    print(PIN,cols)
    for line in totals:
        print(*line)
    print(len(unused),"excluded suffix candidates")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    replay(*map(Path,sys.argv[1:]))
