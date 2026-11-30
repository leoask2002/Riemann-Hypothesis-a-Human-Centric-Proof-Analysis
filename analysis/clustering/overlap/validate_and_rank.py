"""Independent membership/neighbor checks and interpretable reports for the complete cohort."""
import argparse
import csv
import json
import math
import sqlite3
from array import array
from pathlib import Path

import numpy as np
import pandas as pd


def read_sets(path):
    raw=np.fromfile(path,'<i4')
    cursor=0
    while cursor<len(raw):
        count=int(raw[cursor]);cursor+=1
        yield tuple(raw[cursor:cursor+count].tolist())
        cursor+=count
    assert cursor==len(raw)


def context_checks(folder, label, head, column, db, rng):
    rows=list(read_sets(folder/(label+'.bin')))
    n=len(head)
    df=np.fromfile(folder/(label+'-df.i32'),'<i4')
    mult=np.bincount(head[column],minlength=len(rows))
    assert np.array_equal(mult,np.fromfile(folder/(label+'-sizes.i32'),'<i4'))
    lookup={r:i for i,r in enumerate(rows)}
    assert len(lookup)==len(rows) and rows[0]==()
    inverted={}
    pairs=pd.read_csv(folder/(label+'-neighbors.tsv'),sep='\t')
    weighted_pairs=pd.read_csv(folder/(label+'-weighted-neighbors.tsv'),sep='\t')
    checked={}
    weighted_checked={}
    for r in pairs.itertuples(index=False):
        x,y=set(rows[r.class_a]),set(rows[r.class_b]); shared=x&y;union=x|y
        assert len(shared)==r.intersection and len(union)==r.union and 10*len(shared)>=7*len(union)
        assert mult[r.class_a]*mult[r.class_b]==r.induced_theorem_pairs
        for tokens,expected in [(shared,r.weighted_shared),(union,r.weighted_union)]:
            m=sum(1+math.log((1+n)/(1+int(df[t]))) for t in tokens)
            assert math.isclose(m,expected,rel_tol=1e-12)
        checked.setdefault(r.class_a,set()).add(r.class_b)
        checked.setdefault(r.class_b,set()).add(r.class_a)
    for r in weighted_pairs.itertuples(index=False):
        x,y=set(rows[r.class_a]),set(rows[r.class_b]); shared=x&y;union=x|y
        assert len(shared)>=2 and len(shared)==r.intersection and len(union)==r.union
        shared_mass=sum(1+math.log((1+n)/(1+int(df[t]))) for t in shared)
        total_mass=sum(1+math.log((1+n)/(1+int(df[t]))) for t in union)
        assert math.isclose(shared_mass,r.weighted_shared,rel_tol=1e-12)
        assert math.isclose(total_mass,r.weighted_union,rel_tol=1e-12)
        assert shared_mass/total_mass>=0.7-1e-12
        assert mult[r.class_a]*mult[r.class_b]==r.induced_theorem_pairs
        assert (10*len(shared)>=7*len(union)) == (r.class_b in checked.get(r.class_a,set()))
        weighted_checked.setdefault(r.class_a,set()).add(r.class_b)
        weighted_checked.setdefault(r.class_b,set()).add(r.class_a)
    # Independent all-neighbors cross-check: expand every posting touched by sampled classes,
    # an exhaustive candidate pool for *any* positive unweighted intersection.
    multi=np.flatnonzero(np.array([len(r) for r in rows])>=2)
    matched=sorted(checked)
    sample=set(rng.choice(multi,min(192,len(multi)),replace=False).tolist())
    sample.update(rng.choice(matched,min(64,len(matched)),replace=False).tolist())
    sample.update(rng.choice(sorted(weighted_checked),64,replace=False).tolist())
    needed={t for g in sample for t in rows[g]}
    for g,tokens in enumerate(rows):
        for t in tokens:
            if t in needed: inverted.setdefault(t,[]).append(g)
    verifications=0
    for g in sample:
        s=set(rows[g]); pool={other for t in s for other in inverted[t]};pool.discard(g)
        actual=set(); weighted_actual=set()
        for other in pool:
            inter=s.intersection(rows[other]);hit=len(inter);union=len(s)+len(rows[other])-hit
            if hit>=2 and 10*hit>=7*union: actual.add(other)
            if hit>=2:
                sw=sum(1+math.log((1+n)/(1+int(df[t]))) for t in inter)
                uw=sum(1+math.log((1+n)/(1+int(df[t]))) for t in s.union(rows[other]))
                if sw/uw>=0.7: weighted_actual.add(other)
        assert actual==checked.get(g,set())
        assert weighted_actual==weighted_checked.get(g,set())
        verifications+=len(pool)
    # Native project IDs remain sufficient to look up full names and scopes in rankings.sqlite.
    with (folder/(label+'-classes.tsv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['class','member_count','context_size','sorted_context_node_ids'])
        for g,items in enumerate(rows):
            w.writerow([g,mult[g],len(items),' '.join(map(str,items))])
    reps=head.groupby(column)['node_id'].first().to_dict()
    def node(i):
        v=db.execute('select id,name,file,line,section from nodes where id=?',(int(i),)).fetchone()
        return dict(v)
    examples=[]
    pairs['support_score']=pairs.intersection*pairs.weighted_shared/pairs.weighted_union
    pairs['j']=pairs.intersection/pairs.union
    pairs['wj']=pairs.weighted_shared/pairs.weighted_union
    examplesets=[pairs.sort_values(['support_score','class_a','class_b'],ascending=[False,True,True]).head(6),
                 pairs.assign(delta=pairs.j-pairs.wj).sort_values('delta',ascending=False).head(2)]
    for frame in examplesets:
        for r in frame.itertuples(index=False):
            a,b=int(r.class_a),int(r.class_b);common=set(rows[a])&set(rows[b])
            anchors=sorted(common,key=lambda i:(df[i],i))[:3]
            examples.append({'a':node(reps[a]),'b':node(reps[b]),'class_a':a,'class_b':b,
                'intersection':r.intersection,'union':r.union,'weighted':r.wj,
                'a_count':int(mult[a]),'b_count':int(mult[b]),'anchors':[node(i) for i in anchors]})
    # Deterministic cohort checks for heavily used and reverse-proof examples.
    gateway={}
    for name in ['riemannHypothesis','riemannZeta_eq_zero_re','UpperTheory.FinalTheorems.everyCharacter',
                 'UpperTheory.FinalTheorems.everyCharacter_of_row','GlobalTheory.LocalData.isLocalField',
                 'UpperTheory.Lit.every_character_of_theta_integrals_local_matching','Deduction.zeroFree_of_rpow_window']:
        r=db.execute('select id from nodes where name=?',(name,)).fetchall()
        assert len(r)==1
        decl=r[0]['id']; g=int(head.loc[head.node_id==decl,column].iloc[0])
        gateway[name]={'node':decl,'class':g,'size':len(rows[g]),'members':int(mult[g]),'tokens': [node(j) for j in rows[g][:7]]}
    # Show a pair recovered only with rarity weights.
    weighted_only=weighted_pairs[10*weighted_pairs.intersection<7*weighted_pairs.union].copy()
    weighted_only['weighted_j']=weighted_only.weighted_shared/weighted_only.weighted_union
    z=weighted_only.sort_values(['weighted_j','class_a','class_b'],ascending=[False,True,True]).iloc[0]
    zpair={'a':node(reps[int(z.class_a)]),'b':node(reps[int(z.class_b)]),'intersection':int(z.intersection),'union':int(z.union),'weighted':z.weighted_j}
    return {'verified_reported_class_pairs':len(pairs),'verified_weighted_class_pairs':len(weighted_pairs),'weight_only_example':zpair,'independent_sample_classes':len(sample),
        'independent_pair_checks':verifications,'examples':examples,'gateways':gateway}


def communities(folder,head,db):
    c=pd.read_csv(folder/'communities.tsv',sep='\t')
    m=pd.read_csv(folder/'community-membership.tsv',sep='\t')
    freq=np.fromfile(folder/'premises-sizes.i32','<i4')
    df=np.fromfile(folder/'premises-df.i32','<i4')
    n=len(head)
    assert np.array_equal(c.community.to_numpy(),np.arange(1,len(c)+1))
    assert not m.duplicated().any()
    rows=list(read_sets(folder/'premises.bin'))
    # Check every membership, all component token identities, and the totals per family.
    g=m.premise_class.to_numpy(); cls=m.community.to_numpy()
    support=np.bincount(cls,weights=freq[g])[1:].astype(np.int64)
    assert np.array_equal(support,c.theorem_members) and np.array_equal(np.bincount(cls)[1:],c.distinct_premise_contexts)
    assert ((support>=3)&(c.distinct_premise_contexts>=2)).all()
    a=c.premise_a.to_numpy();b=c.premise_b.to_numpy()
    for gid, cid in zip(g,cls):
        ss=rows[gid]
        assert a[cid-1] in ss and b[cid-1] in ss and a[cid-1]<b[cid-1]
    c['cosine']=support/np.sqrt(df[a].astype(float)*df[b])
    c['strength']=c.cosine*np.log1p(support)
    c['lift']=support*n/(df[a].astype(float)*df[b])
    c['jaccard']=support/(df[a].astype(float)+df[b]-support)
    ordered=m.merge(c[['community','strength']],on='community',validate='many_to_one')
    ordered.sort_values(['premise_class','strength','community'],ascending=[True,False,True],inplace=True)
    group=ordered.groupby('premise_class',sort=False)
    rank=group.cumcount()
    first=ordered[rank==0].set_index('premise_class').community
    second=ordered[rank==1].set_index('premise_class').community
    result=head[['node_id','premise_class']].copy()
    result['family_count']=result.premise_class.map(group.size()).fillna(0).astype(int)
    result['strongest_family']=result.premise_class.map(first).fillna(0).astype(int)
    result['second_family']=result.premise_class.map(second).fillna(0).astype(int)
    result[['node_id','family_count','strongest_family','second_family']].to_csv(folder/'strongest-family.tsv',sep='\t',index=False)
    c.to_csv(folder/'families-with-weights.tsv',sep='\t',index=False,float_format='%.12g')
    assert result.family_count.sum()==support.sum()
    def node(i):
        return dict(db.execute('select id,name,file,line,section from nodes where id=?',(int(i),)).fetchone())
    reps=head.groupby('premise_class').node_id.first()
    def describe(cid):
        if cid==0: return None
        x=c.iloc[cid-1]; groups=m.loc[m.community==cid,'premise_class'].tolist()
        return {'id':int(cid),'support':int(x.theorem_members),'classes':int(x.distinct_premise_contexts),
                'cosine':x.cosine,'strength':x.strength,'lift':x.lift,'a':node(x.premise_a),'b':node(x.premise_b),
                'examples':[node(reps[g]) for g in groups[:3]]}
    strong=[describe(int(i)) for i in c.sort_values(['strength','community'],ascending=[False,True]).community.head(5)]
    popular=[describe(int(i)) for i in c.sort_values(['theorem_members','community'],ascending=[False,True]).community.head(3)]
    target={}
    examples=['UpperTheory.FinalTheorems.everyCharacter','UpperTheory.FinalTheorems.everyCharacter_of_row',
        'UpperTheory.Lit.every_character_of_theta_integrals_local_matching','UpperTheory.Comparison₂.core_gm',
        'UpperTheory.Top.topDesWin','Formalism.HC.level_of_tiedWin','GlobalTheory.LocalData.isLocalField',
        'Deduction.zeroFree_of_rpow_window','PositivityTheory.Pf1.HilbertSamuelMoriwaki.hsChain']
    for name in examples:
        row=db.execute('select id from nodes where name=?',(name,)).fetchone()
        record=result.loc[result.node_id==row[0]].iloc[0]
        target[name]={'id':int(record.node_id),'families':int(record.family_count),
                      'strongest':describe(int(record.strongest_family)),'second':describe(int(record.second_family))}
    return {'min3':len(c),'min5':int((support>=5).sum()),'min10':int((support>=10).sum()),'min20':int((support>=20).sum()),
        'min3_min3different':int((c.distinct_premise_contexts>=3).sum()),'any':int((result.family_count>=1).sum()),
        'multiple':int((result.family_count>=2).sum()),'individual_memberships':int(support.sum()),
        'max_memberships':int(result.family_count.max()),'strong':strong,'popular':popular,'target':target}


def main(base,folder):
    db=sqlite3.connect((base/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True);db.row_factory=sqlite3.Row
    head=pd.read_csv(folder/'theorem-context.tsv',sep='\t')
    assert len(head)==818755 and head.node_id.is_unique and head.node_id.is_monotonic_increasing
    r={'communities':communities(folder,head,db)}
    targets=pd.read_sql_query('select n.id as node_id,s.target_mask from nodes n join scores s on s.id=n.id where n.is_theorem=1',db)
    fam=pd.read_csv(folder/'strongest-family.tsv',sep='\t').merge(targets,on='node_id',validate='one_to_one')
    r['target_coverage']={}
    for name,mask in [('release',np.ones(len(fam),bool)),('at_least_one_target',fam.target_mask!=0),('all_five',fam.target_mask==31),('outside',fam.target_mask==0)]:
        f=fam[mask];r['target_coverage'][name]={'all':len(f),'in_family':int((f.family_count>0).sum()),'in_multiple':int((f.family_count>1).sum())}
    # Publish strongest family IDs early so they can join other methods in parallel.
    print(json.dumps({'weighted_families_saved':len(head),'any':r['communities']['any']}),flush=True)
    for mode, column in [('premises','premise_class'),('users','user_class')]:
        r[mode]=context_checks(folder,mode,head,column,db,np.random.default_rng(463022))
    (folder/'verification-and-examples.json').write_text(json.dumps(r,indent=2,ensure_ascii=False),encoding='utf-8')
    print('independent checks passed',flush=True);db.close()


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('results',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.results,a.output)
