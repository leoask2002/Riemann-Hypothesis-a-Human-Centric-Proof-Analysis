"""Check memberships against the frozen graph; evaluate partitions on a separate retained subset."""
import argparse
import csv
import io
import json
import sqlite3
import zipfile
from pathlib import Path
from cluster import BLOCK, SP, ari, assign, feature_blocks, load, np, sample_indices, silhouette, sqdist, ward, write_csv


def check(path, out):
    labels = np.array([0,0,1,1])
    assert ari(labels, 1-labels) == 1 and abs(ari(labels, np.array([0,1,0,1]))+.5)<1e-10
    toy = np.array([[0.,0.],[0.,1.],[9.,9.],[9.,10.]], dtype=np.float32)
    cut, merges = ward(toy, np.array([2,2,3,3]), 2)
    assert ari(cut,labels)==1 and len(merges)==3
    assert .90 < silhouette(np.sqrt(sqdist(toy,toy)),labels) < .95
    db = sqlite3.connect(path.resolve().as_uri()+"?mode=ro", uri=True)
    ids, section, importance, masks, pairs, all_sections = load(db)
    feats,incoming,outgoing,sec_names,anchors=feature_blocks(ids,section,importance,pairs,all_sections)
    with zipfile.ZipFile(out/"statistical-memberships.zip") as z:
        assert z.testzip() is None
        with z.open("memberships.tsv") as f:
            data=np.loadtxt(f, dtype=np.int32, delimiter="\t",skiprows=1)
    assert len(ids)==len(data)==818755
    for left,right in zip((ids,masks,incoming,outgoing),data[:,:4].T):
        assert np.array_equal(left,right)
    active=(incoming+outgoing)>0
    for col in (4,5,6,8,9):
        assert np.array_equal(data[:,col]>0,active)
    assert np.array_equal(data[:,7]>0,incoming>0)
    assert np.all(data[active,4]!=data[active,9])
    assert np.all((data[:,-1]>=0)&(data[:,-1]<=10000))
    rows=[]
    models = {"context": (4,active,slice(0,2*BLOCK)), "ward":(5,active,slice(0,2*BLOCK)),
              "premises":(7,incoming>0,slice(0,BLOCK)), "heat":(8,active,slice(None))}
    validation=[]
    for name,(col,eligible,feature_cols) in models.items():
        ix=np.flatnonzero(eligible)
        tuning=sample_indices(len(ix),1536,50017)
        pool=np.setdiff1d(np.arange(len(ix)),tuning,assume_unique=True)
        train=pool[sample_indices(len(pool),18000,28123)]
        pool=np.setdiff1d(pool,train,assume_unique=True)
        sample=ix[pool[sample_indices(len(pool),2048,961387)]]
        assert not np.intersect1d(ix[np.r_[train,tuning]],sample).size
        sx=np.ascontiguousarray(feats[sample,feature_cols])
        d = np.sqrt(sqdist(sx,sx)); np.fill_diagonal(d,0)
        validation.append({"method":name,"sample":len(sample),"silhouette":silhouette(d,data[sample,col])})
        if name!="ward":
            continue
        for cluster in sorted(set(data[ix,col])):
            matched=np.flatnonzero(data[:,col]==cluster)
            x=feats[matched,feature_cols]
            center=x.mean(axis=0,dtype=np.float64).astype(np.float32)
            dist=sqdist(x,center[None,:])[:,0]
            representative=int(ids[matched[dist.argmin()]])
            rep=db.execute("select name,file,line from nodes where id=?",(representative,)).fetchone()
            top_sec=np.bincount(section[matched],minlength=len(all_sections)).argmax()
            rows.append({"ward_cluster":int(cluster),"size":len(matched),"in_cone":int((masks[matched]>0).sum()),
                "main_source":all_sections[top_sec],"main_prerequisite":sec_names[int(center[:SP].argmax())],
                "main_consumer":sec_names[int(center[BLOCK:BLOCK+SP].argmax())],
                "representative_id":representative,"representative_name":rep[0],"file":rep[1],"line":rep[2]})
    write_csv(out/"ward-profiles.csv",rows)
    write_csv(out/"independent-silhouette.csv",validation)
    # Public counts from an independent relational query.
    sql_count=db.execute("select count(*) from edges e join nodes p on p.id=e.prerequisite join nodes c on c.id=e.consumer where p.is_theorem and c.is_theorem and (e.kind_mask & 2)!=0").fetchone()[0]
    assert int(incoming.sum())==sql_count==int(outgoing.sum())
    print(json.dumps({"membership_rows":len(ids),"checked_graph_pairs":sql_count,"active":int(active.sum()),"validation":validation}))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("database",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args();check(a.database,a.output)
