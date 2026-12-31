"""Locate unmarked project dependencies and theorem inputs in source text."""
from bisect import bisect_left
import csv
from functools import lru_cache
import hashlib
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import re
import sys
from paths import connection

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("markers",HERE/"proof-sites.py")
old=module_from_spec(spec)
spec.loader.exec_module(old)
TOKEN=re.compile(r"(?<![\w'.])(?:[^\W\d][\w']*\.)*[^\W\d][\w']*(?![\w'])")
HEAD=re.compile(r"(?<![\w'.])(?:theorem|lemma|def|abbrev|instance)(?![\w'.])")


def run(inputs,base,prev,sites,out,src):
    out.mkdir(parents=True,exist_ok=True)
    db=connection(inputs)
    for path,key in [(base/"declarations","x"), (prev/"successors","wc"), (sites/"direct","d")]:
        db.read_parquet(str(path)+".parquet").create_view(key)
    db.read_csv(str(base/"files.csv"),header=True).create_view("f")
    hashes=dict(db.sql("select file,sha256 from f").fetchall())
    # Work from targets. A supplier to check is either a direct theorem
    # dependency or the archived predecessor with a direct main value use.
    db.sql("""create table pairs as
        select c,p from d union
        select b.main_id,a.main_id from wc join x a on a.declaration_id=producer
        join x b on b.declaration_id=consumer where direct in (2,3)""")
    db.sql("""create table todo as select x.main_id c,x.file,x.start_line lo,x.end_line hi,x.command_kind,
          list(p order by p) refs from pairs join x on x.main_id=c group by all""")
    print(db.sql("select count(*),sum(len(refs)) from todo").fetchone())
    names=dict(db.sql("select id,name from k").fetchall())
    ordered=sorted(k[::-1]+"." for k in names.values())
    @lru_cache(maxsize=200000)
    def unique(word):
        prefix=word[::-1]+"."
        i=bisect_left(ordered,prefix)
        assert ordered[i].startswith(prefix)
        return i+1==len(ordered) or not ordered[i+1].startswith(prefix)
    last=None
    q=db.execute("select c,file,lo,hi,command_kind,refs from todo order by file,lo,c")
    with (out/"name-positions.csv").open("w") as fa,(out/"name-screen.csv").open("w") as fb:
        pos=csv.writer(fa,lineterminator="\n")
        pos.writerow(["c","p","line","col","token","uses","unique_suffix"])
        scr=csv.writer(fb,lineterminator="\n")
        scr.writerow(["c","scope","candidates","observed","strict_n"])
        total=0
        while batch:=q.fetchmany(2048):
            for c,f,lo,hi,kind,refs in batch:
                total+=1
                if last!=f:
                    data=(src/f).read_bytes()
                    assert hashlib.sha256(data).hexdigest()==hashes[f]
                    lines=data.decode().split("\n")
                    last=f
                assert 1<=lo<=hi<=len(lines)
                text="\n".join(lines[lo-1:hi])
                if kind not in ("theorem","lemma","def","abbrev","instance"):
                    scr.writerow([c,"command",len(refs),0,0])
                    continue
                if old.SKIP.search(text):
                    scr.writerow([c,"unsupported",len(refs),0,0])
                    continue
                cut=old.split_proof(text)
                if cut is None or not HEAD.search(text[:cut]):
                    scr.writerow([c,"assignment",len(refs),0,0])
                    continue
                # All locations after the statement boundary, including nested applications.
                tails={}
                for p in refs:
                    tails.setdefault(names[p].rsplit(".",1)[-1],[]).append(p)
                slots={}
                for tok in TOKEN.finditer(text,cut+2):
                    s=tok[0].removeprefix("_root_.")
                    if len(s)<2:
                        continue
                    choices=tails.get(s.rsplit(".",1)[-1])
                    if not choices:
                        continue
                    opts=[p for p in choices if names[p]==s or names[p].endswith("."+s)]
                    if len(opts)!=1:
                        continue
                    p=opts[0]
                    strict=unique(s)
                    count=0
                    if p in slots:
                        idx,token,count,already=slots[p]
                        if already or not strict:
                            slots[p]=(idx,token,count+1,already)
                            continue
                    slots[p]=(tok.start(),tok[0],count+1,strict)
                for p,(i,t,n,u) in slots.items():
                    line=lo+text.count("\n",0,i)
                    col=i-text.rfind("\n",0,i)
                    assert lines[line-1][col-1:col-1+len(t)]==t
                    pos.writerow([c,p,line,col,t,n,int(u)])
                scr.writerow([c,"screened",len(refs),len(slots),sum(z[-1] for z in slots.values())])
            if total%102400==0:
                print(total)
        print(total,"consumers")


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
