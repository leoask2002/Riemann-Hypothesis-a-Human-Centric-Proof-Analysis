"""Census one family of operations without consulting historical labels."""
import csv
from collections import Counter
import hashlib
from itertools import product
import json
from pathlib import Path
import re
import sys

from connections import write
from paths import connection

SRC="https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/"
PRE=re.compile(r"(?:\s:|,)\s*∑")
BINDER=re.compile(r"^∑\s*([\w']+)([^,]*),\s*")


def unpack(expression):
    indexes={}
    for i in range(6):
        m=BINDER.match(expression)
        if not m:
            break
        if m[1] in indexes or "_"==m[1]:
            return None
        indexes[m[1]]=m[2].strip()
        expression=expression[m.end():]
    words=expression.split()
    if not 3<=len(indexes)<=5 or len(words)!=len(indexes)+1 or set(words[1:])!=set(indexes):
        return None
    if not re.fullmatch(r"[\w']+",words[0]):
        return None
    for s in indexes.values():
        if set(re.findall(r"[\w']+",s)) & indexes.keys():
            return None
    return indexes,words


def parse(text):
    statement,sep,proof=text.partition(":=")
    start=PRE.search(statement)
    if not start or not sep:
        return
    left,eq,right=statement[start.end()-1:].partition(" = ")
    if not eq:
        return
    x,y=unpack(left),unpack(right.strip())
    if not x or not y or x!=y or list(x[0])==list(y[0]):
        return
    a,b=list(x[0]),list(y[0])
    moves=[]
    now=a.copy()
    for i,name in enumerate(b):
        j=now.index(name)
        while j>i:
            moves.append(j)
            now[j-1],now[j]=now[j],now[j-1]
            j-=1
    perm=tuple(a.index(w) for w in b)
    assert now==b and len(moves)==sum(p>q for i,p in enumerate(perm) for q in perm[i+1:])
    # Distinct labels on a nonsymmetric box, as well as an empty box.
    for sizes in (list(range(1,len(a)+1)),[2,0]+[3]*(len(a)-2)):
        tokens={k:range(n) for k,n in zip(a,sizes)}
        def terms(order):
            return Counter(tuple(dict(zip(order,pt))[q] for q in x[1][1:]) for pt in product(*(tokens[k] for k in order)))
        assert terms(a)==terms(b)
    printed=len(re.findall(r"\bsum_comm\b",proof))
    return "".join(str(i+1) for i in perm),len(moves)," ".join(map(str,moves)),printed,left+" = "+right.strip()


def run(inputs,base,prev,out,src):
    db=connection(inputs)
    for name,table in [("subjects","s"),("direct","d"),("theorem-screen","t"),("site-queue","q"),("site-pairs","audit")]:
        db.read_parquet(str(out/(name+".parquet"))).create_view(table)
    db.read_csv(str(base/"files.csv"),header=True).create_view("files")
    hashes=dict(db.sql("select file,sha256 from files").fetchall())
    def lines(file):
        data=(src/file).read_bytes()
        assert hashlib.sha256(data).hexdigest()==hashes[file]
        return data.decode().split("\n")
    refs=db.sql("select id from k where name in ('Finset.sum_congr','Finset.sum_comm') order by id").fetchall()
    assert refs==[(13935,),(23615,)]
    db.sql("""create table candidates as select c from d where p in (13935,23615)
              group by c having count(*)=2""")
    records={}
    total=0
    for i,owner,name,file,lo,hi,n,h,mask,state in db.sql("""select id,s.declaration_id,name,file,start_line,end_line,
                   t.total,t.anchored,s.thm_mask,current_scope from candidates join t using(c) join s on s.id=t.c
                   left join q on q.declaration_id=s.declaration_id order by id""").fetchall():
        total+=1
        text=" ".join(" ".join(lines(file)[lo-1:hi]).split())
        result=parse(text)
        if not result:
            assert n>2,(owner,text[:170])
            continue
        perm,length,word,printed,identity=result
        records[i]=dict(declaration_id=owner,kernel=i,name=name,mask=mask,named_inputs=n,located=h,
               prior_scope=state or "earlier",target=SRC+file+f"#L{lo}-L{hi}",identity=identity,permutation=perm,
               minimum_swaps=length,one_shortest_sequence=word,printed_sum_comm=printed)
    assert total==6099
    write(out/"finite-methods.csv",list(records.values()))
    db.read_csv(str(out/"finite-methods.csv"),header=True).create_view("picked")
    used=[]
    for p,c,d,name,file,lo,hi,chosen,status in db.sql("""select d.p,d.c,s.declaration_id,s.name,s.file,s.start_line,s.end_line,
                 a.nearest_next_consumer=s.declaration_id,b.membership from d join picked z on d.p=z.kernel
                 join s a on a.id=d.p join s on s.id=d.c left join audit b on b.c=d.c and b.p=d.p
                 order by d.p,d.c""").fetchall():
        data=lines(file)
        token=records[p]["name"].rsplit(".",1)[-1]
        matches=[j for j in range(lo,hi+1) if re.search(r"(?<![\w'])"+re.escape(token)+r"(?![\w'])",data[j-1])]
        used.append(dict(producer=records[p]["declaration_id"],supplier=p,consumer=d,receiver=c,receiver_name=name,
            nearest=chosen,marker_test=status or "no marker",consumer_span=SRC+file+f"#L{lo}-L{hi}",
            matching_lines=" ".join(map(str,matches)),first_line=(SRC+file+"#L"+str(matches[0]) if matches else "")))
    write(out/"finite-consumers.csv",used)
    assert len([r for r in records.values() if r["named_inputs"]==2])==38
    assert all(r["minimum_swaps"]==r["printed_sum_comm"] for r in records.values() if r["named_inputs"]==2)
    summary=dict(screened=total,identities=len(records),permutations=dict(sorted(Counter(r["permutation"] for r in records.values()).items())),
                 swap_total=sum(r["minimum_swaps"] for r in records.values()),all_five=sum(r["mask"]==31 for r in records.values()),
                 consumers=len(used),distinct_consumers=len({v["receiver"] for v in used}),
                 matched_name=sum(bool(v["matching_lines"]) for v in used),
                 nearest=sum(bool(v["nearest"]) for v in used),
                 prior=dict(sorted(Counter(r['prior_scope'] for r in records.values()).items())),
                 marker_test=dict(sorted(Counter(r["marker_test"] for r in used if r["nearest"]).items())))
    (out/"finite-sites.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(summary)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
