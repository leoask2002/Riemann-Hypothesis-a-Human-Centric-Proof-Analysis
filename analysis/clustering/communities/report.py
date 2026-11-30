"""Independently check topology and modularity, compare partitions, and write all memberships and flows."""
import argparse
import csv
import io
import json
import sqlite3
import zipfile
from pathlib import Path
import numpy as np


def sparse_ari(x,y):
    _,a=np.unique(x,return_inverse=True);_,b=np.unique(y,return_inverse=True)
    joint=np.unique(a.astype(np.int64)*(int(b.max())+1)+b,return_counts=True)[1]
    pairs=lambda v:float(np.sum(v.astype(float)*(v-1)/2))
    aa=pairs(np.bincount(a));bb=pairs(np.bincount(b));expected=aa*bb/(len(x)*(len(x)-1)/2)
    return (pairs(joint)-expected)/((aa+bb)/2-expected)


def components(n,u,v):
    # Parallel minimum-root hooking followed by complete path compression.
    root=np.arange(n,dtype=np.int32)
    while True:
        a=root[u];b=root[v];diff=a!=b
        if not np.any(diff):break
        a,b=a[diff],b[diff];np.minimum.at(root,np.maximum(a,b),np.minimum(a,b))
        while not np.array_equal(root,root[root]):root=root[root]
    return root


def modularity(groups,degree,u,v,gamma):
    mass=np.bincount(groups,weights=degree)
    return float(np.mean(groups[u]==groups[v])-gamma*np.sum(np.square(mass/degree.sum())))


def write_rows(path,rows,fields=None):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)


def dominant(cat,g,choices):
    nr=len(choices);c=np.bincount(g.astype(np.int64)*nr+cat,minlength=(int(g.max())+1)*nr).reshape(-1,nr)
    lab=c.argmax(axis=1)
    return np.asarray(choices)[lab],c[np.arange(len(lab)),lab]


