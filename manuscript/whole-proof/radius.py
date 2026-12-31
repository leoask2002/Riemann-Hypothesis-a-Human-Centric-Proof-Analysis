"""Combine the two five-step readings and check the open-literature argument at every call."""
import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

from connections import read,write
from diagnostics import tables
from paths import connection
from successors import HERE,read_inputs

PIN="40e56bab026552e089d7afcfeff08d2defb9c005"
SOURCE="https://github.com/leanprover-community/riemann-hypothesis/blob/"+PIN+"/src/"
MODULE="Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/"
FILE=MODULE+"EveryCharacterOfLiteratureOfVWin.lean"
EXTRA={
 545102:("contract","For each regular algebraic polarized pair choose the representation, weight and weights at embeddings before the place comparisons in PropsB."),
 546375:("assembly","Choose an Artin map and a cusp prescription, extend it by exhaustion and multisegments, then verify the laws for this same extension. Uniqueness of the Artin witness is dropped."),
 543879:("forward","Returns tLift_holds_k. The row construction consumes this lift result."),
 545101:("contract","Continuity, semisimplicity, away comparisons for every permitted rc, weights and their conjugates, and the above-prime conditions with the required bridge."),
 289846:("proof","Installs the valuation of the completion, obtains properness and nontriviality, and supplies the local field instance used for the correspondence."),
 546429:("forward","Returns the exhaustion proof used to extend the cusp assignment."),
 546430:("forward","Returns the multisegment theorem used alongside exhaustion for the extension."),
 556318:("assembly","The cycle-height projection from direct heights and the complex Chern degree supply arDegree_of. The formal O argument is unused."),
 556495:("assembly","Packages 28 Hodge inputs. q12 used downstream is a separate theorem. A field number alone cannot locate a premise."),
 559049:("assembly","Combines a regular-character Green input, VWin and nonempty hypotheses. RecTExists also feeds the linked bound at two and three."),
 559312:("assembly","Combines the first eight inputs through deep_slim_use, constructs X and H, then calls topCovolG with Hodge and deformation data."),
}


