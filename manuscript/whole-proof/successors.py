"""Intersect the archived successor forest with raw kernel uses. No graph imputation."""
from argparse import ArgumentParser
from pathlib import Path
import json
import tempfile
import zipfile

import numpy as np
import pandas as pd

from bridge import AUDIT, ZIPHASH
from paths import check, connection

HERE = Path(__file__).resolve().parent


def read_inputs(db,base,out):
    out.mkdir(parents=True,exist_ok=True)
    db.read_parquet(str(base/"declarations.parquet")).create_view("x")
    db.read_csv(str(base/"relays.csv"),header=True).create_view("relays")
    db.read_csv(str(HERE/"endpoints.csv"),header=True).create_view("ep")
    db.read_csv(str(HERE/"receipts/common.csv"),header=True).create_view("cm")
    db.sql("""create temp view pending as select x.* from x
             anti join (select * from relays where match_kind='two_owners') r on x.declaration_id=r.consumer
             anti join ep on x.declaration_id=ep.id anti join cm using(declaration_id)
             where x.reverse_index_status='unassigned_semantic_review'""")
    assert db.sql("select count(*) from pending").fetchone()==(761638,)


def archived(db):
    path=AUDIT/"rh-backwards-audit.zip"
    check(path,ZIPHASH)
    with zipfile.ZipFile(path) as z,tempfile.TemporaryDirectory() as tmp:
        for i in (1,2):
            z.extract(f"declarations-{i}.csv.gz",tmp)
        z.extract("explicit-pairs.csv",tmp)
        assert Path(tmp,"explicit-pairs.csv").read_bytes()==(AUDIT/"explicit-pairs.csv").read_bytes()
        db.execute("""create temp table b as select declaration_id, name, file, line, export_mask,
                   min_distance, nearest_next_consumer,reverse_index_status from read_csv(?,
                   types={'operation_occurrences':'varchar','pilot_disposition':'varchar'})""",
                   [str(Path(tmp,"declarations-*.csv.gz"))])
        db.execute("create temp table pairs as select * from read_csv(?)",[str(Path(tmp,"explicit-pairs.csv"))])
    assert db.sql("select count(*),count(distinct declaration_id) from b").fetchone()==(807003,807003)
    assert db.sql("""select count(*) from b join x using(declaration_id,name,file,line,export_mask,
                  min_distance,nearest_next_consumer,reverse_index_status)""").fetchone()==(807003,)
    db.sql("""create view disp as select * from pairs where semantic_disposition<>'example_reference_only'""")
    assert db.sql("""select count(*) from disp join b a on producer=a.declaration_id
                  join b t on consumer=t.declaration_id""").fetchone()==(2292,)
    assert db.sql("""select count(*),countif(p.min_distance=c.min_distance+1 and
                  (p.export_mask&c.export_mask)=c.export_mask) from b p
                  join b c on c.declaration_id=p.nearest_next_consumer""").fetchone()==(806998,806998)
    assert db.sql("""select count(*) from b where min_distance=0 and nearest_next_consumer=-1""").fetchone()==(5,)


