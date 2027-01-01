"""Compare closed pairs and conditional frequencies on the fixed Review 26 sample."""
from collections import Counter,defaultdict
import csv
from fractions import Fraction
from hashlib import file_digest
from pathlib import Path
import sys

import duckdb

R=Path(__file__).resolve().parent/'receipts'
RULES=['theorem','prefix','all']
BATCHES={'nesting-register':'e8d22270da08dd11f638fd521c008660ac672c4e044f8eb7f4538265455612d5',
         'scope-readings':'9f22a7d33e08eb6bb709eb0728e8a6bc42217d2da8cb0c8859f405ee8d74ca12'}


def digest(path):
    with path.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def read(path):
    with path.open(newline='') as f: return list(csv.DictReader(f))


def save(path,fields,rows):
    with path.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)


def at_least(row,n=20):
    return row['groups']>=2 and row['heads']>=n


def calc(db,rule,edges,sample,anchors):
    db.sql('create or replace temp table e as select c::int c,p::int p from ('+edges+')')
    assert db.sql('select count(*),count(distinct(c,p)),countif(c<=p) from e').fetchone()==(
        [1438979,1441771,3068391][RULES.index(rule)],)*2+(0,)
    # All contexts contain every retained supplier, even those absent from
    # the anchor list. Projecting each context onto the anchors would create
    # spurious closed pairs.
    db.sql('create or replace temp table sets as select c,list(p order by p) ps from e group by c')
    contexts,weights,by_head=[],[],{}
    by_context=defaultdict(set)
    by_id=defaultdict(set)
    complete={}
    first=db.sql('select c,ps from sets order by c')
    while rows:=first.fetchmany(10000):
        for c,ps in rows:
            keys=anchors.intersection(ps)
            if not keys: continue
            row=tuple(ps)
            j=complete.get(row)
            if j is None:
                j=len(contexts);complete[row]=j
                contexts.append(row);weights.append(0)
                for p in keys: by_context[p].add(j)
            weights[j]+=1
            by_head[c]=j
            for p in keys: by_id[p].add(c)
    # Independent SQL counts from the occurrence table and complete contexts.
    matches=db.sql("""select a,b,count(*) n,count(distinct ps) contexts
        from targets join e l on a=l.p join e r on b=r.p and l.c=r.c join sets t on t.c=l.c
        group by a,b""").fetchall()
    counts={(a,b):(n,m) for a,b,n,m in matches}
    assert set(counts)==set(sample)
    results={}
    for (a,b),reviewed in sorted(sample.items()):
        common=by_id[a] & by_id[b]
        groups=by_context[a] & by_context[b]
        assert reviewed<=common and groups=={by_head[h] for h in common}
        assert counts[a,b]==(len(common),len(groups))==(sum(weights[g] for g in groups),len(groups))
        closure=set(contexts[min(groups)])
        for g in groups: closure.intersection_update(contexts[g])
        assert {a,b}<=closure
        # Independent closure by uncompressed occurrences. For every candidate
        # in the first witness an excluded premise has a rejecting witness.
        freq=Counter(p for h in common for p in contexts[by_head[h]])
        assert closure=={p for p,n in freq.items() if n==len(common)}
        extra=closure-{a,b}
        reduced=closure & anchors
        r=dict(heads=len(common),groups=len(groups),closed=not extra,extra=len(extra),
               outside=len(closure-anchors),false_if_filtered=bool(extra) and reduced=={a,b},
               left=len(by_id[a]),right=len(by_id[b]),
               left_to_right=Fraction(len(common),len(by_id[a])),
               right_to_left=Fraction(len(common),len(by_id[b])),
               first=min(common),outside_left=min(by_id[a]-common,default=''),
               outside_right=min(by_id[b]-common,default=''),
               extra_ids=' '.join(map(str,sorted(extra))),reviewed=len(reviewed))
        assert (not r['outside_left'])==(r['left_to_right']==1)
        assert (not r['outside_right'])==(r['right_to_left']==1)
        results[a,b]=r
    return results


def probe_paths(db,out,results):
    selected=[(88516,88518,88521),(1334146,1334147,1334149)]
    focus=[];records=[]
    for a,b,via in selected:
        raw=db.execute("select c,p,depth,via,named from fronts where p in (?,?)",[a,b]).fetchall()
        routes={(c,p):(n,d) for c,p,d,n,m in raw}
        heads=[{c for c,p,d,n,m in raw if m==1 and c!=333844 and p==id_} for id_ in (a,b)]
        both=heads[0]&heads[1]
        assert len(both)==results[a,b]['heads']
        counters=Counter()
        for c in sorted(both):
            key=[]
            for p in (a,b):
                seq=[c]
                while seq[-1]!=p:
                    nxt,d=routes[seq[-1],p]
                    assert nxt<seq[-1] and len(seq)+d-1==routes[c,p][1]
                    seq.append(nxt)
                if c in (90850,1334678,1334705,1334712,1359914):
                    records.append([a,b,c,p,'>'.join(map(str,seq))])
                key.append('direct' if len(seq)==2 else 'via' if via in seq else 'other')
            counters[tuple(key)]+=1
        for (x,y),n in sorted(counters.items()):
            focus.append([a,b,via,x,y,n])
    save(out/'families27-focus.csv','left_id right_id through left_kind right_kind heads',focus)
    save(out/'families27-paths.csv','left_id right_id head target route',records)


