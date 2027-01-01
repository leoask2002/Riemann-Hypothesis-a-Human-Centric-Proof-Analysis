"""Compare sealed, target-only readings with the previous audit and the independent Shore export."""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
import sys,re
from urllib.parse import unquote
from scipy.sparse.csgraph import breadth_first_order
from roles41 import HERE,RECEIPTS,read
from roles42 import write
from paths import connection,load_graph,check,HASHES
import csv,gzip

ROOT='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'
SPAN=r'(src/[^#\s)]+)#L(\d+)(?:-L(\d+))?'
def parse(m):
    return unquote(m[1]),int(m[2]),int(m[3] or m[2])


def run(out,work,lean):
    out.mkdir(parents=True,exist_ok=True)
    for f,expected in [('protocol44.md','7cde3f3dd5b2843ea838d815912916fae946aac2c0d1742bc3271cf868767ef0'),
                       ('blind44.csv','067451255092ac9e5a01a70e991d332475900e02e3b600d62d360a89adde0186'),
                       ('blind44.md','dc4b0f5feb800d31ca7e1d1863265324fd4706985a4fb47105b6dd83de275fe6')]:
        assert sha256((HERE/f).read_bytes()).hexdigest()==expected
    records=read(HERE/'blind44.csv')
    assert len(records)==163
    notes=defaultdict(list)
    uses=defaultdict(list)
    whole=defaultdict(list)
    for line,r in enumerate(read(RECEIPTS/'whole43.csv'),2):
        if m:=re.fullmatch(SPAN,r['target'].removeprefix(ROOT)):
            f,a,b=parse(m)
            whole[f].append((a,b,r['id']))
    for f in sorted([*HERE.glob('*.md'),*HERE.glob('*-uses.csv')]):
        if re.search(r'(?:^|\D)(\d\d)(?:-uses\.csv|\.md)$',f.name) and int(re.search(r'(\d\d)(?:-uses\.csv|\.md)$',f.name)[1])>=44:
            continue
        if f.suffix=='.md':
            for m in re.finditer(re.escape(ROOT)+SPAN,f.read_text()):
                p,a,b=parse(m)
                notes[p].append((a,b,f.name))
        else:
            for i,r in enumerate(read(f),2):
                if m:=re.fullmatch(SPAN,(r.get('target') or '').removeprefix(ROOT)):
                    p,a,b=parse(m)
                    uses[p].append((a,b,f.name+'#L'+str(i)))
    positions=sorted({r[k] for r in records for k in ('target','consumer')})
    spans={s:parse(re.fullmatch(SPAN,s)) for s in positions}
    db=connection(work)
    db.execute('create temp table positions(label varchar, file varchar, a int, b int)')
    db.executemany('insert into positions values (?,?,?,?)',[(s,*spans[s]) for s in positions])
    located=defaultdict(list)
    for label,i,name,kind,mask,x,y,a,b in db.execute("""
        select p.label,k.id,k.name,k.kind,k.thm_mask,k.start_line,k.end_line,p.a,p.b
        from positions p join k on p.file=k.file
        where k.aux_rule='self' and k.start_line<=p.b and k.end_line>=p.a order by k.id""").fetchall():
        located[label].append((i,name,kind,mask,x<=a and b<=y))
    check(work/'decls.csv.gz',HASHES['decls.csv.gz'])
    outside=defaultdict(list)
    missing={p for s,(p,a,b) in spans.items() if not located[s]}
    with gzip.open(work/'decls.csv.gz','rt') as stream:
        for d in csv.DictReader(stream):
            if d['file'] in missing:
                outside[d['file']].append(d)
    unique={}
    result=[]
    for s,(p,a,b) in spans.items():
        assert '..' not in Path(p).parts
        raw=(lean/p).read_bytes().split(b'\n')
        assert 1<=a<=b<=len(raw)-int(not raw[-1])
        data=b'\n'.join(raw[a-1:b])
        assert data.strip()
        def hits(scope):
            return ' '.join(sorted({f for x,y,f in scope[p] if x<=b and y>=a}))
        owners=located[s]
        if len(owners)==1 and owners[0][-1]:
            unique[s]=owners[0][0]
        extra=[d for d in outside[p] if not owners and int(d['end_line'])>=a and int(d['start_line'])<=b]
        assert owners or (extra and all(d['in_cone']=='false' for d in extra))
        result.append(dict(outside=' '.join(d['decl'] for d in extra),span=s,sha256=sha256(data).hexdigest(),owner=unique.get(s,''),
                           overlap=' '.join(str(o[0]) for o in owners),
                           masks=' '.join(str(o[3]) for o in owners),notes=hits(notes),
                           comparison_targets=hits(uses),whole_targets=hits(whole)))
    write(out,'blind-spans44',result)
    print('Distinct spans, unambiguous owners, distinct declarations',len(result),len(unique),len(set(unique.values())))
    for k in ('target','consumer'):
        group={r[k] for r in records}
        print(k,len(group),[(f,sum(bool(r[f]) for r in result if r['span'] in group)) for f in
              ('owner','overlap','notes','comparison_targets','whole_targets')])
        print('Masks',Counter(r['masks'] for r in result if r['span'] in group))
    prior={x['span'] for x in result if x['notes']}
    gaps=[]
    for r in records:
        t=r['target']
        if t not in prior:
            raw=next(y for y in result if y['span']==t)
            section='off path' if raw['outside'] else ('one' if raw['owner'] else 'several')
            gaps.append(dict(id=r['id'],name=r['name'],scope=section,
                             target=ROOT+t,consumer=ROOT+r['consumer'],operation=r['inference']))
            assert not raw['comparison_targets'] and not raw['whole_targets']
    print('Passages without prior note overlap',Counter(x['scope'] for x in gaps))
    write(out,'blind-gaps44',gaps)
    assert len(gaps)==31
    graph,*_=load_graph(db,db.execute('select count(*) from k').fetchone()[0])
    checks=[]
    def flag(x,y):
        return int(graph[x,y])
    # Check the field projections and the explicit caller where the two arms meet.
    fields=[(145496,145416,2),(145496,145463,2),(145496,142110,3),(145497,145496,2),
            (245508,145497,2),(245508,237846,2)]
    assert all(flag(c,t)==bits for c,t,bits in fields)
    assert not flag(237846,145416) and not flag(145463,142110)
    assert db.execute('select count(*) from k where id in (145496,145416,145463,142110,145497,245508,237846) and thm_mask=31').fetchone()[0]==7
    names={i:n for i,n in db.execute('select id,name from k where id in (145496,145416,145463,142110,145497,245508,237846)').fetchall()}
    write(out,'binding44',[dict(caller=c,target=t,bits=b,caller_name=names[c],target_name=names[t]) for c,t,b in fields])
    for i,r in enumerate(records,1):
        assert r['id']==f'B44-{i:03d}' and all(r.values())
        x,y=unique.get(r['target']),unique.get(r['consumer'])
        status='ambiguous'
        route=[]
        vias=[]
        if x is not None and y is not None:
            if x==y:
                status='same declaration'
                route=[x]
            else:
                if graph[y,x]:
                    route=[y,x]
                else:
                    pred=breadth_first_order(graph,y,directed=True)[1]
                    if pred[x]>=0:
                        route=[x]
                        while route[-1]!=y:
                            route.append(int(pred[route[-1]]))
                        route.reverse()
                if route:
                    vias=[int(graph[src,dst]) for src,dst in zip(route,route[1:])]
                    status=('direct value' if vias[0]&2 else 'direct other') if len(vias)==1 else 'indirect'
                else:
                    status='no forward reference'
        edges=[(b[0],a[0],flag(b[0],a[0])) for b in located[r['consumer']] for a in located[r['target']]
               if b[0]!=a[0] and flag(b[0],a[0])]
        if status=='ambiguous':
            if not located[r['target']] or not located[r['consumer']]:
                status='outside export paths'
            else:
                status='multiple with direct edge' if edges else 'multiple without direct edge'
        checks.append(dict(candidates=' '.join(f'{c}/{t}/{bits}' for c,t,bits in edges),id=r['id'],target=x if x is not None else '',consumer=y if y is not None else '',
                           relation=status,consumer_to_target=' '.join(map(str,route)),bits=' '.join(map(str,vias))))
    write(out,'blind-paths44',checks)
    print('Relations',Counter(r['relation'] for r in checks))
    assert [r['id'] for r in checks if r['relation']=='no forward reference']==['B44-085','B44-122']
    print('Flags',Counter(r['bits'] for r in checks if r['relation'].startswith('direct')))
    print('Missing',[(a['id'],b['name']) for a,b in zip(checks,records) if a['relation']=='no forward reference'])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
