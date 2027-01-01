"""Expand the decisions in meet-nineteen.md, check the reviewed subset and export open tests."""
import csv
from collections import Counter
from itertools import product
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
BASE=ROOT/"receipts"


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def save(path,header,rows):
    with path.open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def decisions(out):
    data={}
    def record(c,flag,case,group,hits):
        for a,b in product(group,hits):
            k=(c,min(a,b),max(a,b))
            assert k not in data and a!=b
            data[k]=[flag,case]
    S=[240473,241970,242145,242200,242207,242208,242212,242276,242279]
    for first,last,case in [
            (S,242284,"two moduli"),(S+[242284],242298,"two projections"),
            (S,242301,"five coprimality checks"),
            (S+[242284,242286,242297,242298,242301,242319],242316,"counts and classification")]:
        record(242365,'M',case,first,[last])
    record(867985,'M','membership and bundle',[780438],[772777,781240])
    record(1133905,'D','Hilbert–Samuel rewrite',[1126337],[1132349])
    record(1133907,'M','two weights',[1126063],[1126217,1132282])
    for x,ys,t in [
        (1088934,[1088164,1088481,1112127,1123912,1125869,1126593],'existence'),
        (1088164,[1125869,1126593],'component'),
        (1088164,[1088481,1112127,1123912],'maps'),
        (1088164,[1088800],'slope and core'),
        (1088481,[1112127,1123912],'degree and maps'),
        (1112127,[1123912],'degree and maps')]:
        record(1138088,'M',t,[x],ys)
    N,X,F,C,L,P,O,V=1334169,1334678,1334900,1336863,1359615,1359669,1359890,1359893
    for g,h,t,z in [([N,C],[X],"membership","M"),([N,C,X],[F],"size and index","M"),
        ([N,C,X,F],[O],"closure","M"),([P],[F,V],"three cases","M"),
        ([N,F,C],[L],"prime reduction","D"),([X],[V],"case applications","D"),
        ([P],[O],"case applications","D")]:
        record(1359914,z,t,g,h)
    C,W,P,A,I,B,S,E,V=1361219,1361220,1361221,1361224,828458,355979,82373,1361227,1361228
    for g,h,t,z in [([C],[W],"number estimate","D"),([C,P,A],[I,B,S],"specialization","D"),
        ([C,P,A],[E,V],"local calls","D"),([I],[W,V],"target","D"),
        ([I],[B,S],"specialization and target","MD"),([W],[E],"target and singleton","MD"),
        ([B,S],[E],"target and singleton","M")]:
        record(1361234,z,t,g,h)
    record(1363699,"M","two rigidity arguments",[1361092],[1347135,1361170,1361171])
    selected={}
    for row in read(out/"reading-pairs.csv"):
        if row['mode_a']=='context':
            continue
        flag=('M' if 'multiple' in (row['mode_a'],row['mode_b']) else '')+('D' if row['span_b']=='disjoint' else '')
        if flag:
            key=tuple(int(row[k]) for k in ['c','left','right'])
            selected[key]=flag
    assert {k:r[0] for k,r in data.items()}==selected
    assert Counter(selected.values())=={'M':78,'D':24,'MD':3}
    save(out/"reading-decisions.csv","c left right flag discussion",[[*k,*data[k]] for k in sorted(data)])
    print(len(selected),"named pairs reviewed across",len({k[0] for k in selected}),"consumers")


def implicit(out):
    suppliers={(r["c"],r["p"]):r for r in read(BASE/"family-priority.csv")}
    rows=[]
    for r in read(out/"reading-inputs.csv"):
        if r["kind"]=="context":
            link=suppliers[r["c"],r["p"]]
            assert link["lo"]==link["hi"]==r["hop_min"]==r["hop_max"]
            rows.append([r["c"],r["p"],link["lo"],r["stages"],link["name"],link["file"],
                         link["start_line"],link["end_line"]])
    assert Counter(r[2] for r in rows)=={"1":11,"2":9}
    save(out/"reading-implicit.csv","c supplier hops context_stage name file start end",rows)
    print(len(rows),"implicit links from",len({r[1] for r in rows}),"distinct suppliers")


def status(out):
    rows=read(BASE/"argument-status.csv")
    assert len(rows)==297 and len({r['id'] for r in rows})==297
    assert [(r["assessment"],r["version"]) for r in read(ROOT/"strip-nineteen-uses.csv")
            if r["id"]=="A19"]==[("C","5a5ed25b38ee12605104604279a4858e69c002b2"),
                                ("W","4a0232f2f3ddc9a3393ccbbd0435734396d7b043")]
    cols=list(rows[0])+["if_reconstruction_accepted","missing_under_that_rule"]
    for r in rows:
        assert r["id"]!="A19" or (r["supplemental_or_provisional"],r["missing_two_whole"])==("C","1")
        r[cols[-2]]='W' if r['id']=='A19' else r["supplemental_or_provisional"]
        r[cols[-1]]='0' if r['id']=='A19' else r['missing_whole']
    ops=[r for r in rows if r['population']=='operation']
    assert Counter(r[cols[-2]] for r in ops)=={'W':35,'C':29,'T':1}
    assert sum(int(r["missing_two_whole"]) for r in ops)==54
    assert sum(int(r[cols[-1]]) for r in ops)==30
    save(out/"reading-status.csv"," ".join(cols),[[r[c] for c in cols] for r in rows])
    print("Review 18 gap 31, conditional gap 30, second whole gap 54")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    out=Path(sys.argv[1])
    decisions(out)
    implicit(out)
    status(out)