def cases(db,lines,out):
    radius=read(out/"radius.csv")
    assert len(radius)==153 and len({r['declaration_id'] for r in radius})==153
    ids={int(r["declaration_id"]) for r in radius if r["queued"]=="true"}
    a,b=({int(r['declaration_id']):r for r in read(HERE/f"five-{v}.csv")} for v in ("a","b"))
    assert a.keys()==b.keys()==ids and len(ids)==109
    ep={int(r["id"]):r for r in read(HERE/"endpoints.csv")}
    cm={int(r["declaration_id"]):r for r in read(HERE/"receipts/common.csv")}
    expected=set(ep)|ids|EXTRA.keys()|cm.keys()
    assert {int(r["declaration_id"]) for r in radius}<=expected
    prior={int(r["declaration_id"]):r for r in radius}
    data=[]
    for i,r in prior.items():
        lo,hi=int(r['start_line']),int(r['end_line'])
        start=lines(r['file'])
        assert 1<=lo<=hi<=len(start) and any(v.strip() for v in start[lo-1:hi])
        dest=int(r["nearest_next_consumer"])
        if dest>=0:
            assert dest in prior and int(prior[dest]["min_distance"])+1==int(r["min_distance"])
        if i in ids:
            role=a[i]["role"] if a[i]['role']==b[i]['role'] else "proposition definition"
            why=a[i]["reading"]
            source="parallel readings"
        elif i in ep:
            role,why,source=ep[i]['role'],ep[i]['inference'],"earlier endpoint"
        elif i in cm:
            role,why,source="earlier common",cm[i]["reason"],"earlier common"
        else:
            role,why=EXTRA[i]
            source="additional reading"
        data.append({**r,"source_url":SOURCE+r['file']+f"#L{lo}-L{hi}","basis":source,
                     "role_a":a.get(i,{}).get("role",""),"role_b":b.get(i,{}).get("role",""),
                     "scope":role,"reading":why,"second_reading":b.get(i,{}).get("reading",""),
                     "consumer_name":prior.get(dest,{}).get("name","export")})
    different=sorted(i for i in ids if a[i]['role']!=b[i]['role'])
    assert different==[546585]
    write(out/"readings.csv",data)
    db.read_csv(str(out/"radius.csv"),header=True).create_view("r")
    assert db.sql("""select count(*) from r join x using(declaration_id,file,start_line,end_line,
              name,min_distance,nearest_next_consumer,main_id) left join pending p on r.declaration_id=p.declaration_id
              where r.queued=(p.declaration_id is not null)""").fetchone()==(153,)
    db.sql("""create table near as select r.declaration_id,k.id,k.name,k.shared_aux,k.aux_rule
              from r join x using(declaration_id) join k on x.decl=k.decl""")
    db.sql("""create table expanded as select p.declaration_id producer,t.declaration_id consumer,
                p.id raw_producer,p.name input_name,p.shared_aux input_shared,t.id raw_consumer,
                t.name output_name,t.shared_aux output_shared, e.via
                from e join near p on e.dst_id=p.id join near t on e.src_id=t.id
                join r on r.declaration_id=p.declaration_id
                where p.declaration_id<>t.declaration_id and e.via in ('type','value')""")
    db.sql("""select e.*,r.nearest_next_consumer=e.consumer is_selected
              from expanded e join r on e.producer=r.declaration_id
              order by producer,consumer,raw_producer,raw_consumer,via""").write_csv(
                str(out/"radius-edges.csv"),header=True)
    assert db.sql("""select count(distinct producer) from expanded e join r
           on e.producer=r.declaration_id and e.consumer=r.nearest_next_consumer""").fetchone()==(148,)
    assert set(db.sql("""select raw_producer,raw_consumer,via from expanded
               where producer=35632 and consumer in (35653,35680)""").fetchall()) >= {
                       (67163,67173,'value'),(87495,87496,'value')}
    return dict(reading_basis=dict(sorted(Counter(r['basis'] for r in data).items())),
                reader_roles=[dict(sorted(Counter(s['role'] for s in v.values()).items())) for v in (a,b)],
                differing=different,graph=dict(sorted(Counter(r['evidence'] for r in radius if r['evidence']).items())),
                within_radius_raw_rows=db.sql("select count(*) from expanded").fetchone()[0])


