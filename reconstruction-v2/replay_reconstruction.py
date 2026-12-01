"""Rebuild the version-two evidence packets from frozen, read-only inputs."""
import csv
import hashlib
import json
import lzma
import sqlite3
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROJECT = ROOT / 'proof-comprehension-v5/.build/formal/project'
PIN = '40e56bab026552e089d7afcfeff08d2defb9c005'

def rows(path, delimiter=','):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter))

def write(name, data):
    (HERE / name).write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')

assert json.loads((PROJECT / 'receipt.json').read_text())['project'] == PIN
index = {r['path']: r for r in rows(PROJECT / 'files.tsv', '\t')}

@lru_cache(8)
def block(i):
    return lzma.decompress((PROJECT / 'blocks' / f'{i:03}.xz').read_bytes())

def lines(file):
    entry = index['lean/src/' + file]
    start = int(entry['offset'])
    data = block(int(entry['block']))[start:start + int(entry['bytes'])]
    assert hashlib.sha256(data).hexdigest() == entry['sha256']
    return data.decode().splitlines()

def segment(file, start, limit):
    content = lines(file)
    return '\n'.join(f'{i+1} {content[i]}' for i in range(start-1, min(len(content), start-1+limit)))

def main():
    db = sqlite3.connect((ROOT/'analysis/results/rankings.sqlite').resolve().as_uri()+'?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    db.execute('pragma query_only=on')
    def node(i):
        return dict(db.execute('select n.id,n.name,n.file,n.line,s.target_mask,s.target_distance from nodes n join scores s using(id) where id=?',(i,)).fetchone())
    def atm(ref):
        path, n = ref.rsplit('#L',1)
        path = path.split('/src/')[-1]
        return {'file':path,'line':int(n),'reading':segment(path,int(n),45)}
    methods = rows(HERE/'rh-methods.csv')
    historical = rows(ROOT/'cross-study-audit/update/historical-use-and-attribution.csv')
    output=[]
    for row in methods:
        key=row['method_id']
        p,c = (node(int(row[n])) for n in ('prerequisite_id','consumer_id'))
        record=next((r for r in historical if r['id']==key and r['inventory'].startswith('RH') and r['idea']==row['operation']),None)
        if record is None:
            record=next(r for r in historical if r['id']==key and r['inventory'].startswith('RH'))
        for n in (p,c):
            n['reading']=segment(n['file'],n['line'],24)
        output.append({'id':key,'operation':row['operation'],'frozen':row['qualifying_uses_bin'],'producer':p,'consumer':c,'anchors':[atm(ref) for ref in json.loads(row['source_lines_json'])],'register':record,'witnesses':json.loads(row['witnesses_json']),'card':row['card_url']})
    write('operation-evidence.json',output)
    write('junction-evidence.json',[{**r,'anchors':[atm(r[k]) for k in ('source','consumer_or_second_source')]} for r in rows(HERE/'rh-junctions.csv')])
    # Follow a strictly decreasing distance path. Every chosen edge is an actual
    # formal reference. We prefer a body occurrence before sorting tied IDs.
    traces={}
    for i in (773447,556496,502037,877937,155069,887194):
        path=[node(i)]
        while path[-1]['target_distance']:
            q=path[-1]
            edge=db.execute('select e.consumer,e.kind_mask from edges e join scores s on s.id=e.consumer where e.prerequisite=? and s.target_distance=? and s.target_mask>0 order by (e.kind_mask & 2) desc,e.consumer limit 1',(q['id'],q['target_distance']-1)).fetchone()
            assert edge
            path.append({**node(edge['consumer']),'incoming_edge_mask':edge['kind_mask']})
        traces[str(i)]=path
    write('omission-routes.json',traces)
    for i in [773447,556496,*range(1022210,1022215)]:
        n=node(i)
        (HERE/f"declaration-{i}.txt").write_text(segment(n['file'],max(1,n['line']-4),100),encoding='utf-8')

if __name__=='__main__':
    main()
