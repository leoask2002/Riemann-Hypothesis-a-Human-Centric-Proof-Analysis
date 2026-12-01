"""Generate reproducible shortest paths from chosen mathematical pillars to all five targets."""
import argparse
import csv
import json
import sqlite3
from pathlib import Path
import numpy as np
from score_graph import TARGETS


PILLARS = ("allChi","rhOfAll","critAll","Claim.strip","Formalism.VW.rh_of_every",
    "UpperTheory.FinalTheorems.everyCharacter","UpperTheory.FinalTheorems.everyCharacter_of_row",
    "UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter","UpperTheory.One.vwin_of_row",
    "UpperTheory.Lit.every_character_of_theta_integrals_local_matching","UpperTheory.Top.topDesWin",
    "UpperTheory.Comparison₂.core_gm","Deduction.zeroFree_of_rpow_window","Formalism.HC.level_of_tiedWin",
    "Formalism.BasicNotions.D7","Formalism.BasicNotions.Ranks","GlobalTheory.LocalData.isLocalField")


def main(path,out):
    out.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect((path/"rankings.sqlite").resolve().as_uri()+"?mode=ro",uri=True)
    db.row_factory=sqlite3.Row
    off=np.load(path/"offsets.npy"); dest=np.load(path/"dest.npy")
    kind=np.load(path/"edge_kind_mask.npy")
    n=len(off)-1
    reverse=np.repeat(np.arange(n,dtype=np.int32),np.diff(off))[np.argsort(dest,kind="stable")]
    roff=np.r_[0,np.cumsum(np.bincount(dest,minlength=n))]
    nodes={}; routes=[]; report=[]
    actual=json.loads((path/"summary.json").read_text())["target_closures"]
    for t in TARGETS:
        root=db.execute("select id from nodes where name=?",(t,)).fetchone()[0]
        distance=np.full(n,-1,dtype=np.int32); distance[root]=0
        frontier=np.array([root],dtype=np.int32)
        level=0
        while len(frontier):
            starts=roff[frontier]; widths=roff[frontier+1]-starts
            if not widths.sum(): break
            pos=np.arange(widths.sum())+np.repeat(starts-np.r_[0,np.cumsum(widths)[:-1]],widths)
            ids=np.unique(reverse[pos]); frontier=ids[distance[ids]<0]
            level+=1;distance[frontier]=level
        assert int(np.sum(distance>=0))==actual[t]["inclusive_nodes"]
        for p in PILLARS:
            found=list(db.execute("select * from ranked where name=?",(p,)))
            if len(found)!=1: raise ValueError((p,len(found)))
            row=found[0];s=row["id"];length=int(distance[s]);chain=[]
            if t==TARGETS[0]:
                report.append({k:row[k] for k in ("id","name","kind","file","line","direct","w2","w3","reach4","target_mask","target_distance","heat")})
            while distance[s]>0:
                begin,end=off[s],off[s+1]
                valid=np.flatnonzero(distance[dest[begin:end]]==distance[s]-1)
                if not len(valid): raise ValueError("missing shortest witness")
                e=begin+valid[0];v=int(dest[e])
                chain.append([int(s),v,int(kind[e])]);s=v
            routes.append({"pillar":p,"target":t,"distance":length,"edges":chain})
            for id_ in {row["id"],root,*[v for e in chain for v in e[:2]]}:
                if id_ not in nodes:
                    nodes[id_]=dict(db.execute("select id,name,file,line,kind from nodes where id=?",(id_,)).fetchone())
    (out/"witness_paths.json").write_text(json.dumps({"selection":"lowest next ID among shortest paths",
       "edge_format":["prerequisite","consumer","type1_body2_both3"],"nodes":nodes,"paths":routes},ensure_ascii=False),encoding="utf-8")
    with (out/"pillar_scores.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(report[0]));w.writeheader();w.writerows(report)
    print(json.dumps({"paths":len(routes),"reachable":sum(x["distance"]>=0 for x in routes),"named_pillars":len(PILLARS),"distinct_route_nodes":len(nodes)}))
    db.close()


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("results",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();main(a.results,a.out)