def match_all(db,out):
    # The index into each output array is an earlier producer ID. A zero mask is
    # absence of corroboration under this exact rule, not absence of an old edge.
    size=1063440
    nxt=np.full(size,-1,np.int32)
    b=db.sql("select declaration_id p,nearest_next_consumer c from b").fetchnumpy()
    nxt[b["p"]]=b["c"]
    kd=db.sql("""select k.id,coalesce(x.declaration_id,-1)::int d,
              k.shared_aux,coalesce(k.id=x.main_id,false) named
              from k left join x on k.decl=x.decl order by k.id""").fetchnumpy()
    assert np.array_equal(kd["id"],np.arange(len(kd["id"])))
    owner=kd['d']
    main,shared=kd["named"],kd["shared_aux"]
    masks={s:np.zeros(size,np.uint8) for s in ('direct','owned','shared')}
    # Inspect every raw edge. No shared or imported node is promoted to a main constant.
    scan=db.execute("""select dst_id::int p,src_id::int c,
                    if(via='type',1,2)::utinyint v from e where via in ('type','value')""")
    while len(frame:=scan.fetch_df_chunk(512)):
        a,t,v=(frame[k].to_numpy() for k in ('p','c','v'))
        p,c=owner[a],owner[t]
        keep=(p>=0)&(c>=0)&(nxt[p]==c)
        a,t,v,p=a[keep],t[keep],v[keep],p[keep]
        for key,s in (('direct',main[a]&main[t]),('owned',~(shared[a]|shared[t])),
                      ('shared',shared[a]|shared[t])):
            np.bitwise_or.at(masks[key],p[s],v[s])
    assert np.all((masks['direct']&masks['owned'])==masks['direct'])
    idx=np.where(nxt>=0)[0]
    db.register("masks",pd.DataFrame(dict(producer=idx,consumer=nxt[idx],**{k:v[idx] for k,v in masks.items()})))
    db.sql("""create table forest as select m.*,b.min_distance,b.export_mask,
               p.kind_mask older_if_recorded,p.semantic_disposition,
               case when direct>0 then 'named' when owned>0 then 'generated'
                    when shared>0 then 'shared_only' else 'unresolved' end evidence,
               r.consumer_kernel is not null as verified_relay,
               d.producer is not null as previously_reviewed
             from masks m join b on m.producer=b.declaration_id
             left join pairs p using(producer,consumer) left join disp d using(producer,consumer)
             left join (select * from relays where match_kind='two_owners') r using(producer,consumer)""")
    assert db.sql("select count(*),count(distinct producer) from forest").fetchone()==(806998,806998)
    db.sql("select * from forest order by producer").write_parquet(str(out/"successors.parquet"),compression='zstd')
    db.sql("""select producer,consumer,direct,owned,shared,older_if_recorded,previously_reviewed
              from forest where verified_relay order by producer""").write_csv(str(out/"forward-members.csv"),header=True)
    db.sql("""select r.producer,r.consumer,r.consumer_kernel,r.supplier_kernel,
              p.nearest_next_consumer, ep.kind_mask recorded_mask,
              case when d.producer is not null then 'already'
                   when s.producer is not null then 'successor'
                   when ep.producer is not null then 'example'
                   else 'unconfirmed' end membership
              from relays r join b p on p.declaration_id=r.producer
              left join forest s using(producer,consumer) left join pairs ep using(producer,consumer)
              left join disp d using(producer,consumer)
              where match_kind='two_owners' order by r.producer,r.consumer"""
          ).write_csv(str(out/"relay-status.csv"), header=True)
    db.read_csv(str(out/"relay-status.csv"),header=True).create_view('status')
    relay=dict(db.sql("select membership,count(*) from status group by 1 order by 1").fetchall())
    assert sum(relay.values())==43097
    assert db.sql("""select count(*) from forest where verified_relay and direct&2=0""").fetchone()==(0,)
    db.sql("""select x.declaration_id,x.file,x.start_line,x.end_line,x.name,x.min_distance,x.nearest_next_consumer,
            p.declaration_id is not null as queued,f.direct,f.owned,f.shared,f.evidence,x.main_id,
            x.reverse_index_status
            from x left join pending p using(declaration_id) left join forest f on x.declaration_id=f.producer
            where x.min_distance<=5 order by x.min_distance,x.nearest_next_consumer,x.declaration_id"""
           ).write_csv(str(out/"radius.csv"),header=True)
    return dict(evidence=dict(db.sql("select evidence,count(*) from forest group by 1 order by 1").fetchall()),
                named_masks=dict(db.sql("select direct,count(*) from forest group by 1 order by 1").fetchall()),
                relay=relay,
                older_relay_masks=db.sql("""select older_if_recorded,direct,count(*) from forest
                      where verified_relay group by 1,2 order by 1,2""").fetchall(),
                radius=db.sql("""select x.min_distance,count(*),count(p.declaration_id) from x
                 left join pending p using(declaration_id) where x.min_distance<=5 group by 1 order by 1""").fetchall())


def main(inputs,base,out):
    db=connection(inputs)
    read_inputs(db,base,out)
    archived(db)
    result=match_all(db,out)
    print(result)
    (out/"successors.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    args=ArgumentParser(description=__doc__)
    for k in ("inputs","base","out"):
        args.add_argument(k,type=Path)
    a=args.parse_args()
    main(a.inputs,a.base,a.out)
