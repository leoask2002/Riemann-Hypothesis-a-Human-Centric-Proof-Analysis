"""Read the 180 local proof bindings before assigning roles at the two different projections."""
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re,sys
from urllib.parse import unquote
from paths import connection
from roles41 import RECEIPTS, read, load_graph, graph_path, LINK
from single32 import save

SITE='1209854'
AB='1209865'
KUN='1209855'
RET=[90,119,138,176,180]
OUT=['1139093','1204225','1075306','1075334','1075341']
PRE={'1138710':'hAIS','1204224':'hDBH'}
VARS=['hResK','hAIS','hDBH']


def run(out,graph,work,lean):
    out.mkdir(exist_ok=True,parents=True)
    nodes=load_graph(graph_path(out,graph))
    def source(c):
        n=nodes[c]
        assert n['mask']=='31'
        p=lean/unquote('src/'+n['url'].split('/src/')[1].split('#')[0])
        a,b=map(int,LINK.fullmatch(n['url']).groups())
        lines=p.read_text().splitlines()[a-1:b]
        assert sha256('\n'.join(lines).encode()).hexdigest()==n['sha256']
        return dict(enumerate(lines,a))
    lines=source(SITE)
    assert lines[365].strip()=='exact ⟨s90, s119, s138, s176, s180⟩'
    base=nodes[SITE]['url'].split('#')[0]
    db=connection(work)
    ids=','.join((SITE,AB,KUN))
    refs=db.execute(f"""select e.src_id,k.id,k.name,k.kind,e.via from e join k on k.id=e.dst_id
        where e.src_id in ({ids}) order by 1,2""").fetchall()
    # Every leading theorem is written out in full at this site.
    th={name:str(i) for c,i,name,kind,via in refs if str(c)==SITE and kind=='theorem' and via=='value'}
    assert len(th)==193
    live={(str(c),str(i)) for c,i,_,_,via in refs if via=='value'}
    heads={}
    anc={}
    pars={}
    other={}
    args={}
    for i in range(1,181):
        l=lines[184+i]
        m=re.fullmatch(r'  have s(\d+) := (\S+)(.*)',l)
        assert int(m[1])==i and m[2] in th
        heads[i]=m[2]
        args[i]=m[3].strip()
        pars[i]=[int(j) for j in re.findall(r'\bs(\d+)\b',m[3])]
        assert all(j<i for j in pars[i])
        anc[i]={i}.union(*(anc[j] for j in pars[i]))
        other[i]={v for v in VARS if re.search(r'\b'+v+r'\b',m[3])}
    assert len(set(heads.values()))==180 and set.union(*(anc[i] for i in RET))==set(heads)
    assert sum(map(len,pars.values()))==226
    extra=set(th)-set(heads.values())
    assert all(n in ('And.left','And.right') or any(n in a for a in args.values()) for n in extra)
    assert '.2.1' in args[4] and '.2.2' in args[155]
    def fmt(items):
        return ' '.join(map(str,sorted(items)))
    def title(i):
        return '.'.join(heads[i].split('.')[-2:])
    def deps(part):
        return set.union(*(other[j] for j in part))
    def distinct(i):
        return [j for j in RET if i in anc[j]]
    # Retain the local graph, including intermediate steps outside dag38.
    table=[]
    for i in heads:
        inline=[th[n] for n in extra if n in args[i]]
        table.append([i,th[heads[i]],heads[i],fmt(pars[i]),fmt(inline),fmt(other[i]),fmt(distinct(i)),
                      len(anc[i]),base+f'#L{i+184}',sha256(lines[i+184].encode()).hexdigest()])
    save(out,'bindings46','step supplier theorem local_inputs named_inline premises returns ancestors source line_hash',table)
    sets={str(j):anc[j] for j in RET}
    sets.update(Moriwaki=anc[90]|anc[119],HSUse=anc[138]|anc[176]|anc[180])
    assert [len(x) for x in sets.values()]==[90,32,136,50,54,119,178]
    assert set.intersection(*(anc[j] for j in RET))=={82,83,84}
    assert deps(anc[119])==set() and deps(anc[176])==deps(anc[180])=={'hResK','hAIS'}
    plans=[]
    for name,part in sets.items():
        outputs={'Moriwaki':RET[:2],'HSUse':RET[2:]}.get(name,[int(name)] if name.isdigit() else [])
        assert all(set(pars[i])<=part for i in part)
        # A separate backward walk reconstructs exactly this selected subsequence.
        taken=set(outputs)
        for j in range(180,0,-1):
            if j in taken:
                taken.update(pars[j])
        assert taken==part
        plans.append([name,fmt(outputs),fmt(deps(part)),len(part),fmt(part),fmt(set(heads)-part)])
    save(out,'slices46','name outputs premises steps retain omit',plans)
    nested=[]
    for i in heads:
        for j,k in combinations(sorted(set(pars[i])),2):
            rel='first common step' if not any({j,k}<=anc[q] for q in pars[i]) else 'also via an input'
            if j in anc[k]:
                rel='one supplies the other'
            nested.append([i,j,k,title(i),title(j),title(k),rel,fmt(distinct(i))])
    save(out,'inside46','step left right caller input1 input2 relation outputs',nested)
    pending=read(RECEIPTS/'outside42.csv')
    old={(r['meeting'],r['dependency']):r['role'] for k in ['edges42','anchors44'] for r in read(RECEIPTS/(k+'.csv'))}
    missing={(x['meeting'],x[k]) for x in pending for k in ('input1','input2')}-old.keys()
    assert len(missing)==2118
    new={(c,t) for c,t in missing if c in (SITE,AB,KUN)}
    assert len(new)==96 and new<=live
    defs=sorted(t for c,t in new if c==SITE and nodes[t]['kind']=='def')
    # Cross-check the short readings against the type references of the named lines.
    qq=','.join(th.values())
    pairs=db.execute(f"""select src_id,dst_id from e where via='type'
        and src_id in ({qq}) and dst_id in ({','.join(defs)})""").fetchall()
    typing=defaultdict(set)
    for u,v in pairs:
        typing[str(v)].add(str(u))
    assert set(typing)==set(defs)
    roles=dict(old)
    rows=[]
    for c,t in sorted(new):
        n=nodes[t]
        lines_c=source(c)
        assert t in nodes[c]['inputs'].split()
        anchor=[]
        types=[]
        if c==SITE:
            if n['kind']=='theorem':
                anchor=[k for k,l in lines.items() if k>=185 and n['name'] in l]
                assert anchor
                role='relay' if all(lines[k].endswith(n['name']) for k in anchor) else 'apply'
                reason='Pass the stated fact without arguments' if role=='relay' else 'Apply the theorem to explicit arguments'
            elif t in OUT:
                role='bundle'
                anchor=[182+OUT.index(t)//2,184+RET[OUT.index(t)],365]
                assert n['name'] in lines[anchor[0]]
                reason='Construct and return s'+str(RET[OUT.index(t)])
            elif t in PRE:
                role='relay'
                anchor=[184+j for j in heads if PRE[t] in other[j]]
                reason='Supply '+PRE[t]+' to the indicated steps'
            else:
                role='type'
                types=sorted(typing[t])
                names=[q for q in th if th[q] in types]
                anchor=[k for k,l in lines.items() if k>=185 and any(q in l for q in names)]
                reason='In the types of the listed theorem inputs. No separate explicit invocation of the proposition.'
                if t=='1139512':
                    assert n['name'].endswith('.PFCoordStatement') and anchor==[252]
                    assert 'degree_and_coordinates_of_resolution' in args[68] and '.2)' in args[68]
                    role='projection'
                    reason='Use the second component of the resolution pair as input to s68'
                if t=='1139510':
                    reason='First coordinate of a pair whose second projection alone is selected at s68'
                    role='unused'
                    assert '.2)' in lines[252]
        else:
            line=370 if c==AB else 378
            call='(hsChain hResK hAIS hDBH)'
            assert re.findall(re.escape(call)+r'([.12]+)',lines_c[line])==(['.1','.2.1'] if c==AB else ['.2.2'])
            anchor=[line]
            if t==SITE or t=='1209864':
                role='apply'
                reason='Invoke chain and select components' if t==SITE else 'Apply Moriwaki criterion to the first two components'
            elif t in PRE:
                role='relay'
                reason='Supply '+PRE[t]+' as argument'
            else:
                assert t in OUT
                kept=t in (OUT[:2] if c==AB else OUT[2:])
                role='projection' if kept else 'unused'
                reason=('Select' if kept else 'Skip')+' component '+str(OUT.index(t)+1)
        assert anchor
        source(t)
        roles[c,t]=role
        rows.append([c,t,nodes[c]['name'],n['name'],role,reason,fmt(anchor),fmt(types),
                     base+'#L'+str(min(anchor)),n['url']])
    save(out,'roles46','meeting dependency caller target_name role interpretation lines type_users first_anchor target',rows)
    uses={r[1]:set.union(*(set(distinct(int(l)-184)) for l in r[6].split()))
          for r in rows if r[0]==SITE and r[4]=='apply'}
    assert len(uses)==34
    todo=[]
    cleared=[]
    for r in pending:
        c,i,j=r['meeting'],r['input1'],r['input2']
        if (c,i) not in roles or (c,j) not in roles:
            todo.append(r)
        elif (c,i) in new or (c,j) in new:
            together='outside test'
            if c==SITE and i in uses and j in uses:
                together=fmt(uses[i]&uses[j]) or 'disjoint'
            cleared.append([c,i,j,r['reason'],roles[c,i],roles[c,j],together])
    assert sum(r[-1]=='disjoint' for r in cleared)==190
    assert sum(r[-1]!='outside test' for r in cleared)==561
    save(out,'paired46','meeting input1 input2 reason role1 role2 shared_outputs',cleared)
    before=Counter(r['reason'] for r in pending if any((r['meeting'],r[k]) in missing for k in ['input1','input2']))
    assert sum(before.values())==8094
    rest=missing-new
    todo_rows=[]
    for c in sorted({c for c,t in rest}):
        q=[r for r in todo if r['meeting']==c]
        todo_rows.append([c,nodes[c]['name'],len(q),sum(r['reason']=='equal' for r in q),
                          fmt(t for v,t in rest if v==c)])
    save(out,'pending46','meeting name open_pairs equal missing_inputs',todo_rows)
    print('Local binding pairs',Counter(r[6] for r in nested))
    print('Roles',Counter(r[4] for r in rows))
    print('New pair readings',len(cleared),Counter(r[3] for r in cleared))
    print('Remaining pairs, input roles, sites',len(todo),len(rest),len(todo_rows))
    assert len(cleared)+len(todo)==8094
    a,b=sets['Moriwaki'],sets['HSUse']
    assert len(a&b)==117 and a-b=={118,119} and len(b-a)==61
    assert Counter(r[4] for r in rows)==dict(apply=37,type=30,relay=12,unused=6,bundle=5,projection=6)
    assert len(nested)==270 and sum(r[6]=='first common step' for r in nested)==251
    assert len({(r[1],r[2]) for r in nested if r[6]=='first common step'})==236
    assert (len(cleared),len(todo),len(rest),len(todo_rows))==(3145,4949,2022,585)
    print('Caller intersection, only Moriwaki, only HSUse',len(a&b),len(a-b),len(b-a))


if __name__=='__main__':
    run(*map(Path,sys.argv[1:5]))
