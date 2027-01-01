"""Replay the 21 corrected range links from each export, with and without type/block steps."""
from pathlib import Path
from scipy.sparse.csgraph import breadth_first_order
from paths import connection,load_graph,ROOTS
from single32 import read,save
import sys


def run(work,out):
    out.mkdir(exist_ok=True,parents=True)
    db=connection(work)
    [(n,)]=db.execute("select count(*) from k").fetchall()
    G,_,_=load_graph(db,n)
    value=G.copy()
    value.data &= 2
    value.eliminate_zeros()
    selected={x['id'] for x in read('pilot44')}
    links=[]
    for r in read('blind-paths44'):
        code=r['id']
        if code not in selected:
            continue
        refs=r['candidates'].split()
        if code=='B44-085':
            assert not refs and not G[237846,145416]
            refs=['145496/145416/2']
        for ref in refs:
            c,t,bits=map(int,ref.split('/'))
            assert int(G[c,t])==bits and bits&2
            links.append((code,c,t))
    assert len(links)==26 and len({x[0] for x in links})==21
    names=dict(db.execute("select id,name from k where id in ("+
               ','.join(str(i) for x in links for i in x[1:])+")").fetchall())
    # A path ending at any of the 24 final links lies entirely in this ancestor set.
    # Restrict before testing cuts. No depth bound and no use of type edges.
    from collections import deque
    backward=value.transpose().tocsr()
    active={t for code,c,t in links}
    todo=list(active)
    while todo:
        u=todo.pop()
        for v in backward.indices[backward.indptr[u]:backward.indptr[u+1]]:
            if v not in active:
                active.add(int(v))
                todo.append(int(v))
    del backward
    forward={u:[int(v) for v in value.indices[value.indptr[u]:value.indptr[u+1]] if v in active] for u in active}
    print(len(active),'ancestors',sum(map(len,forward.values())),'value edges')
    def avoiding(source,target,edge=None,vertex=None):
        prev={source:None}
        queue=deque([source])
        while queue:
            u=queue.popleft()
            if u==target:
                path=[]
                while u is not None:
                    path.append(u)
                    u=prev[u]
                return path[::-1]
            for v in forward[u]:
                if v!=vertex and (u,v)!=edge and v not in prev:
                    prev[v]=u
                    queue.append(v)
        return []
    rows=[]
    cuts=[]
    for name in ROOTS:
        [(root,)]=db.execute('select id from k where name=?',[name]).fetchall()
        p=breadth_first_order(G,root,directed=True)[1]
        v=breadth_first_order(value,root,directed=True)[1]
        def trace(parent,c,t):
            seq=[t,c]
            while seq[-1]!=root:
                if parent[seq[-1]]<0:
                    return [],[]
                seq.append(int(parent[seq[-1]]))
            seq.reverse()
            flags=[int(G[a,b]) for a,b in zip(seq,seq[1:])]
            assert all(flags) and len(set(seq))==len(seq)
            return seq,flags
        for key,c,t in links:
            seq,flags=trace(p,c,t)
            vs,fb=trace(v,c,t)
            assert seq and all(b&2 for b in fb)
            fmt=lambda z:' '.join(map(str,z))
            assert seq==vs and flags==fb
            alt=avoiding(root,t,edge=(c,t))
            bypass=avoiding(root,t,vertex=c)
            assert not bypass or alt
            if bypass:
                assert c not in bypass
            for route in (alt,bypass):
                if route:
                    assert route[0]==root and route[-1]==t
                    assert all((x,y)!=(c,t) and G[x,y]&2 for x,y in zip(route,route[1:]))
            cuts.append([name,key,c,t,int(not alt),int(not bypass),fmt(alt),fmt(bypass)])
            rows.append([name,key,c,names[c],t,names[t],len(flags),fmt(seq),fmt(flags),
                         len(fb) if fb else '',fmt(vs),fmt(fb)])
    save(out,'cuts45','root id caller target edge_required caller_required avoid_link avoid_caller',cuts)
    print('Without edge',sum(1-r[4] for r in cuts),'without caller',sum(1-r[5] for r in cuts))
    save(out,'routes45','root id caller name target target_name steps route flags value_steps value_route value_flags',rows)
    print(len(rows),'routes via pinned callers,',sum(bool(r[9]) for r in rows),'with a value-only route')
    print('Distinct edges',len({(a,b) for _,a,b in links}),'types',sum('1' in r[8].split() for r in rows),
          'blocks',sum(any(int(x)&16 for x in r[8].split()) for r in rows))


if __name__=='__main__':
    run(*map(Path,sys.argv[1:3]))
