"""Join deterministic runs by release ID and quantify agreement and directed flow."""
import csv
import json
import sqlite3
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent
CLUSTERS=HERE.parent
ANALYSIS=CLUSTERS.parent


def contingency(a,b):
    x,u=np.unique(a,return_inverse=True); y,v=np.unique(b,return_inverse=True)
    m=np.bincount(u*len(y)+v,minlength=len(x)*len(y)).reshape(len(x),len(y))
    return x,y,m


def compare(a,b):
    x,y,t=contingency(a,b)
    t=t.astype('float64'); rows=t.sum(axis=1); cols=t.sum(axis=0); n=t.sum()
    choose=lambda v: (v*(v-1)/2).sum()
    joint=choose(t); pa=choose(rows); pb=choose(cols); expected=pa*pb/(n*(n-1)/2)
    ari=(joint-expected)/((pa+pb)/2-expected)
    p=t/n; r=rows/n; c=cols/n
    pos=p>0; mutual=(p[pos]*np.log(p[pos]/(r[:,None]*c[None,:])[pos])).sum()
    entropy=-np.sum(r*np.log(r))-np.sum(c*np.log(c))
    return {'n':int(n),'groups_left':len(x),'groups_right':len(y),'ARI':float(ari),'NMI_arithmetic':float(2*mutual/entropy),
            'best_right_per_left':float(t.max(axis=1).sum()/n),'best_left_per_right':float(t.max(axis=0).sum()/n)}


