"""Separate inventory for the later companion projects. See grid-replay.md."""
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen

REPO="twinheterodox/riemann-hypothesis"
TIP="8b73d4b9b68cc4f968c71ed2a6a45a22f00d2dea"
# First public comparator lists, December 16 updates, December 22 snapshot.
PROJECTS=[
  ("ThreeSimplifications","three-simplifications-dirichlet-grh","d1bb901ca6a6ebc2de19d37a22272611d741cbc7","68c8e41a718dcf5db89b2a91d5c6b49446685897"),
  ("AuxiliaryPrimes","auxiliary-primes-and-interpolation-points","a13bb7e600b10cb1848909ba52113dcfd4c0bcfb","c21cf616468fcaf8f35ce1af4773900d781a4842")]
PROOF=re.compile(r"^(?:private )?(?:theorem|lemma) ([\w.']+)")
STOP=re.compile(r"^(?:(?:private |public |noncomputable )*(?:theorem|lemma|def|abbrev|instance|structure|section|namespace|open|variable|omit|include|end|attribute)\b|@\[)")
IMPORT=re.compile(r"^(?:public |private )?import ([\w.]+)",re.M)
AXIOMS=["propext","Classical.choice","Quot.sound"]


def sha(data):
    return sha256(data).hexdigest()


def write(out,name,header,rows):
    with (out/("companion-"+name+".csv")).open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def strip_comments(lines):
    depth=0
    clean=[]
    for line in lines:
        s=""
        while line:
            if depth==0 and line.startswith("--"):
                break
            if line.startswith("/-"):
                depth+=1
                line=line[2:]
            elif depth and line.startswith("-/"):
                depth-=1
                line=line[2:]
            else:
                if depth==0:
                    s+=line[0]
                line=line[1:]
        clean.append(s.rstrip())
    assert depth==0
    return clean


def declarations(text):
    clean=strip_comments(text.splitlines())
    for i,s in enumerate(clean):
        m=PROOF.match(s)
        if not m:
            continue
        hi=next((j for j in range(i+1,len(clean)) if STOP.match(clean[j])),len(clean))
        while hi>i and not clean[hi-1].strip():
            hi-=1
        assert hi>i
        block="\n".join(clean[i:hi])
        # The end of a hypothesis may itself contain a definition.
        j=block.rfind(":= by") if block.count(":= by")==1 else block.find(":= by")
        if j<0:
            j=block.find(":=")
        assert j>=0,(m[1],block[:140])
        yield m[1],i+1,hi,block[:j],block[j+2:]


def loc(url,lo,hi):
    return f"{url}#L{lo}-L{hi}"


def compact(string):
    return re.sub(r"\s+","",string)


RH="leanprover-community/riemann-hypothesis"
PORT="ce79d94f61a328de78dd5cbdb32ad541d5468e78"
ORIGINAL="40e56bab026552e089d7afcfeff08d2defb9c005"


def compare_imports(modules,module,get,cache,original,out):
    manifest=json.loads(get("lake-manifest.json")[1])
    [tree]=[x for x in manifest["packages"] if x["name"]=="tree"]
    assert tree["rev"]==PORT and tree["url"]=="https://github.com/"+RH+".git"
    seen={}
    for m in modules:
        url,src=module(m)
        for match in IMPORT.finditer(src):
            n=match[1]
            if n.startswith(("Formalism.","Development.")):
                line=1+src.count("\n",0,match.start())
                seen.setdefault(n,[]).append(loc(url,line,line))
    assert len(seen)==11
    rows=[]
    headers=[]
    for mod,refs in sorted(seen.items()):
        path="src/"+mod.replace(".","/")+".lean"
        raw=f"https://raw.githubusercontent.com/{RH}/{PORT}/{path}"
        key=cache/sha(raw.encode())
        if not key.exists():
            with urlopen(raw,timeout=60) as f:
                key.write_bytes(f.read())
        versions=[]
        for revision,b in [(ORIGINAL,(original/path).read_bytes()),(PORT,key.read_bytes())]:
            url=f"https://github.com/{RH}/blob/{revision}/{path}"
            d={}
            for n,lo,hi,stmt,body in declarations(b.decode()):
                if stmt.startswith("private "):
                    continue
                assert n not in d
                d[n]=loc(url,lo,hi),compact(stmt)
            versions.append(d)
            rows.append([mod,revision,sha(b),url," ".join(refs)])
        first,second=versions
        for n in sorted(first.keys()|second.keys()):
            x,a=first.get(n,("",""))
            y,b=second.get(n,("",""))
            result="added" if not x else "absent" if not y else "same-text" if a==b else "changed-text"
            headers.append([mod,n,result,x,y])
    assert len(headers)==31 and all(r[2]=="same-text" for r in headers)
    assert all(a[2]!=b[2] for a,b in zip(rows[::2],rows[1::2]))
    write(out,"ports","module revision sha256 file import_sites",rows)
    write(out,"headers","module name comparison original port",headers)
    print(len(seen),"imports",len(headers),"headers",sum(r[2]=="same-text" for r in headers),"matching text")


