"""Recompute the Review 32 wider allocation and retain all earlier columns."""
import runpy
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
old=runpy.run_path(str(HERE/'scope-status.py'))
prev=runpy.run_path(str(HERE/"status31.py"))
read, save, uses=(old[k] for k in ('read','save','uses'))


def local(out,fresh):
    bodies=read(HERE/'receipts'/'body32.csv')
    notes=read(HERE/'receipts'/'targets32.csv')
    candidates={t['body']:t for t in notes if t['scope']!='relay'}
    assert len(candidates)==35
    evidence={k:[] for k in candidates}
    for r in fresh[3:5]+uses('body32'):
        [k]=[b['body'] for b in bodies if (b['target'],b['application'])==(r['target'],r['consumer'])]
        assert k==('203032' if r['id']=='J20' else r['id'])
        evidence[k].append(r)
    rows=[]
    for k,t in candidates.items():
        comparisons=evidence[k]
        items=[b for b in bodies if b['body']==k]
        whole=[r for r in comparisons if r['assessment']=='W']
        literal=[r for r in whole if 'sagemath/sage' in r['step']]
        assert len(whole)==len({r['application'] for r in whole})
        rows.append(dict(body=k,scope=t['scope'],target=items[0]['target'],
                         consumers=' '.join(b['application'] for b in items),
                         grades=' '.join(r['assessment'] for r in comparisons),
                         sources=' '.join(r['application'] for r in comparisons),
                         first_gap=int(not whole),second_gap=int(len(whole)<2),
                         strict_first_gap=int(not literal),strict_second_gap=int(len(literal)<2)))
    assert Counter(r['grades'] for r in rows)=={'':32,'W W':1,'C U':1,'C':1}
    totals=[sum(r[k] for r in rows) for k in ['first_gap','second_gap','strict_first_gap','strict_second_gap']]
    assert totals==[34,34,34,35]
    save(out/'local32.csv',rows)
    print('Local body gaps and stricter alternative',totals)


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory() as tmp:
        prev['run'](Path(tmp))
        for file in ('status31.csv',):
            assert (Path(tmp)/file).read_bytes()==(HERE/'receipts'/file).read_bytes()
        rows=read(Path(tmp)/'status31.csv')
        prior=read(HERE/'receipts'/'optima30.csv')
        passages,extras=old['baseline'](read(HERE/'receipts/grid-status.csv'))
        main=old['wider'](passages,uses('applications26'),extras,Path(tmp))
    for r in uses('applications27')+uses('applications28')+uses('applications29')+uses('applications30')+uses('applications31'):
        if r['assessment']!='U' and r['id'] in main:
            main[r['id']].append((r['application'],r['assessment']))
    fresh=uses('applications32')
    assert [(r['id'],r['assessment']) for r in fresh] == list(zip(
        'V03 V03 J18 J20 J20 G31 G31 G31 J14 A07 A07'.split(),'WWCCUTCTCCC'))
    assert all(r['independent']=='unverified' for r in fresh)
    for r in fresh:
        if r['assessment']=='U':
            continue
        if r['id'] in main:
            assert not any(u==r['application'] for grp in main.values() for u,g in grp)
            if r['assessment']=='W':
                assert sum(g=='W' for u,g in main[r['id']]) < 2
            main[r['id']].append((r['application'],r['assessment']))
    plans=[]
    def options(label, expected, leads=(), local=False):
        slots={k:list(group) for k,group in main.items()}
        for k in leads:
            slots[k].append((extras[k],''))
        if local:
            for r in uses('applied'):
                if r['id'] in slots:
                    slots[r['id']].append((r['application'],r['assessment']))
        total,front=old['ENUM']['all_plans'](slots)
        old['check_front'](slots,front)
        print(label,total,front)
        assert expected==front
        counts=Counter(sum(g=='W' for u,g in v) for v in slots.values())
        for (a,b),n in sorted(front.items(),reverse=True):
            plans.append(dict(pool=label,rows=len(slots),options=sum(map(len,slots.values())),
                one_or_more_W=len(slots)-counts[0],two_W=counts[2],full_assignments=total,
                distinct_graded=a,distinct_whole=b,optimal_assignments=n))
    options('32',{(180,102):8192,(179,103):8192})
    options('32 plus three local comparisons',{(180,103):16384,(179,104):16384},local=True)
    options('32 plus A24 lead',{(180,103):8192},['A24'])
    options('32 plus 16 leads except A24',{(180,102):18432,(179,103):18432},sorted(set(extras)-{'A24'}))
    options('32 plus 17 leads',{(180,103):18432},sorted(extras))
    options('32 plus 17 leads and three local comparisons',{(180,104):36864},sorted(extras),True)
    for r in rows:
        k=r['id']
        for col in ('grade','whole_count','missing_whole','missing_two_whole','whole_urls'):
            r[col+'_32']=r[col+'_31']
        r['comparisons_32']=' '.join('applications32-uses.csv#L'+str(i)
            for i,u in enumerate(fresh,2) if u['id']==k)
        if k in main:
            urls=[u for u,g in main[k] if g=='W']
            assert len(urls)==len(set(urls))<=2
            if k=='V03':
                assert r['grade_31']=='C' and r['whole_count_31']=='0'
                r.update(grade_32='W',whole_count_32=str(len(urls)),missing_whole_32='0',
                         missing_two_whole_32=str(int(len(urls)<2)),whole_urls_32=' '.join(urls))
            assert urls==r['whole_urls_32'].split()
    for pop,n,a,b in [('operation',65,31,51),('wider',197,86,187),('junction',34,32,33)]:
        group=[r for r in rows if r['population']==pop]
        assert len(group)==n and sum(int(r['missing_whole_32']) for r in group)==a
        assert sum(int(r['missing_two_whole_32']) for r in group)==b
        print(pop,n,a,b,Counter(r['grade_32'] for r in group))
    for r in rows:
        r['without_1512_32']=''
        if r['population']=='operation':
            urls=r['whole_urls_32'].split()
            assert len(set(urls))==len(urls)==int(r['whole_count_32'])
            r['without_1512_32']=len(set(urls)-{old['DISPUTED']})
    assert Counter(r['without_1512_32'] for r in rows if r['population']=='operation')=={0:32,1:20,2:13}
    local(out,fresh)
    save(out/'status32.csv',rows)
    save(out/'optima32.csv',prior+plans)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
