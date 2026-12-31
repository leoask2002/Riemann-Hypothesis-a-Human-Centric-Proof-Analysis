"""Audit the two later source trees and the scope of their publication bibliographies."""
from collections import Counter,defaultdict,deque
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

REV="72fead102f663d5c7a407964a13dc0cf9d977207"
ROOT="https://github.com/lsernau/grh-lean/blob/"+REV+"/"
TARGETS=["riemannHypothesis","riemannZeta_eq_zero_re","LFunction_ne_zero_of_half_lt_re",
         "LFunction_eq_zero_re","LFunction_eq_zero_re_of_isPrimitive"]


def save(out,name,rows):
    with (out/name).open("w") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def audit(src,out):
    out.mkdir(exist_ok=True,parents=True)
    def git(*args):
        return subprocess.check_output(["git","-C",str(src),*args]).decode().strip()
    assert git("rev-parse","HEAD")==REV
    assert not git("status","--porcelain","--","grh","grh-compact")
    files,imports,refs,unread=[],[],[],[]
    report={}
    for d in ("grh","grh-compact"):
        root=src/d/"src"
        paths=sorted(f.relative_to(root).as_posix()[:-5] for f in root.rglob("*.lean"))
        links=defaultdict(list)
        def url(u):
            return ROOT+d+"/src/"+u+".lean"
        for name in paths:
            data=(root/(name+".lean")).read_bytes()
            lines=data.decode().splitlines()
            if name=="Main":
                assert [s.split()[1] for s in lines if s.startswith("theorem ")]==TARGETS
            for i,s in enumerate(lines,1):
                if not s.lstrip().startswith("import "):
                    continue
                _,token=s.split()
                p=token.replace(".","/")
                if p=="Mathlib" or p.startswith("Mathlib/"):
                    continue
                assert p in paths,(name,p)
                assert not (name.startswith("Lib/") and p.startswith("New/"))
                links[name].append(p)
                imports.append(dict(edition=d,supplier=p,consumer=name,line=i,statement=url(name)+f"#L{i}"))
            files.append(dict(edition=d,file=name,lines=len(lines),sha256=hashlib.sha256(data).hexdigest(),
                              imports=len(links[name]),address=url(name)))
        nxt={"Main":None}
        queue=deque(["Main"])
        while queue:
            item=queue.popleft()
            for a in links[item]:
                if a not in nxt:
                    nxt[a]=item
                    queue.append(a)
        for r in files:
            if r["edition"]!=d:
                continue
            r["in_main"]=int(r["file"] in nxt)
            r["one_importer"]=nxt.get(r["file"]) or ""
        cited=Counter()
        skipped=set()
        source=(src/d/"REFERENCES.md").read_text()
        for i,line in enumerate(source.splitlines(),1):
            location=ROOT+d+"/REFERENCES.md#L"+str(i)
            if line.startswith("| ") and i>=14:
                citation,label,pool=[s.strip() for s in line.split("|")[1:-1]]
                names=re.findall(r"\x60([^\x60]+)\x60",pool)
                assert names and all(a in paths for a in names),(d,i,pool)
                cited.update(names)
                refs.append(dict(edition=d,line=i,citation=citation,authors_state=label,
                                 files=" | ".join(names),source=location))
            if line.startswith("- "+chr(96)):
                name=line.split(chr(96))[1]
                assert name in paths and name not in skipped,(d,name)
                skipped.add(name)
                unread.append(dict(edition=d,line=i,file=name,place_listed=int(line.endswith("*")),
                                   source=location,target=url(name)))
        rows=[r for r in refs if r['edition']==d]
        counts=dict(Counter(r["authors_state"] for r in rows))
        for k,v in counts.items():
            assert f"- {k}: {v}" in source,(d,k,v)
        assert len(rows)==(228 if d=="grh" else 196)
        assert len(skipped)==(122 if d=="grh" else 76)
        assert sum(r['place_listed'] for r in unread if r['edition']==d)==(68 if d=="grh" else 43)
        report[d]=dict(files=len(paths),reached=len(nxt),lib=sum(p.startswith("Lib/") for p in paths),
            imports=sum(map(len,links.values())),citation_rows=len(rows),states=counts,listed_files=len(cited),
            references_to_files=sum(cited.values()),unchecked_files=len(skipped),both=len(skipped&cited.keys()),
            neither=len(set(paths)-skipped-cited.keys()),unreached=sorted(set(paths)-nxt.keys()))
    assert (src/"grh/src/Statements.lean").read_bytes()==(src/"grh-compact/src/Statements.lean").read_bytes()
    group=defaultdict(lambda: defaultdict(set))
    for r in refs:
        group[r["citation"]][r["edition"]].add(r["authors_state"])
    report["literal_citation_text"]=dict(union=len(group),both=sum(len(m)==2 for m in group.values()),
        different_state=sum(len(m)==2 and m["grh"]!=m["grh-compact"] for m in group.values()))
    for r in refs:
        r['also_listed']=int(len(group[r['citation']])==2)
    save(out,"variant-files.csv",files)
    save(out,"variant-imports.csv",imports)
    save(out,"variant-references.csv",refs)
    save(out,"variant-unsampled.csv",unread)
    print(report)
    (out/"variants.json").write_text(json.dumps(report,indent=2)+"\n")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    audit(*map(Path,sys.argv[1:]))
