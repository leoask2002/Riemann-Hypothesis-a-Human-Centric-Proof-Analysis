"""Grade separate applications and expose the sensitivity to shared proofs and specialization."""
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
from pins49 import TABLES,HERE
from single32 import read,save


# Distinct source addresses may still use the same proof. These are manual judgments.
SHARED={
    'F05':'Two uses of the same contraction transitivity lemma.',
    'K05':'Both transports of an inverse product depend on Matrix.map_mul.',
    'T01':'The weak rank function is projected from the same rank-function witness.',
    'T02':'The same bounded-index map is used for recovery and reflection.',
    'T07':'Two clients of the same pairing lemma.'
}
REASONS={
    'F06':'Two quadratic applications use an inert prime. Shared arithmetic input alone does not determine textual dependence.',
    'F07':'A formal action and an inverse-character calculation. Different implementations do not settle dependence.',
    'F15':'Two determinant applications use the modular representation formula. Check dependence on that common input.',
    'F17':'Additive and multiplicative cancellation have a file-header author in common.',
    'K03':'CRT reconstruction and interpolation both isolate a summand and have overlapping header authors.',
    'K04':'Witt components and ideal stability are distinct power calculations within one library.',
    'T03':'Different routines in the same Hecke project. Common sign conventions and project credit do not settle dependence.'
}


def group(r):
    key=r['id']
    if key in SHARED:
        return key
    if key=='F17' and r['ref'].startswith('characters48'):
        return 'F17-multiplicative'
    return r['ref']


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    entries=[]
    for table in TABLES:
        name=table+'-uses.csv'
        with (HERE/name).open(newline='') as f:
            reader=csv.DictReader(f)
            for line,r in enumerate(reader,2):
                assert all(r.values()) and r['independent']=='unverified' and reader.line_num==line
                entries.append(dict(ref=f'{name}#L{line}',**r))
    previous=[r for r in read('crosswalk48') if r['ref'].startswith('characters48')]
    assert len(previous)==5 and all(r in entries for r in previous)
    new=[r for r in entries if r not in previous]
    assert len(new)==47 and Counter(r['assessment'] for r in new)=={'W':26,'C':16,'U':5}
    assert len({(r['id'],r['application']) for r in entries})==len(entries)
    focus=read('focus48')
    prior={r['key']:r for r in focus}
    assert len(prior)==len(focus)==25 and set(prior)=={r['id'] for r in entries}
    order=sorted(entries,key=lambda r:(r['id'],r not in previous))
    save(out,'crosswalk49',' '.join(order[0]),[list(r.values()) for r in order])
    save(out,'changes49','source id operation grade application',[
        [r['ref'],r['id'],prior[r['id']]['operation'],r['assessment'],r['application']]
        for r in new])
    routes={r['id']:r for r in csv.DictReader((out/'routes49.csv').open())}
    assert len(routes)==25 and len({r['owner'] for r in routes.values()})==13
    assert Counter(r['reference'] for r in routes.values())=={'value':24,'type':1}
    pairs=[]
    revised=[]
    for key,before in prior.items():
        tests=[r for r in order if r['id']==key]
        route=routes[key]
        assert all(r['target']==before['target']==route['target'] and
                   r['consumer']==route['consumer'] for r in tests)
        assert route['owner']==before['body'] and route['mask']=='31'
        full=[r for r in tests if r['assessment']=='W']
        n=len(full)
        assert int(before['count'])==sum(r in previous for r in full)
        for a,b in combinations(full,2):
            shared=group(a)==group(b)
            if shared:
                reason=SHARED[key] if key!='F17' else 'Both multiplicative applications call the same cancellation lemma.'
            else:
                reason=REASONS[key]
            pairs.append([key,a['ref'],b['ref'],a['application'],b['application'],
                          int(a['step']==b['step']),int(shared),reason,'no' if shared else 'unverified'])
        revised.append(dict(key=key,label=route['label'],body=route['owner'],target=route['target'],
                            operation=before['operation'],initial_pointer=before['consumer'],
                            consumer=route['consumer'],reference=route['reference'],
                            count48=before['count'],count=n,first_gap=int(n==0),second_gap=int(n<2),
                            distinct_groups=len({group(r) for r in full}),independent_gap=1,
                            grades=' '.join(r['assessment'] for r in tests),
                            references=' '.join(r['ref'] for r in tests)))
    assert len(pairs)==16 and sum(r[-1]=='no' for r in pairs)==6
    save(out,'pairs49','id left_ref right_ref left right same_step shared_proof relation independent',pairs)
    save(out,'focus49',' '.join(revised[0]),[list(r.values()) for r in revised])
    assert sum(r['count'] for r in revised)==31
    assert sum(r['first_gap'] for r in revised)==8 and sum(r['second_gap'] for r in revised)==13
    assert sum(int(r['first_gap']) for r in focus)==22 and sum(int(r['second_gap']) for r in focus)==23
    base=[r for r in read('gaps48') if r['population']!='four-file reading']
    reg=read('register44')
    for label,items in [('operation',reg),('junction',reg),('wider',reg),('local',read('local48')),
                        ('additional',read('extra44')),('new target spans',read('pilot45'))]:
        rows=[r for r in items if items is not reg or r['population']==label]
        s=next(r for r in base if r['population']==label)
        f=sum(int(r['first_gap']) for r in rows)
        g=sum(int(r['second_gap']) for r in rows)
        assert list(s.values())[2:]==list(map(str,[len(rows),f,g-f,len(rows)-g,g]))
    def row(label,counts):
        n=len(counts)
        f=counts.count(0)
        one=counts.count(1)
        base.append(dict(population='four-file reading',scope=label,denominator=n,need_first=f,
                         one=one,two_or_more=n-f-one,need_second=f+one))
    row('25 comparison candidates',[r['count'] for r in revised])
    row('collapse common proof',[r['distinct_groups'] for r in revised])
    row('one per repository or article',[len({a['step'].split('#')[0] if '/sources/' in a['step']
          else a['step'].split('/blob/')[0] for a in entries if a['assessment']=='W' and a['id']==k})
          for k in prior])
    routine={'T01','T02','T05'}
    spec={'F06','F18','F19','K01'}
    # Keep all rows in every sensitivity. Withhold application credit only.
    for label,held in [('hold routine construction',routine),('hold four specializations',spec),
                        ('also hold partial place data and selector support',spec|{'F05','K02'}),
                        ('hold all nine',spec|routine|{'F05','K02'})]:
        row(label,[0 if r['key'] in held else r['count'] for r in revised])
    save(out,'gaps49',' '.join(base[0]),[list(r.values()) for r in base])
    todo=read('pending48')
    assert len(todo)==499 and sum(int(r['open_pairs']) for r in todo)==2149
    assert sum(len(r['missing_inputs'].split()) for r in todo)==1542
    print('Need first',*[r['key'] for r in revised if r['first_gap']])
    print('One only',*[r['key'] for r in revised if r['count']==1])
    print('Shared proof pairs',sum(r[-1]=='no' for r in pairs),'of',len(pairs))
    print('New comparisons',len(new),'on',len({r['id'] for r in new}),'candidates')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
