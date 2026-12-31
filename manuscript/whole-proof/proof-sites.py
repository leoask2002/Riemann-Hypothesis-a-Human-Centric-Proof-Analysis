"""Locate named theorem inputs in the pinned source, separately from structural reachability."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
from pathlib import Path
import re

from paths import connection


def raw(db,base,out):
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    db.read_csv(str(base/"files.csv"),header=True).create_view("files")
    db.sql("""create table names as select id,name,origin,thm_mask from k
        where kind='theorem' and in_cone and (origin<>'project' or aux_rule='self')""")
    db.sql("""create table subjects as select n.id,n.name,n.thm_mask,
       x.file_id,x.file,x.start_line,x.end_line,x.command_kind,x.declaration_id,
       x.nearest_next_consumer,x.min_distance
       from names n join x on n.id=x.main_id and n.name=x.decl
       where n.origin='project' and x.own_mask=n.thm_mask""")
    assert db.sql("select count(*),count(distinct id),count(declaration_id) from subjects").fetchone()==(651774,651774,651688)
    assert db.sql("select count(*) from names where origin='project'").fetchone()==(651774,)
    db.sql("""create table arrows as select e.src_id as c,e.dst_id as p from e
        semi join subjects s on e.src_id=s.id semi join names n on e.dst_id=n.id where via='value'""")
    db.sql("select c,p from arrows order by c,p").write_parquet(str(out/"direct.parquet"),compression="zstd")
    db.sql("select * from subjects order by id").write_parquet(str(out/"subjects.parquet"),compression="zstd")
    print("direct named theorem inputs",db.sql("select count(*) from arrows").fetchone()[0],flush=True)


# Every match needs both a written name at one of these markers inside the
# proof and corroboration by the kernel value. It does not imply necessity.
IDENT=r"[^\W\d][\w'₀-₉]*(?:\.[^\W\d][\w'₀-₉]*)*"
MARK=re.compile(r"(?P<marker>:=|(?<![\w'.])(?:exact|apply|refine|using|from|specialize|apply_fun|convert)\b"
                r"|(?<![\w'.])(?:erw|rw|rwa|simp only|simpa only|simp|simpa)\b(?=[ \t]*\[))"
                r"[ \t]*(?:\[[ \t]*(?:←[ \t]*)?)?(?:\([ \t]*)?@?(?P<name>"+IDENT+r")(?![\w'.])")
START=re.compile(r"[ \t]*(?:\([ \t]*)?@?("+IDENT+r")(?![\w'.])")
COMMAND=re.compile(r"(?:^|\s)(?:theorem|lemma)\s+("+IDENT+r")(?=[\s:{(\[])")
SKIP=re.compile(r'/[-]|--|-/|["\x60«»]|\b(?:where|macro|syntax)\b')


OPEN={"(":")","[":"]","{":"}","⦃":"⦄","⟨":"⟩"}
STRUCTURE=re.compile(r":=|[()[\]{}⦃⦄⟨⟩]|\b(?:let|have|if|match|by|do|show)\b")


def split_proof(body):
    stack=[]
    for m in STRUCTURE.finditer(body):
        tok=m[0]
        if tok in OPEN:
            stack.append(OPEN[tok])
        elif tok in OPEN.values():
            if not stack or stack.pop()!=tok:
                return None
        elif not stack:
            return m.start() if tok==":=" else None
    return None


def scan(body,first,refs,names):
    if not refs:
        return "no named inputs",[]
    if SKIP.search(body):
        return "unsupported text",[]
    cut=split_proof(body)
    if cut is None:
        return "assignment",[]
    header,rhs=body[:cut],body[cut+2:]
    if not COMMAND.search(header):
        return "command",[]
    heads=defaultdict(list)
    for p in refs:
        heads[names[p].rsplit(".",1)[-1]].append(p)
    rows=[]
    begin=first+header.count("\n")
    pending=True
    for j,line in enumerate(rhs.split("\n")):
        if not line.strip():
            continue
        found=[]
        if pending:
            start=START.match(line)
            if start:
                found.append(("term",start[1],start.start(1)))
            pending=False
        for m in MARK.finditer(line):
            found.append((m["marker"],m["name"],m.start("name")))
        for tag,token,col in found:
            key=token.removeprefix("_root_.")
            options=[p for p in heads.get(key.rsplit(".",1)[-1],())
                       if names[p]==key or names[p].endswith("."+key)]
            if len(options)!=1 or len(key)<2 or key in ("this","that","fun","by","show","let","have","intro","rfl","match","do"):
                continue
            pid=options[0]
            column=col+1+(len(header.rsplit("\n",1)[-1])+2 if j==0 else 0)
            rows.append((pid,begin+j,column,tag,token))
    return "scanned",rows


def signatures(db,src,out):
    names=dict(db.sql("select id,name from names").fetchall())
    expected={f:h for f,h in db.sql("select file,sha256 from files").fetchall()}
    q=db.execute("""select s.file,s.start_line,s.end_line,s.id,s.command_kind,
        list(a.p order by a.p) filter(where a.p is not null) from subjects s left join arrows a
        on s.id=a.c group by all order by 1,2,3,4""")
    last=None
    counts=Counter()
    with (out/"written.csv").open("w") as w,(out/"screen.csv").open("w") as v:
        sites=csv.writer(w,lineterminator="\n")
        tests=csv.writer(v,lineterminator="\n")
        sites.writerow(("c","p","line","column_num","marker","token"))
        tests.writerow(("c","test","total","found"))
        while batch:=q.fetchmany(4096):
            for file,lo,hi,c,kind,refs in batch:
                if file!=last:
                    assert not Path(file).is_absolute() and ".." not in Path(file).parts
                    blob=(src/file).read_bytes()
                    assert hashlib.sha256(blob).hexdigest()==expected[file]
                    lines=blob.decode().split("\n")
                    last=file
                assert 1<=lo<=hi<=len(lines)
                refs=refs or []
                state,rows=(scan("\n".join(lines[lo-1:hi]),lo,refs,names)
                            if kind in ("theorem","lemma") else ("other command",[]))
                counts[state]+=1
                for p,num,col,marker,token in rows:
                    assert lo<=num<=hi and lines[num-1][col-1:col-1+len(token)]==token
                    sites.writerow((c,p,num,col,marker,token))
                tests.writerow((c,state,len(refs),len({r[0] for r in rows})))
    print("source tests",counts,flush=True)


def main(inputs,base,previous,out,src):
    out.mkdir(exist_ok=True,parents=True)
    db=connection(inputs)
    raw(db,base,out)
    signatures(db,src,out)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("inputs","base","previous","out","src"):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    main(a.inputs,a.base,a.previous,a.out,a.src)
