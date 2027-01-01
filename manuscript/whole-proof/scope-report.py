"""Reconcile the route anchors, compare both graphs and validate detours against actual references."""
from collections import Counter,defaultdict
import csv
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import csr_matrix
from paths import ROOTS,connection,check

R=Path(__file__).resolve().parent/"receipts"
N=1484733
ROOT_IDS=[1484704,1484707,1484709,1484723,1484728]


def read(file):
    with file.open(newline="") as f:
        return list(csv.DictReader(f))


def run(work,index,out):
    db=connection(work)
    check(index/"pairs.csv",read(R/"address-digest.csv")[0]["sha256"])
    def save(name,fields,data):
        with (out/("scope-"+name+".csv")).open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(fields.split())
            w.writerows(data)
    def graph(key):
        data=np.memmap(out/(key+".bin"),dtype="<i4",mode="r")
        assert data[0]==N and len(data)==3+N+data[1]
        return csr_matrix((np.ones(data[1],np.uint8),data[3+N:],data[2:3+N]),shape=(N,N))
    def row(g,i):
        return g.indices[g.indptr[i]:g.indptr[i+1]]
    named=db.sql("select id from k where kind='theorem' and origin='project' and aux_rule='self' order by id").fetchnumpy()["id"]
    assert len(named)==651774
    labels=["union",*ROOTS]
    views=["body","theorem"]
    forests={key:[np.memmap(out/f"{key}{i}.bin",dtype="<i4",mode="r",shape=(4,N+1)) for i in range(6)] for key in views}
    def inside(t,a,b):
        _,entry,size,_=t
        return (entry[a]>=0)&(entry[a]<=entry[b])&(entry[b]<entry[a]+size[a])
    masks={key:sum(((f[0]>=0).astype(np.int32)<<(j-1)) for j,f in enumerate(fs) if j) for key,fs in forests.items()}
    totals=[]
    for key,fs in forests.items():
        assert np.array_equal(fs[0][0,:N]>=0,masks[key][:N]>0)
        for i,t in enumerate(fs):
            par,entry,size,depth=t
            root=N if not i else ROOT_IDS[i-1]
            assert size[root]==np.count_nonzero(entry>=0)
            assert par[root]==root and np.count_nonzero(par==np.arange(N+1))==1
            largest=np.argmax(np.where(np.arange(N)!=root,size[:N],-1))
            totals.append([key,labels[i],int(size[root])-(i==0),np.count_nonzero(entry[named]>=0),
                           (size[:N]>1).sum(),(par[:N]==root).sum()-(i>0),depth.max(),largest,size[largest]])
    save("roots","universe root vertices named_theorems nonleaves children depth largest proper_size",totals)
    assert not np.any(masks["theorem"] & ~masks["body"])
    print("Tree totals",totals[0],totals[6])
    assert np.count_nonzero(masks["body"][:N])==1452198
    assert np.count_nonzero(masks["body"][:N]==31)==1452166
    # Inspect every incoming kernel reference to named theorems outside the
    # value closure. Both have one incoming type reference, reachable from all roots.
    missing=named[masks["body"][named]==0].tolist()
    assert missing==[333844,1007346]
    refs=db.execute("""select a.id,a.name,a.file,a.start_line,a.end_line,a.thm_mask,
                       e.via,b.id,b.name,b.file,b.start_line,b.end_line,b.thm_mask
                       from e join k a on a.id=e.dst_id join k b on b.id=e.src_id
                       where a.id=any(?) order by a.id,b.id,e.via""",[missing]).fetchall()
    assert [(r[0],r[5],r[6],r[7],r[12]) for r in refs]==[
            (333844,31,"type",333847,31),(1007346,31,"type",1007348,31)]
    assert all(masks["body"][r[7]]==31 for r in refs)
    save("exceptions","id name file lo hi full_mask body_mask via consumer consumer_name consumer_file consumer_lo consumer_hi consumer_full_mask consumer_body_mask",
         [[*r[:6],masks["body"][r[0]],*r[6:],masks["body"][r[7]]] for r in refs])
    # In G31 the surviving reference and the deleted one coexist in the SAME
    # proof body. The source explicitly projects h : ChainTied.
    assert db.sql("""select src_id,dst_id,via from e where src_id in (142831,144635)
                     and dst_id in (142798,142831) order by all""").fetchall()==[
        (142831,142798,"value"),(144635,142798,"value"),
        (144635,142831,"type"),(144635,142831,"value")]
    # Compare all 4,880,686 triples. Null theorem masks mean no root reaches
    # the consumer in the named-only traversal, even if the consumer is indexed.
    db.read_csv(str(index/"pairs.csv"),header=True).create_view("idx")
    db.read_csv(str(out/"scope-selected.csv"),header=True).create_view("sel")
    data=db.sql("select ordinal,c,left_id,right_id,body_mask from idx order by ordinal").fetchnumpy()
    c,a,b=[data[x] for x in ("c","left_id","right_id")]
    assert np.array_equal(masks["body"][c],data["body_mask"])
    table=forests["body"][0]
    reach=forests["theorem"][0]
    codes=[]
    for t in [table,reach]:
        found=t[0,c]>=0
        assert not np.any(found & (inside(t,a,b)|inside(t,b,a)))
        codes.append(np.where(found,inside(t,c,a).astype(int)+inside(t,c,b),3))
    full,simple=codes
    assert not np.any((simple!=3)&(simple<full))
    changed=np.flatnonzero(full!=simple)
    absent=np.count_nonzero(simple==3)
    altered=np.count_nonzero((reach[0,named]>=0)&(reach[0,named]!=table[0,named]))
    assert (len(changed),absent,altered)==(103089,71040,11347)
    comparison=out/"comparison.csv"
    with comparison.open("w",newline="") as stream:
        w=csv.writer(stream,lineterminator="\n")
        w.writerow(["ordinal","c","left_id","right_id","body_count","theorem_count"])
        w.writerows([data["ordinal"][i],c[i],a[i],b[i],full[i],"absent" if simple[i]==3 else simple[i]] for i in changed)
    save("changes","file bytes sha256 changed_pairs absent_pairs inflated_pairs changed_parents",
         [[comparison.name,comparison.stat().st_size,sha256(comparison.read_bytes()).hexdigest(),
           len(changed),absent,len(changed)-absent,altered]])
    def breakdown(subset,idx):
        counts=np.bincount((4*full+simple)[idx],minlength=12)
        return [[subset,k//4,k%4 if k%4<3 else "absent",n] for k,n in enumerate(counts) if n]
    checked=np.array([int(r["ordinal"])-1 for r in read(R/"nesting-register.csv")])
    stats=breakdown("all",slice(None))+breakdown("review25",checked)
    save("pair-scope","population dominated_body dominated_theorem pairs",stats)
    print("Pairs",stats)
    assert db.sql("""select countif(n!=common_users) from (select left_id,right_id,count(*) n
            from idx group by all) join sel using(left_id,right_id)""").fetchone()==(0,)
    # Independent checks of both projections and the exact shell rule.
    t=graph("theorem"); u=t.transpose().tocsr()
    keys=set()
    for r in read(out/"scope-selected.csv"):
        i,j=map(int,(r['left_id'],r['right_id']))
        assert i<j and (i,j) not in keys
        keys.add((i,j))
        for g,k in [(t,"common_inputs"),(u,"common_users")]:
            assert len(set(row(g,i)).intersection(row(g,j)))==int(r[k])
    hist=read(out/"scope-overlap.csv")
    for g,k in [(t,"common_users"),(u,"common_inputs")]:
        deg=np.diff(g.indptr).astype(np.int64)
        assert sum(int(r[k])*int(r['combinations']) for r in hist)==int((deg*(deg-1)//2).sum())
    shells=np.memmap(out/"shells.bin",mode="r",dtype="<i4",shape=(N,4))
    assert np.all(shells[:,0]==np.diff(u.indptr)) and int(shells.sum())==11320238
    # The original 132 placements include repeated labels and the forwarding row.
    detours=read(out/"scope-detours.csv")
    tests={}
    res=defaultdict(set)
    original=graph("body")
    addresses=set()
    for r in detours:
        block,dst,mask,num=[int(r[k]) for k in ("avoid","destination","mask","root")]
        tests[block,dst]=mask
        assert int(not inside(table,block,dst))==bool(mask)
        possible=sum(1<<i for i,f in enumerate(forests["body"][1:]) if f[0,dst]>=0 and not inside(f,block,dst))
        assert possible==mask
        if num==0:
            assert not mask and not r["route"]
            continue
        seq=[int(k) for k in r["route"].split(">")]
        assert seq[0]==ROOT_IDS[num-1] and seq[-1]==dst and block not in seq
        assert int(r["steps"])==len(seq)-1 and num not in res[block,dst]
        res[block,dst].add(num)
        addresses.update(seq)
        for i,j in zip(seq,seq[1:]):
            assert j in row(original,i)
    assert len(tests)==135
    for k,mask in tests.items():
        assert sum(1<<(i-1) for i in res[k])==mask
    print("Removed meeting",Counter(tests.values()),"detours",sum(map(len,res.values())))
    placements=[]
    anchors=set()
    expected=set()
    for r in read(R/"connections.csv"):
        if r["test"]!="value": continue
        left,right=map(int,[r["left_kernel"],r["right_kernel"]])
        cut=int(r["meeting"] or -1)
        record=[r["id"],r["population"],r["left"],r["right"],r["relation"],left,right,r["meeting"]]
        if cut>=0: anchors.add(cut)
        for x in (left,right):
            anchors.add(x)
            if x==cut or cut<0: record.append("self" if x==cut else "no meeting")
            else:
                expected.add((cut,x));record.append(tests[cut,x])
        placements.append(record)
    assert expected==set(tests) and len(placements)==132
    save("placements","id population original_left original_right relation left_id right_id meeting left_avoidance right_avoidance",placements)
    addresses.update(anchors)
    locs=db.execute("select id,name,file,start_line,end_line,kind,aux_rule from k where id=any(?) order by id",[sorted(addresses)]).fetchall()
    save("nodes","id name file lo hi kind auxiliary body_mask theorem_mask",[
        [*r,masks['body'][r[0]],masks['theorem'][r[0]]] for r in locs])
    sitecounts=[]
    set_named=set(named)
    for x in sorted(anchors):
        d=[x]
        for key in views:
            p,t0,s,h=forests[key][0]
            d.extend([masks[key][x],p[x],s[x],h[x]])
        if x in set_named:
            cur={x};seen={x}
            for j in range(4):
                cur={int(y) for v in cur for y in row(u,v)}-seen
                assert len(cur)==shells[x,j]
                seen.update(cur)
            d.extend([*shells[x],len(seen)-1])
        else: d.extend([""]*5)
        sitecounts.append(d)
    save("anchors","id body_mask body_parent body_count body_depth theorem_mask theorem_parent theorem_count theorem_depth users1 users2 users3 users4 through4",sitecounts)
    # A compact byte pin for each large generated output.
    save("digests","file bytes sha256",[[p.name,p.stat().st_size,sha256(p.read_bytes()).hexdigest()] for p in sorted(out.glob("*.bin")) if p.stem in ("shells","body","theorem") or p.stem[:-1] in views])


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path,sys.argv[1:]))
