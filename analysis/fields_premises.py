"""Per-declaration field profiles from distinct direct prerequisites in a compiled proof graph."""

import argparse
import csv
from fractions import Fraction
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import zipfile

import numpy as np

from fields_flow import read_labels


def accumulate(offsets, destinations, cats, k):
    """Each premise contributes two half units to its consumer's vector."""
    n = len(cats)
    if offsets[0] != 0 or offsets[-1] != len(destinations) or len(offsets) != n+1:
        raise ValueError("Adjacency and node IDs disagree")
    if len(cats)*2 >= 2**32:
        raise OverflowError("Use a wider accumulator for this corpus")
    half = np.zeros((n,k),dtype=np.uint32)
    for start in range(0,n,12000):
        stop = min(n,start+12000)
        src = np.repeat(np.arange(start,stop,dtype=np.int32),np.diff(offsets[start:stop+1]))
        dst = destinations[offsets[start]:offsets[stop]]
        if np.any(src==dst) or np.any((src[1:]==src[:-1]) & (dst[1:]<=dst[:-1])):
            raise ValueError("CSR contains self-links, duplicate pairs or unsorted destinations")
        for column in (0,1):
            np.add.at(half,(dst,cats[src,column]),1)
    incoming = np.bincount(destinations,minlength=n)
    if not np.array_equal(half.sum(axis=1),incoming*2):
        raise ValueError("A declaration's half-unit total differs from double its distinct premise count")
    return half, incoming


def describe(half, incoming, labels, own, theorem, target):
    populations = {"all":np.ones(len(own),dtype=bool),"theorems":theorem,
                   "ordinary_rh_cone":(target & 1)!=0, "five_target_union":target!=0}
    info={}
    for scope,selected in populations.items():
        has=selected & (incoming>0)
        ids=np.flatnonzero(has)
        rows=half[ids]
        norm=2*incoming[ids].astype(float)
        mean=np.array([(rows[:,i]/norm).sum()/len(ids) for i in range(len(labels))])
        if not np.isclose(mean.sum(),1):
            raise ValueError("Mean profile does not sum to one")
        covered=(rows!=0).sum(axis=1)
        scope_total=int(selected.sum())
        info[scope]={"declarations":scope_total,"with_direct_evidence":len(ids),
                     "no_direct_evidence":scope_total-len(ids),
                     "multiple_prerequisite_labels":int((covered>1).sum()),
                     "single_prerequisite_label":int((covered==1).sum()),
                     "distinct_prerequisite_pairs_for_these_consumers":int(incoming[ids].sum()),
                     "mean_profile_over_nonempty":{label:float(v) for label,v in zip(labels,mean)}}
    return info


def examples(db, half,incoming,labels):
    query="SELECT id,name,file,line,fields,direct,kind FROM ranked "
    headline=("riemannHypothesis","riemannZeta_eq_zero_re","LFunction_ne_zero_of_half_lt_re",
              "LFunction_eq_zero_re","LFunction_eq_zero_re_of_isPrimitive")
    rows=[]
    for name in headline:
        result=list(db.execute(query+"WHERE name=?",(name,)))
        if len(result)!=1:
            raise ValueError(f"Expected a distinct headline target {name}")
        rows.append(("public theorem",result[0]))
    max_direct=db.execute("SELECT max(direct) FROM ranked WHERE is_theorem=1").fetchone()[0]
    for row in db.execute(query+"WHERE is_theorem=1 AND direct=? ORDER BY id",(max_direct,)):
        rows.append(("theorem with most distinct direct users",row))
    # A highly used declaration can itself be a leaf, so also log the first
    # three highest-use theorems with at least one prerequisite as examples.
    seen={row[1][0] for row in rows}
    extra=0
    for row in db.execute(query+"WHERE is_theorem=1 ORDER BY direct DESC,id"):
        if row[0] in seen or not incoming[row[0]]:
            continue
        rows.append(("high-use theorem with direct evidence",row))
        extra+=1
        if extra==3:
            break
    findings=[]
    for role,(idx,name,file,line,fields,direct,kind) in rows:
        vec={label:int(count) for label,count in zip(labels,half[idx]) if count}
        count=int(incoming[idx])
        fractions={k:str(Fraction(v,2*count)) for k,v in vec.items()} if count else {}
        findings.append({"role":role,"id":idx,"name":name,"file":file,"line":line,"kind":kind,
                         "direct_users":direct,"own_fields":json.loads(fields),"unique_premises":count,
                         "evidence":"present" if count else "no recorded direct project prerequisite",
                         "profile_half_units":vec,"normalized_profile":fractions})
    return findings


