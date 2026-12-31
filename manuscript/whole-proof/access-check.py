"""Follow the exceptional sets and every still uncredited crosswalk successor."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from connections import write
from paths import connection
from access import ROOT

# Producer, successor, consumer pinpoint, contribution, missing inference or scope.
READ={
474964:(482579,135,"Nonnegativity of the totalized quotient of lengths by ramification.","Conversion sends infinity to zero. Finiteness needs a separate argument."),
482579:(511489,113,"Specialize normalized nonnegativity to enlarge the filtered character sum to an orbit.","No implication of finiteness, and no estimate on the larger sum."),
482483:(482643,56,"The consumer takes the exterior branch and only its first two consequences at line 59.","It uses prime-to-order and the squared local component, without consuming the full case list."),
482606:(482643,56,"Case IV names an interior prime, weight at least two and odd adjusted character order.","Carried in the specialized theorem type. The selected exterior branch at line 56 discards this alternative."),
514688:(514631,62,"Substitute the rank equality and recover equality of finite sets from their injective images before applying G.","Equality of image sets would not recover the original sets without injectivity."),
519466:(519467,31,"Choose a late threshold at half the power slack to absorb the constant times log Y.","The consumer uses the absolute constant times the width and requests the window after taking a maximum."),
552444:(552462,22,"Build the existential core data after the native set equality at lines 17–21.","Construction by unfolding. The reference does not prove the assumed chain bounds."),
903102:(903104,93,"Build an equivalence from the native projection, then take cardinalities.","Cardinality alone would not justify the pointwise sum identity."),
468538:(554567,27,"The SquareSt matching hypothesis TA is passed to twisted_constant_existence.","The similarly named indefinite hypothesis is a different binder. This use presupposes agreement."),
484240:(484259,40,"Union at most one close integer per center. The dyadic consumer fixes c, then requests the exceptional set at the power cutoff on line 46.","Strict distance and the fixed cardinal cap matter. Later avoidance of scale bands is separate."),
500724:(500251,76,"This is the conclusion of the one-character theorem. Its proof reduces to unramified coefficients at 78–95.","Type reference only. It states the target, and cannot count as an earlier application of that theorem."),
514581:(514582,33,"Exclude each removed Euler factor in the primitive descent of a strip zero.","Positive real part is essential to this modulus estimate. The principal guard at one is handled separately.")
}


def run(inputs,src,base,prev,last,out):
    db=connection(inputs)
    for f,k in [(base/"declarations","x"),(prev/"successors","w"),(last/"latest-queue","q"),
                (last/"credits","pc"),(out/"pending-access","pa")]:
        db.read_parquet(str(f)+".parquet").create_view(k)
    for k in ["crosswalk","access"]:
        db.read_csv(str(out/(k+".csv")),header=True).create_view(k)
    def rowset(sql):
        return {int(t[0]) for t in db.sql(sql).fetchall()}
    def one(sql):
        return db.sql(sql).fetchone()
    bits=dict(db.sql("select test,bit::ubigint from access where export='union'").fetchall())
    def hit(t):
        return f"((lost_union & {bits[t]}::ubigint)<>0)"
    def difference(t):
        return rowset(f"from pa select declaration_id where {hit(t+'.F')}<>{hit(t+'.B')}")
    only=rowset("from pa select declaration_id where "+hit('five')+" and not ("+
                " or ".join(hit(t) for t in bits if t.startswith('G'))+")")
    assert one("select count(*) from pa where bit_count(lost_union & "+
          str(sum(v for k,v in bits.items() if k.startswith("G")))+"::ubigint)>1")== (0,)
    assert one("""select countif(x.comparison='folded_only'),countif(x.comparison='no_same_file_name')
            from x join q using(declaration_id) where x.main_id is null and latest_scope='pending'""")== (2108,69)
    assert only=={474964,482483,482579,482606}
    assert difference("J-native")=={514688,552444,903102}
    assert difference("J-log")=={519466}
    manual=only|difference("J-native")|difference("J-log")
    assert one("""select count(*),countif(x.own_mask=31),countif(q.latest_scope='pending')
               from pa join x using(declaration_id,main_id) join q using(declaration_id)""")== (736351,)*3
    assert one("""select count(*),countif(w.direct=1),countif(w.direct=2),countif(w.direct=3)
               from crosswalk a join w on w.producer=a.declaration_id and w.consumer=a.next_id""")== (108,3,104,1)
    pending_pairs=rowset("""select a.declaration_id from crosswalk a join w on w.producer=a.declaration_id
               and w.consumer=a.next_id anti join pc using(producer,consumer)""")
    assert set(READ)==manual|pending_pairs
    db.execute("""create temp table additions as select w.*,c.phase earlier,q.latest_scope,
        x.file pf,x.start_line pl,x.end_line pr,x.name p_name,x.main_id p,
        y.file cf,y.start_line cl,y.end_line cr,y.name c_name,y.main_id c
        from w join x on w.producer=x.declaration_id join x y on w.consumer=y.declaration_id
        left join pc c using(producer,consumer) left join q on q.declaration_id=w.producer
        where w.producer in """+str(tuple(READ)))
    assert one("""select count(*),count(distinct producer),countif(earlier is null),
                 countif(latest_scope='pending') from additions""")== (12,12,7,9)
    assert one("""select count(*) from (select a.producer,bit_or(case when via='type' then 1
                when via='value' then 2 else 0 end) m,a.direct from additions a
                join e on a.c=e.src_id and a.p=e.dst_id group by all having m=direct)""")== (12,)
    records=[]
    for i,user,d,pr,status,pf,a,b,name,cf,u,v,caller in db.sql("""select producer,consumer,direct,earlier,
             latest_scope,pf,pl,pr,p_name,cf,cl,cr,c_name from additions order by producer""").fetchall():
        nextuser,line,claim,limit=READ[i]
        assert user==nextuser and u<=line<=v
        data=(src/pf).read_bytes()
        text=(src/cf).read_bytes()
        assert text.split(b"\n")[line-1].strip() and data.split(b"\n")[a-1].strip()
        records.append(dict(producer=i,consumer=user,mask=d,prior_pair=pr or "uncredited",
            prior_declaration=status or "outside queue",target=name,source=ROOT+pf+f"#L{a}-L{b}",
            target_sha256=sha256(data).hexdigest(),caller=caller,application=ROOT+cf+f"#L{u}-L{v}",
            application_sha256=sha256(text).hexdigest(),pinpoint=line,role=claim,limit=limit))
    write(out/"access-uses.csv",records)
    db.sql("""create temp view fresh as select * from pc union all
               select producer,consumer,'junction role' from additions where earlier is null""")
    db.sql("""create temp view queue as select q.*,case when latest_scope='pending'
          and declaration_id in (select producer from additions) then 'junction role'
          else latest_scope end as host_scope from q""")
    assert one("select count(*),count(distinct(producer,consumer)) from fresh")== (505290,505290)
    assert one("select count(*),countif(host_scope='pending') from queue")== (761638,738519)
    db.sql("select * from fresh order by producer,consumer").write_parquet(str(out/"credits.parquet"),compression="zstd")
    db.sql("select * from queue order by declaration_id").write_parquet(str(out/"queue.parquet"),compression="zstd")
    result=dict(earlier_pending=738528,named_tested=736351,no_named_test=2177,reviewed_roles=12,
                new_declarations=9,pending=738519,pair_scope=505290,new_pairs=7,pending_pairs=8197645-505290)
    (out/"host-review.json").write_text(json.dumps(result,indent=2)+"\n")
    print(result)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