def analyze(database,stats,out):
    ids=np.fromfile(out/"active_ids.i32",dtype="<i4");allids=np.fromfile(out/"theorem_ids.i32",dtype="<i4")
    pairs=np.fromfile(out/"directed_pairs.i32",dtype="<i4").reshape(-1,2);u,v=pairs.T
    n=len(ids);m=len(u);degree=np.bincount(pairs.ravel(),minlength=n)
    with zipfile.ZipFile(stats) as z:
        with z.open("memberships.tsv") as f:
            s=np.loadtxt(f,dtype=np.int32,delimiter="\t",skiprows=1,usecols=(0,1,4,5))
    assert np.array_equal(s[:,0],allids) and np.array_equal(s[s[:,2]>0,0],ids)
    ix=np.searchsorted(allids,ids);mask=s[ix,1];kmeans=s[ix,2];ward=s[ix,3]
    db=sqlite3.connect(database.resolve().as_uri()+"?mode=ro",uri=True)
    field_names={};section_names={};section=[];field=[]
    for _,f,t in db.execute("select id,fields,section from nodes where is_theorem=1 order by id"):
        fr=field_names.setdefault(f,len(field_names));se=section_names.setdefault(t,len(section_names))
        field.append(fr);section.append(se)
    field=np.asarray(field)[ix];section=np.asarray(section)[ix]
    f_names=[" + ".join(sorted(json.loads(f))) for f in field_names]
    sec_names=list(section_names)
    base_root=components(n,u,v);components_size=np.unique(base_root,return_counts=True)[1]
    reciprocal=int(m-len(np.unique(np.minimum(u,v).astype(np.int64)*n+np.maximum(u,v))))
    output={"active":n,"all_theorems":len(allids),"direct_rows":m,"reciprocally_linked_pairs":reciprocal,
        "unassigned":len(allids)-n,"input_components":len(components_size),"largest_input_component":int(components_size.max()),
        "input_components_size_2_or_3":int((components_size<=3).sum()),
        "input_component_distribution":{"median":float(np.median(components_size)),"p90":float(np.quantile(components_size,.9))},
        "models":{}}
    all_clusters={}
    def node(i):
        nm,file,line=db.execute("select name,file,line from nodes where id=?",(int(ids[i]),)).fetchone()
        return {"id":int(ids[i]),"name":nm,"file":file,"line":line}
    for tag,gamma in (("g1",1.),("g2",2.)):
        g=np.fromfile(out/("connected-"+tag+".i32"),dtype="<i4");raw=np.fromfile(out/("raw-"+tag+".i32"),dtype="<i4")
        assert len(g)==n and g.min()==1
        all_clusters[tag]=g
        sizes=np.bincount(g);K=int(g.max());same=g[u]==g[v]
        component_ids=components(n,u[same],v[same])
        assert len(np.unique(component_ids))==K
        # Each connected component belongs to exactly one community.
        assert np.array_equal(g[component_ids],g)
        nraw, counts=np.unique(raw,return_counts=True)
        joined=np.unique(raw.astype(np.int64)*(K+1)+g)
        perraw=np.bincount((joined//(K+1)).astype(np.int32))
        degwin=np.bincount(np.r_[u[same],v[same]],minlength=n)
        degout=degree-degwin
        internal=np.bincount(g[u[same]],minlength=K+1)
        incoming=np.bincount(g[v[~same]],minlength=K+1)
        outgoing=np.bincount(g[u[~same]],minlength=K+1)
        totals=2*internal+incoming+outgoing
        assert int(internal.sum()+outgoing.sum())==m and np.array_equal(totals,np.bincount(g,weights=degree))
        inside_cone=np.bincount(g,weights=mask>0,minlength=K+1)
        largest_sections,sec_counts=dominant(section,g,sec_names)
        largest_fields,field_counts=dominant(field,g,f_names)
        index_internal=np.lexsort((ids,-degwin,g));index_boundary=np.lexsort((ids,-degout,g))
        ptr=np.r_[0,np.cumsum(sizes[1:])[:-1]]
        internal_examples=index_internal[ptr];boundary_examples=index_boundary[ptr]
        communities=[]
        for j in range(1,K+1):
            hub=node(internal_examples[j-1]);bridge=node(boundary_examples[j-1]);
            communities.append({"community":j,"members":int(sizes[j]),"in_five_target_cone":int(inside_cone[j]),
                "within_direct_pairs":int(internal[j]),"cross_in":int(incoming[j]),"cross_out":int(outgoing[j]),
                "incident_strength_retained":2*internal[j]/totals[j],
                "plurality_section":largest_sections[j],"plurality_section_share":sec_counts[j]/sizes[j],
                "plurality_field_profile":largest_fields[j],"plurality_field_share":field_counts[j]/sizes[j],
                "internal_hub_degree":int(degwin[internal_examples[j-1]]),
                **{"hub_"+k:w for k,w in hub.items()},
                "external_hub_degree":int(degout[boundary_examples[j-1]]),
                **{"boundary_"+k:w for k,w in bridge.items()}})
        write_rows(out/("profiles-"+tag+".csv"),communities)
        flows,num=np.unique(g[u].astype(np.int64)*(K+1)+g[v],return_counts=True)
        ranked=np.lexsort((flows,-num))
        rows=[{"prerequisite_community":int(flows[i]//(K+1)), "consumer_community":int(flows[i]%(K+1)), "direct_pairs":int(num[i])} for i in ranked]
        write_rows(out/("flows-"+tag+".csv"),rows)
        assert sum(a["direct_pairs"] for a in rows)==m
        weak_total=len(components_size);weak_labels=base_root
        weak_cross=np.unique(weak_labels.astype(np.int64)*(K+1)+g)//(K+1)
        _, splitcounts=np.unique(weak_cross,return_counts=True)
        output["models"][tag]={"gamma":gamma,"communities":K,"raw_groups":len(nraw),"raw_disconnected":int((perraw>1).sum()),
            "modularity":modularity(g,degree,u,v,gamma),"raw_modularity":modularity(raw,degree,u,v,gamma),
            "kmeans_modularity_at_same_gamma":modularity(kmeans,degree,u,v,gamma),
            "section_modularity_at_same_gamma":modularity(section,degree,u,v,gamma),
            "retained_pairs":int(same.sum()),"cross_pairs":int((~same).sum()),"retained_fraction":float(same.mean()),
            "weak_components_split":int((splitcounts>1).sum()),"unchanged_whole_weak_components":int((splitcounts==1).sum()),
            "largest":int(sizes.max()),"size_median":float(np.median(sizes[1:])),"size_p90":float(np.quantile(sizes[1:],.9)),
            "size_2_to_10":int(((sizes[1:]>=2)&(sizes[1:]<=10)).sum()),
            "size_1":int((sizes[1:]==1).sum()),"size_100_or_more":int((sizes[1:]>=100).sum()),
            "ari_kmeans":sparse_ari(g,kmeans),"ari_ward":sparse_ari(g,ward),"ari_source_sections":sparse_ari(g,section),
            "ari_exact_field_profile":sparse_ari(g,field),"top_cross": [r for r in rows if r["prerequisite_community"]!=r["consumer_community"]][:6]}
    output["ari_gamma1_vs_2"]=sparse_ari(all_clusters["g1"],all_clusters["g2"])
    example_names=("allChi","rhOfAll","UpperTheory.FinalTheorems.everyCharacter","UpperTheory.FinalTheorems.everyCharacter_of_row",
        "Deduction.zeroFree_of_rpow_window","UpperTheory.Lit.every_character_of_theta_integrals_local_matching","GlobalTheory.LocalData.isLocalField")
    examples=[]
    for id_,nm,file,line in db.execute("select id,name,file,line from nodes where is_theorem and (file='Main.lean' or name in ("+",".join("?"*len(example_names))+"))",example_names):
        i=int(np.searchsorted(ids,id_));assert ids[i]==id_
        examples.append({"id":id_,"name":nm,"file":file,"line":line,"context_cluster":int(kmeans[i]),"ward_cluster":int(ward[i]),
            "community_gamma1":int(all_clusters["g1"][i]),"community_gamma2":int(all_clusters["g2"][i]),
            "body_degree":int(degree[i])})
    write_rows(out/"selected-statements.csv",examples)
    labels1=np.zeros(len(allids),dtype=np.int32);labels2=np.zeros_like(labels1)
    labels1[ix]=all_clusters["g1"];labels2[ix]=all_clusters["g2"];assert np.sum(labels1>0)==n
    with zipfile.ZipFile(out/"community-memberships.zip","w",zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        with z.open("memberships.tsv","w") as f,io.TextIOWrapper(f,encoding="utf-8",newline="") as t:
            w=csv.writer(t,delimiter="\t",lineterminator="\n");w.writerow(["node_id","community_gamma1","community_gamma2"])
            w.writerows(zip(allids,labels1,labels2))
    with zipfile.ZipFile(out/"community-memberships.zip") as z:
        assert not z.testzip()
        with z.open("memberships.tsv") as f:saved=np.loadtxt(f,delimiter="\t",skiprows=1,dtype=np.int32)
    assert np.array_equal(saved,np.column_stack((allids,labels1,labels2)))
    (out/"summary.json").write_text(json.dumps(output,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps(output,ensure_ascii=True))


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("database",type=Path);p.add_argument("statistical_memberships",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();analyze(a.database,a.statistical_memberships,a.out)