def write_archive(path, half,incoming,cats,labels,report):
    desc="""Direct-prerequisite field profiles for the compiled declaration graph

Join declaration_id to id in the frozen rankings table. The file has one row
per declaration, in ID order, including zero-premise rows. Field codes in
field-keys.tsv are specific to this export. own_fields contains one or two
field codes, equally weighted. direct_prerequisite_half_units is a sparse
list of fieldCode:integer pairs. For a row with m unique direct prerequisites,
divide each integer by 2*m to obtain the exact field proportion. A single-
field premise contributes 2, and a two-field premise contributes 1 to each
field. Unknown and engineering weights are retained if present. A dash with
zero distinct prerequisites means no recorded evidence; a percentage for that
row is undefined. Core Lean and Mathlib were outside the published graph.
Type/body mentions of the same declaration pair count once. Incoming profiles
do not use transitive dependencies and do not claim semantic expert assignment.
Consumer-weighted means use one unit per nonempty declaration; their denominator
differs from an edge-flow matrix. The summary gives empty and nonempty counts.
"""
    with zipfile.ZipFile(path,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
        archive.writestr("README.txt",desc)
        archive.writestr("field-keys.tsv","code\tfield\n"+"".join(f"{i}\t{label}\n" for i,label in enumerate(labels)))
        archive.writestr("summary-and-examples.json",json.dumps(report,indent=2,ensure_ascii=False))
        with archive.open("declaration-profiles.tsv","w") as binary:
            txt=io.TextIOWrapper(binary,encoding="utf-8",newline="",write_through=False)
            writer=csv.writer(txt,delimiter="\t",lineterminator="\n")
            writer.writerow(("declaration_id","distinct_prerequisites","own_fields","direct_prerequisite_half_units"))
            for idx,row in enumerate(half):
                a,b=map(int,cats[idx])
                codes=str(a) if a==b else f"{a},{b}"
                evidence=",".join(f"{f}:{row[f]}" for f in row.nonzero()[0]) or "-"
                writer.writerow((idx,int(incoming[idx]),codes,evidence))
            txt.flush()
            txt.detach()
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise IOError("Profile archive failed CRC validation")


def run(results,out):
    db=sqlite3.connect((results/"rankings.sqlite").resolve().as_uri()+"?mode=ro",uri=True)
    try:
        off=np.load(results/"offsets.npy",mmap_mode="r")
        dest=np.load(results/"dest.npy",mmap_mode="r")
        labels,cats,theorem,target=read_labels(db,len(off)-1)
        half,degree=accumulate(off,dest,cats,len(labels))
        report={"graph_nodes":len(cats),"unique_pairs":len(dest),"field_labels":labels,
                "scopes":describe(half,degree,labels,cats,theorem,target),
                "examples":examples(db,half,degree,labels)}
    finally:
        db.close()
    out.mkdir(parents=True,exist_ok=True)
    archive=out/"all-declaration-premise-field-profiles.zip"
    write_archive(archive,half,degree,cats,labels,report)
    with archive.open("rb") as stream:
        report["archive"]={"filename":archive.name,"bytes":archive.stat().st_size,
                           "sha256":hashlib.file_digest(stream,"sha256").hexdigest()}
    (out/"premise-profile-summary.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    return report


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results",type=Path,default=Path(__file__).parent/"results")
    parser.add_argument("--out",type=Path,default=Path(__file__).parent/"fields_output")
    args=parser.parse_args()
    result=run(args.results,args.out)
    print(json.dumps({"archive":result["archive"],"example_count":len(result["examples"])}))