def run(z,w,out):
    out.mkdir(parents=True,exist_ok=True)
    db=duckdb.connect()
    db.sql("set threads=3")
    db.sql("set memory_limit='4GB'")
    for key,folder,file,table in [('nesting-digest',z,'arcs.csv','old'),
            ('scope-helpers-digest',R,'prefix-arcs.csv','additions'),
            ('bridges27-digests',w,'fronts.csv','fronts')]:
        [r]=[r for r in read(R/(key+'.csv')) if r['file']==file]
        assert digest(folder/file)==r['sha256']
        db.read_csv(str(folder/file),header=True).create_view(table)
    sample=defaultdict(set)
    for batch,sha in BATCHES.items():
        path=R/(batch+'.csv')
        assert digest(path)==sha
        for r in read(path):
            c,a,b=[int(r[i]) for i in ['c','left_id','right_id']]
            assert a<b<c and c not in sample[a,b]
            sample[a,b].add(c)
    assert len(sample)==5735 and sum(map(len,sample.values()))==5806
    anchors={p for pair in sample for p in pair}
    db.sql('create table targets(a int,b int)')
    db.executemany('insert into targets values (?,?)',sorted(sample))
    sources=['select c,p from old','select c,p from old union all select c,p from additions',
             'select c,p from fronts where named=1 and c<>333844']
    # 333844 has one supplier in the first two graphs, none of them an anchor.
    assert db.sql('select count(*) from old where c=333844').fetchone()==(1,)
    assert 333827 not in anchors and 1007346 not in anchors
    print('Anchors',len(anchors),flush=True)
    allrows=[]; summaries=[]; data={}
    for rule,query in zip(RULES,sources):
        data[rule]=res=calc(db,rule,query,sample,anchors)
        for (a,b),r in res.items():
            allrows.append([rule,a,b,*r.values()])
        for test,predicate in [('any',lambda r:True),('two_contexts',lambda r:r['groups']>=2),
                               ('twenty_heads',lambda r:r['heads']>=20),
                               ('both',at_least),('both40',lambda r:at_least(r,40)),
                               ('both80',lambda r:at_least(r,80))]:
            values=[r for r in res.values() if predicate(r)]
            summaries.append([rule,test,len(values),sum(r['closed'] for r in values),
                sum(r['false_if_filtered'] for r in values),sum(r['heads'] for r in values),
                sum(r['reviewed'] for r in values),sum(r['left_to_right']==1 for r in values),
                sum(r['right_to_left']==1 for r in values),sum(r['left']==r['right']==r['heads'] for r in values),
                max((r['heads'] for r in values),default=0)])
        print(rule,summaries[-6:],flush=True)
    save(out/'families.csv','rule left_id right_id '+' '.join(next(iter(data['all'].values())).keys()),allrows)
    save(out/'families27-summary.csv','rule filter pairs closed false_if_filtered occurrences reviewed perfect_left_to_right perfect_right_to_left perfect_both max_heads',summaries)
    transitions=[]
    examples=[]
    for u,v in [('theorem','prefix'),('prefix','all'),('theorem','all')]:
        old,new=data[u],data[v]
        assert all(old[p]['heads']<=new[p]['heads'] for p in sample)
        for metric,measure in [('heads',lambda r:r['heads']),('contexts',lambda r:r['groups']),
              ('closed',lambda r:r['closed']),('both',at_least),('left_to_right',lambda r:r['left_to_right']),
              ('right_to_left',lambda r:r['right_to_left'])]:
            signs=Counter()
            picked={}
            for pair in sorted(sample):
                x,y=measure(old[pair]),measure(new[pair])
                sign=(y>x)-(y<x);signs[sign]+=1
                if sign: picked.setdefault(sign,pair)
            transitions.append([u,v,metric,signs[-1],signs[0],signs[1]])
            for sign,pair in sorted(picked.items()):
                for key in [u,v]:
                    r=data[key][pair]
                    examples.append([u,v,metric,sign,key,*pair,r['heads'],r['groups'],r['closed'],
                        r['left'],r['right'],r['left_to_right'],r['right_to_left'],r['first'],
                        r['outside_left'],r['outside_right'],r['extra'],r['extra_ids'].split(' ')[0]])
    print('Changes',transitions,flush=True)
    save(out/'families27-changes.csv','before after measure decrease same increase',transitions)
    save(out/'families27-examples.csv','before after measure sign rule left_id right_id heads groups closed left right left_to_right right_to_left first outside_left outside_right extra first_extra',examples)
    probe_paths(db,out,data['all'])
    file=out/'families.csv'
    save(out/'families27-digest.csv','file bytes sha256 records anchors',[[file.name,file.stat().st_size,digest(file),len(allrows),len(anchors)]])


if __name__=='__main__':
    if not __debug__: raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