def scan(cache,out,original):
    out.mkdir(exist_ok=True,parents=True)
    cache.mkdir(exist_ok=True,parents=True)
    files,proofs,hits,targets,history=[],[],[],[],[]
    for index,(name,dirname,early,update) in enumerate(PROJECTS):
        @lru_cache(None)
        def get(file,ref=TIP):
            path=dirname+"/lean/"+file
            raw=f"https://raw.githubusercontent.com/{REPO}/{ref}/{path}"
            url=f"https://github.com/{REPO}/blob/{ref}/{path}"
            key=cache/sha(raw.encode())
            if not key.exists():
                with urlopen(raw,timeout=60) as f:
                    key.write_bytes(f.read())
            b=key.read_bytes()
            files.append([name,url,len(b),sha(b)])
            return url,b.decode()

        def module(n):
            return get(n.replace(".","/")+".lean")

        def comparator(rev):
            url,src=get("comparator.json",rev)
            d=json.loads(src)
            assert d["permitted_axioms"]==AXIOMS and not d["definition_names"]
            assert d["challenge_module"]==name+"Challenge" and d["solution_module"]==name+"Solution"
            names=d["theorem_names"]
            assert len(set(names))==len(names) and all(t.startswith(name+".") for t in names)
            return [t[len(name)+1:] for t in names]

        current=comparator(TIP)
        first=comparator(early)
        assert comparator(update)==current
        assert len(current)==[42,12][index] and len(first)==[11,7][index]
        claims={}
        for rev,list_ in [(early,first),(TIP,current)]:
            url,src=get(name+"Challenge.lean",rev)
            entries={}
            for n,lo,hi,stmt,body in declarations(src):
                assert n not in entries and "sorry" in body
                entries[n]=loc(url,lo,hi),compact(stmt)
            assert set(entries)==set(list_),(entries.keys()-set(list_),set(list_)-entries.keys())
            claims[rev]=entries
        for n in sorted(set(current+first)):
            a,x=claims[early].get(n,("",""))
            b,y=claims[TIP].get(n,("",""))
            flag="added" if not a else "absent" if not b else "same-text" if x==y else "changed-text"
            history.append([name,n,flag,a,b])

        @lru_cache(None)
        def dependencies(n):
            url,src=module(n)
            s=set()
            for imp in IMPORT.findall(src):
                if imp==name or imp.startswith(name+"."):
                    assert re.fullmatch(r"[\w.]+",imp)
                    s.add(imp)
                    s.update(dependencies(imp))
            return frozenset(s)

        modules=sorted(dependencies(name+"Solution")-{name})
        assert len(modules)==[65,57][index]
        assert get("lean-toolchain")[1].strip()=="leanprover/lean4:v4.36.0"
        if index:
            compare_imports(modules,module,get,cache,original,out)
        else:
            assert not any(pkg["name"]=="tree" for pkg in json.loads(get("lake-manifest.json")[1])["packages"])
        decls={}
        for mod in modules:
            url,src=module(mod)
            for n,lo,hi,stmt,body in declarations(src):
                assert not re.search(r"\b(sorry|admit|native_decide)\b",body)
                key=(mod,n)
                assert key not in decls
                decls[key]=lo,hi,stmt,body,loc(url,lo,hi)
        assert len(decls)==[206,219][index]
        lookup={}
        for key in decls:
            lookup.setdefault(key[1].split(".")[-1],[]).append(key)
        counts={k:[] for k in decls}
        for (mod,n),(lo,hi,stmt,body,url) in decls.items():
            for token in sorted(set(re.findall(r"[\w']+",body)) & lookup.keys()):
                for k in lookup[token]:
                    if k[0] not in dependencies(mod) and not (k[0]==mod and decls[k][1]<lo):
                        continue
                    line=lo+stmt.count("\n")+next(j for j,row in enumerate(body.splitlines())
                                                 if token in re.findall(r"[\w']+",row))
                    assert lo<=line<=hi
                    counts[k].append((mod,n,line))
                    hits.append([k[0],k[1],mod,n,line,token])
        for k,(lo,hi,stmt,body,url) in sorted(decls.items()):
            mod,n=k
            proofs.append([mod,n,lo,hi,int(n in current),len(counts[k]),url])
        for n in current:
            [k]=[k for k in decls if k[1]==n]
            _,_,stmt,body,url=decls[k]
            challenge,reference=claims[TIP][n]
            flag="same-text" if compact(stmt)==reference else "different-text"
            consumers=" ".join(f"{m.split('.')[-1]}.{u}@{v}" for m,u,v in counts[k])
            targets.append([name,n,challenge,url,flag,len(counts[k]),consumers])
        print(name,len(modules),"solution modules",len(decls),"proof headers",len(current),"listed")
    assert len(files)==len({x[1] for x in files})
    assert len(files)==140 and len(hits)==587
    assert len(targets)==54 and all(t[4]=="same-text" for t in targets)
    assert len(history)==61 and sum(r[2]=="same-text" for r in history)==11
    assert sum(r[2]=="absent" for r in history)==7
    write(out,"files","project url bytes sha256",sorted(files))
    write(out,"proofs","module name lo hi listed candidate_consumers url",proofs)
    write(out,"calls","supplier_module supplier consumer_module consumer line token",sorted(hits))
    write(out,"targets","project name task solution comparison count possible_uses",targets)
    write(out,"history","project name status December12 December22",history)
    print(len(files),"files",len(hits),"lexical links",sum(x[4]=="same-text" for x in targets),"matching text")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    scan(*map(Path,sys.argv[1:]))
