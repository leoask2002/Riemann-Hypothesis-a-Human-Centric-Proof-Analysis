"""Extract named proposition uses and fully spelled applications of closed theorems."""
import argparse
from collections import Counter,defaultdict
import csv
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

from connections import write
from paths import connection
from successors import archived,read_inputs


class Skip(Exception):
    pass


def parse(body):
    # Deliberately small grammar: application, grouping and explicit names.
    # No binders, pattern matching, metavariables, anonymous arguments, notation
    # or projections in the accepted syntax. Every token has to resolve below.
    body=re.sub(r"^by\s+exact\s+","",body)
    parts=body.replace("("," ( ").replace(")"," ) ").split()
    stack=[[]]
    names=[]
    for part in parts:
        if part=="(":
            stack.append([])
        elif part==")":
            if len(stack)<2 or not stack[-1]:
                raise Skip("group")
            term=stack.pop()
            stack[-1].append(term)
        elif re.fullmatch(r"@?(?:[^\W\d][\w'₀-₉]*\.)*[^\W\d][\w'₀-₉]*",part) and part not in ("_","@_"):
            stack[-1].append(len(names))
            names.append(part.removeprefix("@").removeprefix("_root_."))
        else:
            raise Skip("syntax")
    if len(stack)!=1 or not stack[0]:
        raise Skip("group")
    return names,stack[0]


def resolve(names,refs):
    if len(refs)!=len(names):
        raise Skip("count")
    ids=[]
    for token in names:
        choices=[i for i,(s,_,_) in refs.items() if s==token or s.endswith("."+token)]
        if len(choices)!=1:
            raise Skip("ambiguous or absent")
        ids.append(choices[0])
    if set(ids)!=refs.keys():
        raise Skip("repetition")
    return ids


def unpack(term,ids,links,depth=0):
    if isinstance(term,int):
        return ids[term],0
    head,old=unpack(term[0],ids,links,depth)
    for j,u in enumerate(term[1:],1+old):
        child,_=unpack(u,ids,links,depth+1)
        links.append((head,j,child,depth))
    return head,old+len(term)-1


def applications(db,src,out):
    db.sql("""create table candidate as
          select x.declaration_id as consumer,x.main_id,x.file,x.start_line,x.end_line,
                 x.nearest_next_consumer,x.min_distance,x.name,k.refs_value as n,
                 k.value_tree=k.value_dag as no_sharing
          from x join k on k.id=x.main_id
          where k.kind='theorem' and k.refs_value>=2 and k.value_tree=2*k.refs_value-1
           and x.declaration_id is not null""")
    db.sql("""create table named_types as
              select x.declaration_id as consumer,x.main_id,x.file,x.start_line,x.end_line,
              x.nearest_next_consumer,x.min_distance,x.name from x join k on k.id=x.main_id
              where k.kind='theorem' and k.type_tree=1 and k.type_dag=1 and k.refs_type=1
              and x.declaration_id is not null""")
    db.sql("""create table use_refs as select e.src_id c,e.dst_id p,e.via from e
         semi join (select main_id from candidate union select main_id from named_types) a
         on e.src_id=a.main_id where via in ('type','value')""")
    db.sql("""create table prop as select t.consumer,t.main_id,t.name,t.file,t.start_line,t.end_line,
        t.nearest_next_consumer,k.id as supplier_id,k.name as supplier,k.kind as supplier_kind,
        k.origin as supplier_origin,p.declaration_id as producer,p.file as supplier_file,
        p.start_line as supplier_start,p.end_line as supplier_end
        from named_types t join use_refs r on r.c=t.main_id and r.via='type'
        join k on k.id=r.p left join x p on p.main_id=k.id""")
    assert db.sql("""select count(*),count(distinct consumer),
                   (select count(*) from named_types) from prop""").fetchone()==(22837,22837,22837)
    db.sql("select * from prop order by consumer").write_parquet(str(out/"propositions.parquet"),compression='zstd')
    refs=defaultdict(dict)
    for c,p,s,kind,b in db.sql("""select r.c,r.p,k.name,k.kind,b.declaration_id from use_refs r
        join candidate a on a.main_id=r.c join k on r.p=k.id left join x b on b.main_id=r.p
        where r.via='value' order by 1,2""").fetchall():
        refs[c][p]=(s,kind,b)
    hashes=dict(db.sql("select file,sha256 from files").fetchall())

    @lru_cache(maxsize=16)
    def lines(file):
        assert '..' not in Path(file).parts and not Path(file).is_absolute()
        blob=(src/file).read_bytes()
        assert hashlib.sha256(blob).hexdigest()==hashes[file]
        return blob.decode().split("\n")

    terms=[]
    edges=[]
    skips=[]
    qs=db.sql("select * from candidate order by file,start_line,consumer")
    for c,item,file,lo,hi,user,d,name,n,tree in qs.fetchall():
        data=refs[item]
        assert len(data)==n
        try:
            if not tree:
                raise Skip("sharing")
            if any(k!="theorem" for s,k,b in data.values()):
                raise Skip("non-theorem input")
            command="\n".join(lines(file)[lo-1:hi])
            if command.count(":=")!=1 or "/-" in command or "--" in command:
                raise Skip("command boundary")
            body=command.split(":=")[1].strip()
            names,term=parse(body)
            ids=resolve(names,data)
            links=[]
            head,arity=unpack(term,ids,links)
            assert len(links)==n-1 and len(set(b for a,j,b,l in links))==n-1
            assert set(b for a,j,b,l in links)==set(ids)-{head}
            dmax=max(l for a,j,b,l in links)+1
            scope="nested" if dmax>1 else "flat"
            terms.append(dict(consumer=c,name=name,file=file,start=lo,end=hi,main_id=item,
                              nearest_next_consumer=user,min_distance=d,form=scope,depth=dmax,
                              head_kernel=head,arity=arity,n=n,
                              source=" ".join(body.split()),tree=json.dumps(term,separators=(',',':')),
                              occurrences=" ".join(map(str,ids))))
            for j,p in enumerate(ids):
                h,pos,depth=next(((a,b,z) for a,b,u,z in links if u==p),(None,None,0))
                s,_,producer=data[p]
                edges.append(dict(consumer=c,main_id=item,index=j,kernel=p,producer=producer,
                                  name=s,token=names[j],applied_to=h,argument_position=pos,depth=depth))
        except Skip as err:
            skips.append(dict(consumer=c,main_id=item,reason=str(err)))
    assert len(terms)+len(skips)==len(refs)
    for f,rows in [('applications',terms),('arguments',edges),('rejected',skips)]:
        write(out/(f+".csv"),sorted(rows,key=lambda r:r["consumer"]))
        db.read_csv(str(out/(f+".csv")),header=True).create_view(f)
    return dict(screened=len(refs),accepted=len(terms),input_occurrences=len(edges),
                shape=dict(sorted(Counter(r["form"] for r in terms).items())),
                rejections=dict(sorted(Counter(r["reason"] for r in skips).items())))


