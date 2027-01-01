"""Check original lines for 150 more sites. Compare two nested assumptions at every joint reference."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import re, sys
from urllib.parse import unquote
from paths import connection
from roles41 import HERE, RECEIPTS, read, load_graph, graph_path, LINK
from single32 import save

PB='1143697'
GIVEN='1143840'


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

    roles={(r['meeting'],r['dependency']):r['role'] for k in ['edges42','anchors44','roles46','anchors47','anchors48']
           for r in read(RECEIPTS/(k+'.csv'))}
    pairs=read(RECEIPTS/'outside42.csv')
    missing={(r['meeting'],r[k]) for r in pairs for k in ['input1','input2']}-roles.keys()
    pending=sorted(read(RECEIPTS/'pending48.csv'),key=lambda r:-int(r['open_pairs']))
    assert missing=={(r['meeting'],t) for r in pending for t in r['missing_inputs'].split()}
    records=read(HERE/'reads50.csv')
    sites={r['meeting'] for r in records}
    expected={(c,t) for c,t in missing if c in sites}
    assert len(sites)==150 and len(expected)==513
    assert len(records)==len(expected) and {(r['meeting'],r['dependency']) for r in records}==expected

    db=connection(work)
    edges=db.execute(f"""select src_id,dst_id from e where via='value'
              and (src_id in ({','.join(sites)}) or dst_id in ({PB},{GIVEN}))""").fetchall()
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
                if suffix=='_proof_11':
                    assert (c,t,a)==('1182917','1182916',47)
                    assert 'pot m := ' in line and 'cusp_volume_limit hG' in line
                    assert nodes[t]['name']==nodes[c]['name']+'._proof_11'
                    assert (t,'1182914') in edges
                else:
                    assert re.search(r"(?<![\w'])"+re.escape(suffix)+r"(?![\w'])",line),(c,name,line)
                if name.startswith(nodes[PB]['name']+'.'):
                    assert re.search(r"\b(hIn|hI|hin|hPB)\."+re.escape(suffix)+r"\b",line)
            if role=='unused':
                assert 'intro ' in line
            anchors.append([c,t,role,i,nodes[c]['name'],name,nodes[c]['url'].split('#')[0]+'#L'+str(a),
                            sha256(line.encode()).hexdigest(),nodes[t]['url']])
    save(out,'anchors50','meeting dependency role reading_line caller input line sha256 target',anchors)
    raw={c for c,t in edges if t==GIVEN}
    giv=raw & nodes.keys()
    print('Raw references to Given',len(raw),'outside this DAG',sorted(raw-giv)[:15])
    # Two references to Given do not occur as source nodes in dag38.
    assert raw-giv=={'1177827','1178901'}
    extra=[]
    for node in sorted(raw-giv):
        name,path,a,b,mask,aux=db.execute(
            'select name,file,start_line,end_line,thm_mask,aux_rule from k where id=?',[int(node)]).fetchone()
        assert mask==31 and aux=='self'
        data='\n'.join((lean/path).read_text().splitlines()[a-1:b])
        assert 'Given →' in data
        url=nodes[GIVEN]['url'].split('/src/')[0]+'/'+path+f'#L{a}-L{b}'
        extra.append([node,name,mask,'type',url,sha256(data.encode()).hexdigest()])
    save(out,'extra50','id name mask local_role url sha256',extra)
    assert len(giv)==161 and giv=={c for c in nodes if GIVEN in nodes[c]['inputs'].split()}
    assert len(sites&giv)==76 and len(sites&every)==74 and not sites&giv&every
    assert len(giv&every)==57
    # The earlier projection label describes extraction from Given.
    # At the PB.Inputs edge the unpacked hIn is forwarded as a whole.
    c='1182353'
    assert roles[c,PB]=='projection' and 'flat_herm_root_line_degree hIn' in source(c)[52]
    roles[c,PB]='relay'
    shared=[]
    for c in sorted(giv&every):
        lines=source(c)
        # Record the tenth projection and tuple unpacking separately. The
        # eleventh slot of Given is HS. A substring match there would be a false hit.
        hits=[k for k,v in lines.items() if re.search(
            r"\b(?:hG|hGiv)"+r"\.2"*9+r"\.1\b",v)]
        split={'1181273':199,'1181631':24,'1182353':41,'1188032':100,
               '1190302':76,'1195361':16,'1195831':19}
        if c in split:
            k=split[c]
            assert '⟨' in lines[k] and len(lines[k].split('⟨',1)[1].split('⟩')[0].split(','))>=11
            assert lines[k].split('⟨',1)[1].split(',')[9].strip().startswith('h')
            mode='unpack'
        elif hits:
            mode,k='tenth',hits[0]
        elif c=='1195353':
            mode,k='separate',29
            assert 'hPB' in lines[k] and 'hPB' in lines[36]
        else:
            mode,k='no selection identified',None
        url=nodes[c]['url']
        shared.append([c,nodes[c]['name'],roles[c,GIVEN],roles[c,PB],mode,
                       url.split('#')[0]+'#L'+str(k) if k else '',url,nodes[c]['sha256']])
    print('Joint references',Counter(x[4] for x in shared))
    save(out,'joint50','id name given inputs selection line caller sha256',shared)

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
    save(out,'paired50','meeting input1 input2 reason role1 role2',cleared)
    rest=missing-expected
    next_rows=[]
    for c in sorted(remain):
        q=remain[c]
        next_rows.append([c,nodes[c]['name'],len(q),sum(r['reason']=='equal' for r in q),
                          ' '.join(sorted(t for v,t in rest if v==c))])
    save(out,'pending50','meeting name open_pairs equal missing_inputs',next_rows)
    assert len(cleared)==len({tuple(x[:3]) for x in cleared}) and len(next_rows)==349 and len(rest)==1029
    assert sum(map(len,remain.values()))+len(cleared)==2149
    print('Roles',Counter(roles[k] for k in expected),'anchors',len(anchors))
    print('New pairs',Counter(x[3] for x in cleared),'at',len(sites),'sites')
    print('Old or new pairs with roles',len(pairs)-sum(map(len,remain.values())),'of',len(pairs))
    print('Pending pairs',sum(map(len,remain.values())),'roles',len(rest),'sites',len(remain))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:5]))
