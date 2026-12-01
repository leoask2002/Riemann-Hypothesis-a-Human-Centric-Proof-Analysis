"""Recompute downstream walk counts on Shore v0.2.1 with standalone auxiliary constants.

Keep the two projections distinct. Shore preserves private constant names and
some generated auxiliaries as graph vertices. Include every declaration in
decls.csv.gz, even if the whole-environment edge list never mentions it.
"""
import argparse
import csv
import gzip
import json
from array import array
from pathlib import Path

import numpy as np
from score_graph import scores


def main(src, out):
    out.mkdir(parents=True,exist_ok=True)
    declared, aux = {}, {}
    names, files, lines, kinds = [], [], [], []
    cone = array('B')
    with gzip.open(src/'decls.csv.gz','rt',encoding='utf-8',newline='') as f:
        for row in csv.DictReader(f):
            name=row['decl']
            if name in declared:
                raise ValueError(f"Duplicate inventory row for {name}")
            declared[name]=len(names)
            names.append(name); files.append(row['file']); lines.append(int(row['start_line']))
            kinds.append(row['command_kind'] or row['kind'])
            cone.append(int(row['in_cone']=='true'))
    def index(name,kind):
        if kind=='decl':
            return declared[name]
        if kind!='constant':
            raise ValueError(kind)
        i=aux.get(name)
        if i is None:
            i=aux[name]=len(names)
            names.append(name);files.append('');lines.append(0);kinds.append('auxiliary')
            cone.append(0)
        return i
    buf=array('Q')
    with gzip.open(src/'decl_edges.csv.gz','rt',encoding='utf-8',newline='') as f:
        r=csv.reader(f)
        assert next(r)==['src','src_kind','dst','dst_kind','via']
        for consumer,ck,prereq,pk,via in r:
            u,v=index(prereq,pk),index(consumer,ck)
            if u==v:
                raise ValueError("Unexpected self edge")
            flag={'type':1,'value':2}[via]
            buf.append((u<<32)|(v<<2)|flag)
    n=len(names)
    k=np.frombuffer(buf,dtype=np.uint64)
    k.sort()
    pairs=k>>2
    at=np.flatnonzero(np.r_[True,pairs[1:]!=pairs[:-1]])
    mask=np.bitwise_or.reduceat((k&3).astype(np.uint8),at)
    unique=pairs[at]
    degree=np.bincount((unique>>30).astype(np.int64),minlength=n)
    off=np.r_[0,np.cumsum(degree)]
    dest=(unique&((1<<30)-1)).astype(np.int32)
    typed=len(k)
    del k,pairs,unique,at,buf
    th=np.fromiter((k in {'theorem','lemma'} for k in kinds),dtype=np.uint8,count=n)
    result=scores(off,dest,mask,th)
    leaders=set()
    for col in ('direct','w2','w3','w4','heat_milli'):
        for allow in (np.ones(n,dtype=bool),th==1):
            pool=np.flatnonzero(allow)
            indices=np.argsort(-result[col][pool],kind='stable')[:80]
            leaders.update(pool[indices].tolist())
    keys=['direct','theorem_users','type_users','body_users','w2','w3','w4','mixed23','heat_milli']
    header=['name','vertex','kind','file','line','in_cone_declaration',*keys]
    with gzip.open(out/'all.tsv.gz','wt',encoding='utf-8',newline='') as full, (out/'leaders.csv').open('w',encoding='utf-8',newline='') as smaller:
        all_writer=csv.writer(full,delimiter='\t',lineterminator='\n'); leader_writer=csv.writer(smaller)
        all_writer.writerow(header);leader_writer.writerow(header)
        for i,name in enumerate(names):
            row=[name,'decl' if i<len(declared) else 'constant',kinds[i],files[i],lines[i],
                 cone[i] if i<len(declared) else '',*(int(result[key][i]) for key in keys)]
            all_writer.writerow(row)
            if i in leaders: leader_writer.writerow(row)
    summary={'declarations':len(declared),'separate_auxiliaries':len(aux),'vertices':n,
             'typed_rows':typed,'unique_links':len(dest),'type_only':int((mask==1).sum()),
             'value_only':int((mask==2).sum()),'both':int((mask==3).sum()),
             'reached_declarations_published':sum(cone),'max':{key:int(result[key].max()) for key in keys}}
    (out/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('inputs',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.inputs,a.output)