def reconcile(db,out):
    # An archived pair must exist at the same two earlier IDs. The more
    # detailed role comes from the new proof inspection, never from distance.
    db.sql("""create table roles as
         select producer,consumer,'body relay' as role from relays where match_kind='two_owners'
         union all select producer,consumer,'named proposition' from prop where producer is not null
         union all select producer,consumer,if(applied_to is null,'head','argument')
             from arguments where producer is not null""")
    assert db.sql("select count(*)=count(distinct (producer,consumer)) from roles").fetchone()[0]
    db.sql("""create table reconciliation as select r.*,a.nearest_next_consumer as archived_next,
           p.kind_mask recorded_mask,p.semantic_disposition old_status,f.direct,f.owned,
           case when d.producer is not null then 'already'
                when a.nearest_next_consumer=r.consumer then 'successor'
                when p.producer is not null then 'example'
                else 'unconfirmed' end membership
           from roles r join b a on a.declaration_id=r.producer join b t on t.declaration_id=r.consumer
           left join pairs p using(producer,consumer) left join disp d using(producer,consumer)
           left join forest f using(producer,consumer)""")
    assert db.sql("select count(*)=(select count(*) from roles) from reconciliation").fetchone()[0]
    assert db.sql("""select count(*) from reconciliation where membership='successor'
               and (direct is null or (direct & if(role='named proposition',1,2))=0)""").fetchone()==(0,)
    db.sql("select * from reconciliation order by producer,consumer").write_parquet(
        str(out/"pair-roles.parquet"),compression='zstd')
    db.sql("""create table queue as select p.declaration_id,p.min_distance,
         a.consumer is not null as closed_application, q.consumer is not null as named_proposition,
         case when p.min_distance<=5 then 'source reading'
              when a.consumer is not null then 'application syntax'
              else 'pending' end as disposition from pending p left join applications a on a.consumer=p.declaration_id
          left join prop q on q.consumer=p.declaration_id""")
    db.sql("select * from queue order by declaration_id").write_parquet(
        str(out/"queue.parquet"),compression='zstd')
    counts=dict(db.sql("select disposition,count(*) from queue group by disposition order by 1").fetchall())
    assert sum(counts.values())==761638 and counts['source reading']==109
    new=db.sql("select count(*) from reconciliation where membership in ('successor','example')").fetchone()[0]
    return dict(roles=db.sql("""select role,membership,count(*) from reconciliation
                         group by 1,2 order by 1,2""").fetchall(),
                pair_additions=new,previous_pair_gap=8195353,remaining_pair_gap=8195353-new,
                named_types=db.sql("""select supplier_kind,supplier_origin,count(*),count(producer)
                           from prop group by 1,2 order by 1,2""").fetchall(),
                syntax_within_reading=db.sql("select count(*) from queue where min_distance<=5 and closed_application").fetchone()[0],
                declaration_scopes=counts,
                applications_by_depth=db.sql("select depth,count(*),max(n) from applications group by 1 order by 1").fetchall())


def main(inputs,base,out,src):
    db=connection(inputs)
    read_inputs(db,base,out)
    archived(db)
    db.read_csv(str(base/"files.csv"),header=True).create_view("files")
    db.read_parquet(str(out/"successors.parquet")).create_view("forest")
    result=applications(db,src,out)
    result.update(reconcile(db,out))
    print(result)
    (out/"compositions.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    args=argparse.ArgumentParser(description=__doc__)
    for k in ("inputs","base","out","src"):
        args.add_argument(k,type=Path)
    a=args.parse_args()
    main(a.inputs,a.base,a.out,a.src)
