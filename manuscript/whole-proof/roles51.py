"""Reconcile all value inputs inside the Review 38 graph, including single inputs."""
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from urllib.parse import unquote
import sys,re
from roles41 import HERE,RECEIPTS,read,LINK,load_graph,ROLES
from paths import connection
from single32 import save


def source(lean,node):
    a,b=map(int,LINK.fullmatch(node['url']).groups())
    path=lean/'src'/unquote(node['url'].split('/src/')[1].split('#')[0])
    lines=path.read_bytes().split(b'\n')[a-1:b]
    assert len(lines)==b-a+1 and sha256(b'\n'.join(lines)).hexdigest()==node['sha256'],node['url']
    return {a+i:line.decode() for i,line in enumerate(lines)}


def merge(out,graph,work,lean):
    out.mkdir(exist_ok=True,parents=True)
    nodes=load_graph(graph/'dag38.csv')
    code={k:source(lean,r) for k,r in nodes.items()}
    assert [code['1164826'][255+i] for i in range(60)]==[code['1187506'][17+i] for i in range(60)]
    assert [code['1155957'][i] for i in range(18,109)]==[code['1156196'][i] for i in range(18,109)]
    db=connection(work)
    ids=','.join(nodes)
    raw=db.execute(f'select src_id,dst_id,via from e where src_id in ({ids}) and dst_id in ({ids})').fetchall()
    value={(str(i),str(j)) for i,j,m in raw if m=='value'}
    typed={(str(i),str(j)) for i,j,m in raw if m=='type'}
    assert value=={(k,t) for k,r in nodes.items() for t in r['inputs'].split()}
    assert (len(value),len(typed),len(typed-value))==(3498,1566,657)
    save(out,'typeonly51','meeting dependency caller input',[
        [c,t,nodes[c]['name'],nodes[t]['name']] for c,t in sorted(typed-value)])
    # The suffixes of these generated proofs are not literal Lean tokens.
    # The scalar proof alone requires map_zsmul and HSMul.hSMul.
    generated={'1156678':112,'1156679':117,'1156742':70,'1156743':75}
    for t in generated:
        z={i for i, in db.execute(f"select dst_id from e where via='value' and src_id={t} and dst_id in (395,28943)").fetchall()}
        assert z==({395,28943} if t in ('1156679','1156743') else set())
    roles={}
    refs=defaultdict(list)
    def put(c,t,role,ref):
        assert (c,t) in value and role in ROLES|{'nested'}
        assert roles.setdefault((c,t),role)==role,(c,t)
        refs[c,t].append(ref)
    for table in ('edges42','anchors44','roles46','anchors47','anchors48','anchors50'):
        for i,r in enumerate(read(RECEIPTS/(table+'.csv')),2):
            put(r['meeting'],r['dependency'],r['role'],f'receipts/{table}.csv#L{i}')
    assert len(roles)==1749
    # Apply the previously published correction without altering the earlier tables.
    correction=('1182353','1143697')
    assert roles[correction]=='projection' and 'flat_herm_root_line_degree hIn' in code['1182353'][52]
    for i,r in enumerate(read(RECEIPTS/'joint50.csv'),2):
        if r['id']==correction[0]:
            roles[correction]=r['inputs']
            refs[correction].append(f'receipts/joint50.csv#L{i}')
    assert roles[correction]=='relay'
    missing=read(RECEIPTS/'pending50.csv')
    want={(r['meeting'],t) for r in missing for t in r['missing_inputs'].split()}
    solo=[(c,r['inputs']) for c,r in nodes.items() if len(r['inputs'].split())==1]
    assert len(want)==1029 and len(solo)==720 and value-roles.keys()==want|set(solo)
    for family in ('reads','solo'):
        line_hashes=[]
        decisions=[]
        for index,letter in enumerate('abc'):
            fname=family+'51'+letter+'.csv'
            rows=read(HERE/fname)
            expected=(set(solo[index*240:(index+1)*240]) if family=='solo' else
                      {(r['meeting'],t) for r in missing[(0,105,240)[index]:(105,240,349)[index]]
                       for t in r['missing_inputs'].split()})
            assert len(expected)==len(rows) and expected=={(r['meeting'],r['dependency']) for r in rows},fname
            for i,r in enumerate(rows,2):
                c,t=r['meeting'],r['dependency']
                key=(c,t)
                name=nodes[t]['name']
                ref=fname+f'#L{i}'
                assert key not in roles and name==r['target_name'],ref
                put(c,t,r['role'],ref)
                decisions.append(r['role'])
                nums=list(map(int,r['lines'].split()))
                assert nums and len(nums)==len(set(nums))
                for a in nums:
                    line=code[c][a]
                    assert line.strip(),ref
                    if nodes[t]['kind']=='theorem':
                        suffix=name.split('.')[-1]
                        if t in generated:
                            assert a==generated[t] and ('map_update_add' if suffix=='_proof_1' else 'map_update_smul') in line
                            assert name.startswith(nodes[c]['name']+'._proof_')
                        else:
                            assert re.search(r"(?<![\w'])"+re.escape(suffix)+r"(?![\w'])",line),(ref,name,line)
                    line_hashes.append([ref,c,t,a,sha256(line.encode()).hexdigest()])
        print(family,len(decisions),len(line_hashes),Counter(decisions))
        save(out,family+'-lines51','reading meeting input line sha256',line_hashes)
    assert roles.keys()==value
    def origin(c,t):
        return ' '.join(refs[c,t])
    save(out,'roles51','meeting dependency inputs mask role reference reading',[
        [c,t,len(nodes[c]['inputs'].split()),nodes[c]['mask'],roles[c,t],
         'both' if (c,t) in typed else 'value',origin(c,t)] for c,t in sorted(value)])
    print('Whole graph',Counter(roles.values()))
    print('Type-only within this graph',len(typed-value),'at',len({c for c,t in typed-value}))
    print('Also type references',Counter(roles[k] for k in value&typed))
    # Rebuild all unordered pairs. Earlier tables retain the independent interaction readings.
    old={}
    for table in ('all-pairs42','outside42'):
        for i,r in enumerate(read(RECEIPTS/(table+'.csv')),2):
            k=r['meeting'],r['input1'],r['input2']
            assert k not in old
            old[k]=(r.get('reason','first'),f'receipts/{table}.csv#L{i}')
    pairs=[]
    totals=Counter()
    newly=Counter()
    for c,r in nodes.items():
        for a,b in combinations(sorted(r['inputs'].split(),key=int),2):
            reason,ref=old.pop((c,a,b))
            left,right=roles[c,a],roles[c,b]
            new=int((c,a) in want or (c,b) in want)
            if new:
                newly[reason]+=1
            totals[reason,tuple(sorted((left,right)))]+=1
            pairs.append([c,a,b,reason,left,right,new,ref])
    assert not old and len(pairs)==11755 and sum(newly.values())==1323
    save(out,'pairs51','meeting input1 input2 reason role1 role2 new earlier',pairs)
    save(out,'breakdown51','reason role_a role_b pairs',[
        [r,*ab,n] for (r,ab),n in sorted(totals.items())])
    print('Newly covered',newly)
    for why in ('first','equal','contained','covered','all'):
        q=[p for p in pairs if why=='all' or p[3]==why]
        print(why,len(q),*[sum(len(set(p[4:6])&held)>0 for p in q)
              for held in ({'unused'},{'unused','type','nested'},{'apply'})])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Run with assertions enabled')
    merge(*map(Path,sys.argv[1:5]))