def wrappers(db,lines,out):
    # Exclude four specific routes using the displayed proof terms. The
    # resulting field sets are upper bounds. No proof-irrelevance reduction.
    skips={(556335,556334):"SOfStar 52-53",
           (556423,556349):"SPairs 15",
           (556403,556349):"ModularityOfHyps 13-14"}
    projected={}; recorded={}; code={}; rows=[]; calls=[]; slots=[]
    source=lines(FILE)
    q=db.execute("""select x.declaration_id,x.name,x.start_line,x.end_line,x.main_id,
           x.nearest_next_consumer,k.refs_value,k.value_tree,hb.removable,hd.removable
           from x join k on x.main_id=k.id left join hb on hb.name=x.decl
           left join hd on hd.name=x.decl where x.file=? and k.kind='theorem' order by x.start_line""",[FILE])
    for i,name,low,high,raw,user,refs,size,flag,dead in q.fetchall():
        block="\n".join(source[low-1:high])
        hdr,delim,body=block.partition(":=")
        if not delim:
            hdr,delim,body=block.partition(" where")
        # A structure literal introduced with 'where' has assignments inside.
        if " where" in hdr:
            hdr,delim,body=block.partition(" where")
        assert "(O : _root_.UpperTheory.LiteratureTheorems.OpenLiteratureStatements)" in hdr
        assert hdr.count("O : ")==1 and "/-" not in block and "--" not in block
        assert flag==dead and flag in (None,"0:O")
        direct=re.findall(r'\bO\.(\w+)',body)
        passed=re.findall(r"([\w']+) O\b(?!\.)",body)
        assert len(re.findall(r'\bO\b',body))==len(direct)+len(passed)
        actual=set(direct)
        all_fields=set(direct)
        for pos,callee in enumerate(passed,1):
            p=code[callee]
            omit=skips.get((i,p),"")
            if i==556349 and pos>1:
                omit="LlOf 18-21"
            if not omit:
                actual.update(projected[p])
            all_fields.update(recorded[p])
            calls.append(dict(caller=i,position_among_O_calls=pos,supplier=p,callee=callee,
                              exclude_from_bound=omit))
        assert not actual - all_fields
        projected[i],recorded[i]=actual,all_fields
        short=name.split('.')[-1]
        assert short not in code
        code[short]=i
        state=("absent" if not passed and not direct else
               "passes without projection" if not all_fields else
               "stopped by specialization" if not actual else "possible field use")
        rows.append(dict(declaration_id=i,name=name,main_id=raw,start=low,end=high,nearest_next_consumer=user,
                         O_calls=len(passed),direct_fields=" ".join(direct),syntax_fields=" ".join(sorted(all_fields)),
                         surviving_fields=" ".join(sorted(actual)),state=state,shore_binder=flag,
                         tree_nodes=size,value_references=refs,span=SOURCE+FILE+f"#L{low}-L{high}"))
        if i in [556493,556494,556495]:
            for j,s in enumerate(source[low:high],low+1):
                lhs,sep,rhs=s.strip().partition(" := ")
                assert sep
                slots.append(dict(package=i,line=j,field=lhs,expression=rhs))
    assert len(rows)==195 and len(slots)==141
    assert all(bool(projected[r["declaration_id"]])==(r["shore_binder"] is None) for r in rows)
    assert {r['declaration_id'] for r in rows if r['state']=='stopped by specialization'}=={556403,556404}
    assert len({s['expression'] for s in slots})==118
    write(out/"literature-inputs.csv",rows)
    write(out/"literature-calls.csv",calls)
    write(out/"literature-fields.csv",slots)
    sets=[set(s['expression'] for s in slots if s['package']==p) for p in (556493,556494,556495)]
    db.read_csv(str(out/"literature-inputs.csv"),header=True).create_view("lit")
    db.read_parquet(str(out/"queue.parquet")).create_view("q")
    db.sql("""select q.*,l.state as literature_state,
           if(q.disposition='pending' and l.state is not null,'literature argument',q.disposition)
           as updated_disposition from q left join lit l using(declaration_id)
           order by q.declaration_id""").write_parquet(str(out/"updated-queue.parquet"),compression='zstd')
    counts=dict(db.execute("""select updated_disposition,count(*) from read_parquet(?)
                   group by 1 order by 1""",[str(out/"updated-queue.parquet")]).fetchall())
    assert sum(counts.values())==761638
    return dict(states=dict(sorted(Counter(r['state'] for r in rows).items())),calls=len(calls),
                slots=[len(s) for s in sets],pair_intersections=[len(sets[i]&sets[j]) for i,j in ((0,1),(0,2),(1,2))],
                triple=len(set.intersection(*sets)),distinct_rhs=len(set.union(*sets)),queue=counts)


def main(inputs,base,out,src):
    db=connection(inputs)
    read_inputs(db,base,out)
    tables(db,inputs)
    hashes={r['file']:r['sha256'] for r in read(base/"files.csv")}

    @lru_cache(maxsize=64)
    def lines(file):
        byte=(src/file).read_bytes()
        assert hashlib.sha256(byte).hexdigest()==hashes[file]
        return byte.decode().split("\n")
    result=cases(db,lines,out)
    result.update(wrappers(db,lines,out))
    print(result)
    (out/"radius.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    args=argparse.ArgumentParser(description=__doc__)
    for k in ("inputs","base","out","src"):
        args.add_argument(k,type=Path)
    a=args.parse_args()
    main(a.inputs,a.base,a.out,a.src)
