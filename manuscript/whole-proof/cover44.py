"""Read every first-level input of each incomparable pair with a covering third input."""
from roles41 import HERE, RECEIPTS, ROLES, LINK, read, load_graph, graph_path
from roles42 import write
from collections import Counter
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote
import sys


def run(out, graph, lean):
    out.mkdir(exist_ok=True, parents=True)
    nodes=load_graph(graph_path(out,graph))
    old={(r['meeting'],r['dependency']):r['role'] for r in read(RECEIPTS/'edges42.csv')}
    other=read(RECEIPTS/'outside42.csv')
    pairs=[r for r in other if r['reason']=='covered']
    assert len(pairs)==len(set((r['meeting'],r['input1'],r['input2']) for r in pairs))==449
    assert Counter(r['known_roles'] for r in pairs)=={'2':27,'1':127,'0':295}
    def required(cols):
        return {(r['meeting'],r[k]) for r in pairs for k in cols.split()}
    endpoints=required('input1 input2')
    need=endpoints|required('cover')
    new=need-old.keys()
    assert len(new)==425 and len(endpoints)==418
    sites=read(HERE/'meet44.csv')
    assert len(sites)==54 and {r['meeting'] for r in sites}=={c for c,_ in new}
    for r in sites:
        assert r['observation'] and nodes[r['meeting']]['name'].split('.')[-1]==r['caller']
    lines={}
    for t in {i for pair in need for i in pair}:
        n=nodes[t]
        assert n['mask']=='31'
        a,b=map(int,LINK.fullmatch(n['url']).groups())
        path=unquote(n['url'].split('/src/')[1].split('#')[0])
        assert '..' not in Path(path).parts and not path.startswith('/')
        body=(lean/'src'/path).read_bytes().split(b'\n')[a-1:b]
        assert sha256(b'\n'.join(body)).hexdigest()==n['sha256']
        lines[t]=dict(enumerate(body,a))
    roles=dict(old)
    indexed=[]
    for i,r in enumerate(read(HERE/'edge44.csv'),2):
        c,t=r['meeting'],r['dependency']
        role=r['role']
        assert (c,t) in new and (c,t) not in roles and role in ROLES|{'nested'}
        assert nodes[t]['name'].split('.')[-1]==r['name']
        roles[c,t]=role
        line=int(r['anchor'])
        text=lines[c][line].decode().strip()
        assert text and t in nodes[c]['inputs'].split()
        if nodes[t]['kind']=='theorem':
            assert r['name'] in text and role in ('apply','relay')
        indexed.append(dict(r,source=f'edge44.csv#L{i}',anchor_sha256=sha256(lines[c][line]).hexdigest(),
                            usage=nodes[c]['url'].split('#')[0]+f'#L{line}',target=nodes[t]['url']))
    assert roles.keys()==old.keys()|new
    write(out,'anchors44',indexed)
    first=[]
    cols=['input1','input2']
    def reaches(t):
        return set(nodes[t]['suppliers'].split())
    for r in pairs:
        c,i,j,k=(r[b] for b in ['meeting',*cols,'cover'])
        assert int(i)<int(j) and len({i,j,k})==3
        inputs=nodes[c]['inputs'].split()
        possible=[t for t in inputs if reaches(i)|reaches(j)<=reaches(t)]
        assert k==min(possible,key=int) and reaches(i)-reaches(j) and reaches(j)-reaches(i)
        assert {i,j,k}<=set(inputs)
        assert int(r['known_roles'])==sum((c,t) in old for t in [i,j])
        first.append(dict(meeting=c,input1=i,input2=j,cover=k,role1=roles[c,i],role2=roles[c,j],
                          cover_role=roles[c,k],covers=len(possible),old_roles=r['known_roles']))
    write(out,'covered44',first)
    print('Sites, checked spans, endpoints, new endpoints, extra new covers',
          len(set(c for c,_ in need)),len(lines),len(endpoints),len(endpoints-old.keys()),len(new-endpoints))
    print('New readings',Counter(roles[k] for k in new))
    print('Incomparable pairs by endpoint roles',Counter(tuple(sorted((r['role1'],r['role2']))) for r in first))
    print('Cover roles',Counter(r['cover_role'] for r in first))
    totals=[]
    for why in ['equal','contained','covered']:
        rows=[r for r in other if r['reason']==why]
        for stage,edge in [('before',old),('after',roles)]:
            count=Counter(sum((r['meeting'],r[k]) in edge for k in cols) for r in rows)
            totals.append(dict(reason=why,stage=stage,total=len(rows),neither=count[0],
                               one=count[1],both=count[2]))
            print(*totals[-1].values())
    write(out,'screen44',totals)
    outside={(r['meeting'],r[k]) for r in other for k in cols}
    print('Edges without a role and their sites',len(outside-roles.keys()),
          len({c for c,t in outside-roles.keys()}))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
