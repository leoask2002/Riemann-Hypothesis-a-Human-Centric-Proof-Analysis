"""Audit nineteen sites in decreasing order of open pair count, then compare all hsLinks projections."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import re, sys
from urllib.parse import unquote
from paths import connection
from roles41 import HERE, RECEIPTS, read, load_graph, graph_path, LINK
from single32 import save

LINKS='1139346'
CHOICES={'1143526':(15,'3'), '1155251':(13,'1'), '1156234':(16,'1234'),
         '1159041':(14,'3'), '1159042':(13,'56')}
FIELDS=['1138752','1138751','1138743','1138746','1138748',None]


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

    roles={(r['meeting'],r['dependency']):r['role'] for k in ['edges42','anchors44','roles46']
           for r in read(RECEIPTS/(k+'.csv'))}
    pairs=read(RECEIPTS/'outside42.csv')
    missing={(r['meeting'],r[k]) for r in pairs for k in ['input1','input2']}-roles.keys()
    pending=sorted(read(RECEIPTS/'pending46.csv'),key=lambda r:-int(r['open_pairs']))
    assert missing=={(r['meeting'],t) for r in pending for t in r['missing_inputs'].split()}
    sites={r['meeting'] for r in pending if int(r['open_pairs'])>=39}
    expected={(c,t) for c,t in missing if c in sites}
    assert len(sites)==19 and len(expected)==247
    records=read(HERE/'reads47.csv')
    assert len(records)==len(expected) and {(r['meeting'],r['dependency']) for r in records}==expected

    db=connection(work)
    edges=db.execute(f"""select src_id,dst_id from e where via='value'
              and (src_id in ({','.join(sites)}) or dst_id={LINKS})""").fetchall()
    edges={(str(c),str(t)) for c,t in edges}
    assert expected<=edges
    assert {c for c,t in edges if t==LINKS}==set(CHOICES)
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
                assert role in ('apply','relay')
                suffix=name.split('.')[-1]
                if suffix in ('proof','of_open','full'):
                    suffix='.'.join(name.split('.')[-2:])
                assert re.search(r"(?<![\w'])"+re.escape(suffix)+r"(?![\w'])",line),(c,name,line)
            anchors.append([c,t,role,i,nodes[c]['name'],name,nodes[c]['url'].split('#')[0]+'#L'+str(a),
                            sha256(line.encode()).hexdigest(),nodes[t]['url']])
    save(out,'anchors47','meeting dependency role reading_line caller input line sha256 target',anchors)
    picks=[]
    for c,(num,choice) in CHOICES.items():
        line=spans[c][num]
        assert 'hsLinks_of_use hU hBig' in line
        if 'obtain' in line:
            labels=[s.strip() for s in line.split('⟨')[1].split('⟩')[0].split(',')]
            assert len(labels)==6
            assert ''.join(str(j) for j,label in enumerate(labels,1) if label!='-')==choice
            assert all(label in spans[c][num+1] for label in labels if label!='-')
        else:
            assert line.rstrip(' ⟩,').endswith(')'+'.2'*(int(choice)-1)+'.1')
        for j,t in enumerate(FIELDS,1):
            if t:
                assert (roles[c,t]=='projection')==(str(j) in choice)
                if str(j) not in choice:
                    assert roles[c,t]==('relay' if (c,t)==('1143526','1138751') else 'unused')
        picks.append([c,nodes[c]['name'],num,' '.join(choice),
                      ' '.join(str(i) for i in range(1,7) if str(i) not in choice),
                      nodes[c]['url'].split('#')[0]+'#L'+str(num)])
    save(out,'picks47','id name line select skip anchor',picks)
    assert set(''.join(x for _,x in CHOICES.values()))==set('123456')
    assert 'hU.z1' in spans['1143526'][88] and 'hU.z1' in spans[LINKS][14]
    assert 'h.1' in spans['1138908'][20]
    block=spans['1207942']
    assert all(block[i]==block[i+27] for i in range(147,162))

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
    save(out,'paired47','meeting input1 input2 reason role1 role2',cleared)
    rest=missing-expected
    next_rows=[]
    for c in sorted(remain):
        q=remain[c]
        next_rows.append([c,nodes[c]['name'],len(q),sum(r['reason']=='equal' for r in q),
                          ' '.join(sorted(t for v,t in rest if v==c))])
    save(out,'pending47','meeting name open_pairs equal missing_inputs',next_rows)
    assert len(cleared)==2158 and len(next_rows)==566 and len(rest)==1775
    assert sum(map(len,remain.values()))+len(cleared)==4949
    print('Roles',Counter(roles[k] for k in expected),'anchors',len(anchors))
    print('New pairs',Counter(x[3] for x in cleared),'at',len(sites),'sites')
    print('Old or new pairs with roles',len(pairs)-sum(map(len,remain.values())),'of',len(pairs))
    print('Pending pairs',sum(map(len,remain.values())),'roles',len(rest),'sites',len(remain))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:5]))
