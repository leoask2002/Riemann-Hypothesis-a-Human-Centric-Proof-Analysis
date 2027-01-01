"""Reconcile further proof inputs and decode the full PB.Inputs conjunction."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import re, sys
from urllib.parse import unquote
from paths import connection
from roles41 import HERE, RECEIPTS, read, load_graph, graph_path, LINK
from single32 import save

PB='1143697'
GROUPS=(6,3,2,3,3)
BLOCK={'ArithmeticIntersectionNonneg','RatRStatement','MetricLocalStatement','PFStatement'}


def branch(i,n):
    return '.2'*i+('.1' if i+1<n else '')


def run(out,graph,work,lean):
    out.mkdir(exist_ok=True,parents=True)
    nodes=load_graph(graph_path(out,graph))
    def source(c):
        n=nodes[c]
        p=lean/unquote('src/'+n['url'].split('/src/')[1].split('#')[0])
        a,b=map(int,LINK.fullmatch(n['url']).groups())
        lines=p.read_text().splitlines()[a-1:b]
        assert sha256('\n'.join(lines).encode()).hexdigest()==n['sha256']
        return dict(enumerate(lines,a))

    roles={(r['meeting'],r['dependency']):r['role'] for k in ['edges42','anchors44','roles46','anchors47']
           for r in read(RECEIPTS/(k+'.csv'))}
    pairs=read(RECEIPTS/'outside42.csv')
    missing={(r['meeting'],r[k]) for r in pairs for k in ['input1','input2']}-roles.keys()
    pending=sorted(read(RECEIPTS/'pending47.csv'),key=lambda r:-int(r['open_pairs']))
    assert missing=={(r['meeting'],t) for r in pending for t in r['missing_inputs'].split()}
    records=read(HERE/'reads48.csv')
    sites={r['meeting'] for r in records}
    expected={(c,t) for c,t in missing if c in sites}
    assert len(sites)==67 and len(expected)==233
    assert len(records)==len(expected) and {(r['meeting'],r['dependency']) for r in records}==expected

    db=connection(work)
    edges=db.execute(f"""select src_id,dst_id from e where via='value'
              and (src_id in ({','.join(sites)}) or dst_id in (select id from k where name like 'GlobalTheory.CompanionTheory.Ar.PB.Inputs%'))""").fetchall()
    edges={(str(c),str(t)) for c,t in edges}
    assert expected<=edges
    every={c for c,t in edges if t==PB}
    assert len(every)==166 and every=={c for c in nodes if PB in nodes[c]['inputs'].split()}
    spans={c:source(c) for edge in expected for c in edge}
    anchors=[]
    for i,r in enumerate(records,2):
        c,t=r['meeting'],r['dependency']
        name=nodes[t]['name']
        assert nodes[c]['mask']==nodes[t]['mask']=='31' and name==r['target_name']
        assert t in nodes[c]['inputs'].split()
        role=r['role']
        assert role in ('type','relay','projection','apply','bundle','nested','unused')
        roles[c,t]=role
        for a in map(int,r['lines'].split()):
            line=spans[c][a]
            if nodes[t]['kind']=='theorem':
                assert role in ('apply','relay','bundle')
                suffix=name.split('.')[-1]
                if suffix in ('proof','of_open','full'):
                    suffix='.'.join(name.split('.')[-2:])
                assert re.search(r"(?<![\w'])"+re.escape(suffix)+r"(?![\w'])",line),(c,name,line)
            anchors.append([c,t,role,i,nodes[c]['name'],name,nodes[c]['url'].split('#')[0]+'#L'+str(a),
                            sha256(line.encode()).hexdigest(),nodes[t]['url']])
    save(out,'anchors48','meeting dependency role reading_line caller input line sha256 target',anchors)
    file=lean/unquote('src/'+nodes[PB]['url'].split('/src/')[1].split('#')[0])
    lines=file.read_text().splitlines()
    fields=re.findall(r"[\w.]+", " ".join(lines[302:310]))
    assert len(fields)==sum(GROUPS)==17
    sel={nodes[c]['name'].split('.')[-1]:c for c in every
         if nodes[c]['name'].startswith(nodes[PB]['name']+'.')}
    table=[]
    j=0
    used=set()
    direct={'height':('1190298',182),'lineFibre':('1178043',54)}
    for a,n in enumerate(GROUPS):
        for b in range(n):
            key=branch(a,len(GROUPS))+branch(b,n)
            num=314+2*j
            name,target,path=re.fullmatch(r'theorem (\w+) \(h : Inputs\) : ([\w.]+) := h([.12]+)',lines[num-1]).groups()
            assert path==key and target==fields[j]
            call=sel.get(name,'')
            src=nodes[PB]['url'].split('#')[0]+'#L'+str(num)
            uses=set()
            if call:
                assert source(call)=={num:lines[num-1]} and roles[call,PB]=='projection'
                uses={c for c,t in edges if t==call}
                assert uses and uses<=every
                used.update(uses)
                assert {nodes[t]['name'].split('.')[-1] for c,t in expected if c==call and t!=PB}==BLOCK
                for c,t in expected:
                    if c==call and t!=PB:
                        assert roles[c,t]==('projection' if nodes[t]['name']==target else 'unused')
            raw=''
            if name in direct:
                c,k=direct[name]
                assert 'hIn'+key in source(c)[k] and c in every
                raw=nodes[c]['url'].split('#')[0]+'#L'+str(k)
            table.append([j+1,key,target,name,src,call,len(uses),' '.join(sorted(uses)),raw])
            j+=1
    assert {row[3] for row in table if not row[5]}=={'convergence','height','lineFibre'}
    assert len(sel)==14
    print('PB named uses',len(used),sum(r[6] for r in table),'selected from',len(every))
    save(out,'selector48','ordinal path field helper source body direct_users users example_without_helper',table)

    cleared=[]
    remain=defaultdict(list)
    for r in pairs:
        c,i,j=r['meeting'],r['input1'],r['input2']
        if not ({(c,i),(c,j)} & missing):
            continue
        if c in sites:
            cleared.append([c,i,j,r['reason'],roles[c,i],roles[c,j]])
        else:
            remain[c].append(r)
    save(out,'paired48','meeting input1 input2 reason role1 role2',cleared)
    rest=missing-expected
    next_rows=[]
    for c in sorted(remain):
        q=remain[c]
        next_rows.append([c,nodes[c]['name'],len(q),sum(r['reason']=='equal' for r in q),
                          ' '.join(sorted(t for v,t in rest if v==c))])
    save(out,'pending48','meeting name open_pairs equal missing_inputs',next_rows)
    assert len(cleared)==len({tuple(x[:3]) for x in cleared}) and len(next_rows)==499 and len(rest)==1542
    assert sum(map(len,remain.values()))+len(cleared)==2791
    print('Roles',Counter(roles[k] for k in expected),'anchors',len(anchors))
    print('New pairs',Counter(x[3] for x in cleared),'at',len(sites),'sites')
    print('Old or new pairs with roles',len(pairs)-sum(map(len,remain.values())),'of',len(pairs))
    print('Pending pairs',sum(map(len,remain.values())),'roles',len(rest),'sites',len(remain))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:5]))