def main():
    sdir=CLUSTERS/'statistical/output'; hdir=CLUSTERS/'hierarchy/output'
    with zipfile.ZipFile(sdir/'statistical-memberships.zip') as z:
        with z.open('memberships.tsv') as f:
            all_rows=pd.read_csv(f,sep='\t',dtype='int32').set_index('node_id')
    families=pd.read_csv(CLUSTERS/'overlap/out/strongest-family.tsv',sep='\t',dtype='int32').set_index('node_id')
    assert all_rows.index.is_unique and families.index.is_unique
    assert np.array_equal(families.index,all_rows.index)
    all_rows=all_rows.join(families)
    hier=np.load(hdir/'assignments.npz'); h_ids=hier['id']
    trans=np.load(hdir/'transitive_assignments.npz'); assert np.array_equal(h_ids,trans['id'])
    assert np.array_equal(all_rows.index[all_rows.five_target_mask!=0],h_ids)
    assert np.array_equal(all_rows.loc[h_ids,'five_target_mask'],hier['target_mask'])
    col_map={'pbs5':hier['overlap_leaf']//10000,'pbs25':hier['overlap_leaf']//1000,'pbs125':hier['overlap_leaf']//100,
             'pbs3125':hier['overlap_leaf'],'weighted25':hier['weighted_leaf']//1000,'transitive125':trans['package']}
    for k,v in col_map.items():
        all_rows[k]=np.int32(0);all_rows.loc[h_ids,k]=v
    with zipfile.ZipFile(CLUSTERS/'communities/output/community-memberships.zip') as z:
        with z.open('memberships.tsv') as f:
            community=pd.read_csv(f,sep='\t',dtype='int32').set_index('node_id')
    assert community.index.is_unique and np.array_equal(community.index,all_rows.index)
    all_rows=all_rows.join(community.rename(columns={'community_gamma1':'graph_community','community_gamma2':'graph_community_gamma2'}))
    assert np.array_equal(all_rows.graph_community>0,all_rows.context_cluster>0)
    db=sqlite3.connect((ANALYSIS/'results/rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    cols='s.id AS node_id, s.heat_milli AS release_heat_x1000, s.direct AS release_direct_users, s.w2 AS release_walks_2, s.w3 AS release_walks_3, s.target_distance AS nearest_headline_distance'
    prior=pd.read_sql_query('SELECT '+cols+' FROM scores s JOIN nodes n ON n.id=s.id WHERE n.is_theorem=1 ORDER BY s.id',db).set_index('node_id')
    assert np.array_equal(prior.index,all_rows.index); all_rows=all_rows.join(prior)
    all_rows.to_csv(HERE/'all-assignments.tsv',sep='\t',lineterminator='\n')
    statements=all_rows[all_rows.context_cluster>0]; target=statements[statements.five_target_mask>0]
    comparisons=[]
    pairs=[('context_cluster','ward_cluster'),('context_cluster','heat_cluster'),('context_cluster','premises_cluster'),
           ('context_cluster','pbs5'),('context_cluster','pbs25'),('context_cluster','pbs125'),
           ('pbs25','weighted25'),('pbs125','transitive125'),('context_cluster','strongest_family'),
           ('context_cluster','graph_community'),('pbs125','graph_community'),('graph_community','graph_community_gamma2')]
    for scope,f in [('all classified',statements),('five targets',target)]:
        for a,b in pairs:
            if scope=='all classified' and (a.startswith('pbs') or b.startswith('pbs')):
                continue
            g=f[(f[a]>0)&(f[b]>0)]
            comparisons.append(dict(scope=scope,left=a,right=b,**compare(g[a],g[b])))
    comparisons=pd.DataFrame(comparisons);comparisons.to_csv(HERE/'agreement.csv',index=False)
    profiles=pd.read_csv(sdir/'cluster-profiles.csv').set_index('cluster')
    offsets=np.load(ANALYSIS/'results/offsets.npy',mmap_mode='r'); dst=np.load(ANALYSIS/'results/dest.npy',mmap_mode='r')
    flags=np.load(ANALYSIS/'results/edge_kind_mask.npy',mmap_mode='r')
    src=np.repeat(np.arange(len(offsets)-1,dtype=np.int32),np.diff(offsets))
    groups=np.zeros(len(offsets)-1,dtype=np.int32); groups[all_rows.index]=all_rows.context_cluster
    masks=np.zeros(len(groups),dtype=np.uint8);masks[all_rows.index]=all_rows.five_target_mask
    qualifying=(flags&2!=0)&(groups[src]>0)&(groups[dst]>0)
    src=src[qualifying]; dst=dst[qualifying]
    assert len(src)==1699281
    k=int(groups.max()); flows=[]; report={'groups':{},'flow':{},'agreement':comparisons.to_dict(orient='records')}
    for i in range(1,k+1):
        row=profiles.loc[i]
        if isinstance(row,pd.DataFrame): row=row[row.method=='context'].iloc[0]
        report['groups'][i]={key:str(row[key]) for key in ('main_source_section','main_prerequisite_section','main_consumer_section','representative_name')}
    for scope,keep in [('release',np.ones(len(src),dtype=bool)),('target_union',(masks[src]>0)&(masks[dst]>0))]:
        u,v=src[keep],dst[keep];key=(groups[u]-1)*k+(groups[v]-1)
        totals=np.bincount(key,minlength=k*k).reshape(k,k); first=np.full(k*k,len(key),dtype=np.int64)
        # Original input is sorted by prerequisite ID and then consumer ID. Pick a reproducible example per cell.
        np.minimum.at(first,key,np.arange(len(key)))
        witnesses={}
        for i,j in zip(*np.nonzero(totals)):
            ix=first[i*k+j]; a,b=int(u[ix]),int(v[ix]); witnesses[f'{i+1},{j+1}']=[a,b]
            count=int(totals[i,j]); flows.append((scope,i+1,j+1,count,count/int(totals[i].sum()),count/int(totals[:,j].sum()),a,b))
        report['flow'][scope]={'matrix':totals.tolist(),'pairs':len(key),'within_fraction':float(totals.trace()/len(key)),
            'witnesses':witnesses,'occupied':int(np.sum(totals>0))}
    with (HERE/'directed-flow.csv').open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f);w.writerow(['scope','prerequisite_group','consumer_group','pairs','fraction_of_source_group_outflow','fraction_of_destination_group_inflow','witness_prerequisite','witness_consumer']);w.writerows(flows)
    wids=set(v for s in report['flow'].values() for pair in s['witnesses'].values() for v in pair)
    report['anchors']={i:db.execute('select name,file,line from nodes where id=?',(i,)).fetchone() for i in sorted(wids)}
    cross=pd.crosstab(target.pbs5,target.context_cluster).reindex(index=range(1,6),columns=range(1,k+1),fill_value=0)
    report['pbs_by_context']=cross.values.tolist()
    cross.to_csv(HERE/'pbs5-by-context.csv')
    report['cohorts']={'all_theorems':len(all_rows),'context_positive':len(statements),'target_union':len(h_ids),
        'both_target_and_context':len(target),'target_context_unassigned':len(h_ids)-len(target),
        'target_and_family':int((target.family_count>0).sum())}
    with (ANALYSIS/'pillars/source_anchors.csv').open(encoding='utf8',newline='') as f:
        anchors=list(csv.DictReader(f))
    panel=[]
    for row in anchors:
        i=int(row['id'])
        if i in all_rows.index:
            panel.append({'id':i,'name':row['name'],'file':row['file'],'line':row['published_line'],**{c:int(all_rows.loc[i,c]) for c in all_rows.columns}})
    pd.DataFrame(panel).to_csv(HERE/'source-verified-landmarks.csv',index=False)
    report['landmarks']=panel; pd.DataFrame(flows,columns=['scope','a','b','pairs','rowfrac','colfrac','u','v']).query('a!=b').sort_values('pairs',ascending=False).groupby('scope').head(5).to_csv(HERE/'largest-between-groups.csv',index=False)
    (HERE/'integrated.json').write_text(json.dumps(report,ensure_ascii=False,separators=(',',':')),encoding='utf8')
    with zipfile.ZipFile(HERE/'joined-clustering-results.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for name in ('all-assignments.tsv','agreement.csv','directed-flow.csv','pbs5-by-context.csv','largest-between-groups.csv','source-verified-landmarks.csv','integrated.json','compare.py'):
            z.write(HERE/name,name)
    print(json.dumps({'cohorts':report['cohorts'],'flow':{s:{k:x[k] for k in ('pairs','within_fraction','occupied')} for s,x in report['flow'].items()},'size':(HERE/'joined-clustering-results.zip').stat().st_size}))


if __name__=='__main__':
    main()
