"""Generate a standalone Notion reading tree for the first three levels of all three objectives."""
import argparse
import csv
import json
import sqlite3
from pathlib import Path

import numpy as np


def read(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))


def build(results,out):
    w=np.load(out/'witness_trees.npz');ids=w['id'];parents=w['parent'];kinds=w['edge_kind'];g={};nodes={}
    db=sqlite3.connect((results/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    def describe(id):
        if id not in nodes:nodes[id]=db.execute('select name,file,line from nodes where id=?',(int(id),)).fetchone()
    for row in read(out/'packages.csv')+read(out/'transitive_packages.csv'):
        if int(row['depth'])>3:continue
        method=row.get('method') or 'transitive'; label=row['package'];tar=int(label[0])-1;next_id=int(row['gateway_id']);ancestor=int(row['parent_gateway']);
        chain=[]
        while next_id!=ancestor:
            pos=int(np.searchsorted(ids,next_id));describe(next_id);chain.append((next_id,int(kinds[tar,pos])));next_id=int(parents[tar,pos]);assert next_id>=0
        describe(ancestor);chain.append((ancestor,0));rep=int(row.get('representative_id') or 0)
        if rep:describe(rep)
        g.setdefault(method,{})[label]=[int(row['members']),int(row['gateway_id']),rep,chain,int(row.get('distinct_premises') or row['direct_body_result_premises']),int(row.get('full_transitive_result_count') or 0)]
    for i,row in enumerate(read(out/'packages.csv')[:5]):
        label=str(i+1);g['transitive'][label]=g['overlap'][label].copy();g['transitive'][label][-1]=json.loads((out/'summary.json').read_text())['per_target'][i]
    assert all(len(t)==155 for t in g.values())
    html=(Path(__file__).with_name('explorer_template.html')).read_text(encoding='utf-8')
    (out/'package-explorer.html').write_text(html.replace('/*DATA*/null',json.dumps([nodes,g],ensure_ascii=False,separators=(',',':')).replace('</','<\\/')),encoding='utf-8')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--results',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();build(a.results,a.output)
