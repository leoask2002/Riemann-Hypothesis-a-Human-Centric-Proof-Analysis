"""Replay Main's project import order using only pinned source text."""
import csv,hashlib,re,sys,subprocess
from pathlib import Path
from collections import Counter
import pandas as pd
HERE=Path(__file__).resolve().parent
PIN='40e56bab026552e089d7afcfeff08d2defb9c005'
TREE='b41b516b1f7baee4d83ced235ecc71fd43c97695'

def module(f):
    assert f.endswith('.lean')
    return f[:-5].replace('/','.')

def read(lean):
    git=['git','-C',str(lean)]
    assert subprocess.check_output(git+['rev-parse',PIN+':src'],text=True).strip()==TREE
    files={}
    for rec in subprocess.check_output(git+['ls-tree','-r','-z',TREE]).split(b'\0'):
        if rec.endswith(b'.lean'):
            meta,name=rec.split(b'\t',1)
            f=name.decode()
            files[f]=meta.split()[-1].decode()
    assert len(files)==len(set(map(module,files)))==175187
    return files

def scan(lean,files):
    edges={}
    external=Counter()
    mods=set(map(module,files))
    pattern=re.compile(rb'(?m)^import (.*)$')
    for f,oid in files.items():
        data=(lean/'src'/f).read_bytes()
        # Compare unmodified bytes to the git blob in the pinned tree.
        assert hashlib.sha1(b'blob %d\0'%len(data)+data).hexdigest()==oid,f
        e=[]
        for row in pattern.findall(data):
            name=row.decode().split('--')[0].strip().replace('«','').replace('»','')
            if name in mods:
                e.append(name)
            else:
                assert name.split('.')[0] in ('Lean','Mathlib','Batteries'),name
                external[name]+=1
        assert data.count(b'import ')==len(pattern.findall(data)),f
        edges[module(f)]=e
    assert sum(map(len,edges.values()))==753569 and len(external)==348
    return edges

def dfs(edges,root,reverse=False):
    # Push a close marker, then the as yet unseen children in reverse stack order.
    order={}
    stack=[(root,False)]
    live=set()
    while stack:
        i,close=stack.pop()
        if close:
            live.remove(i)
            order[i]=len(order)
        elif i not in order:
            assert i not in live
            live.add(i)
            stack.append((i,True))
            stack.extend((x,False) for x in (edges[i] if reverse else reversed(edges[i])))
    return order

def run(lean,out):
    if not __debug__: raise ValueError("Enable assertions")
    out.mkdir(exist_ok=True,parents=True)
    edges=scan(lean,read(lean))
    d=dfs(edges,'Main')
    r=dfs(edges,'Main',True)
    assert len(d)==len(r)==len(edges)
    assert all(d[v]<d[k] and r[v]<r[k] for k in edges for v in edges[k])
    import duckdb
    frame=pd.DataFrame([(i,k,r[k],len(edges[k])) for k,i in d.items()],
         columns=['position','module','reverse_position','imports'])
    duckdb.from_df(frame).write_parquet(str(out/'order.parquet'),compression='zstd')
    with (HERE/'receipts/environment-locations.csv').open() as f:
        loc=list(csv.DictReader(f))
    duplicate=[]
    for row in loc:
        if not row['env_file'] or row['file']==row['env_file']:continue
        a,b=module(row['file']),module(row['env_file'])
        assert d[a]<d[b]
        for file,line in [('file','line'),('env_file','start_line')]:
            lines=(lean/'src'/row[file]).read_text().splitlines()
            i=int(row[line])-1
            leaf=row['name'].split('.')[-1]
            if row['old_id']=='489932' and file=='env_file':
                assert lines[i].startswith('omit ') and lines[i+1]==''
                i+=2
            assert leaf in lines[i]
        duplicate.append([row['old_id'],row['name'],row['file'],row['line'],d[a],
                   row['env_file'],row['start_line'],row['end_line'],d[b],r[a],r[b],r[b]<r[a]])
    assert len(duplicate)==63 and sum(t[-1] for t in duplicate)==23
    with (out/'order-copies.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('old_id name archive_file line position retained_file start end retained_position reversed_first reversed_second flipped'.split())
        w.writerows(duplicate)
    print(len(d),sum(map(len,edges.values())),len(duplicate),'copies')

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
