"""Recompute the Review 29 wider allocation and retain all earlier columns."""
import runpy
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
old=runpy.run_path(str(HERE/'scope-status.py'))
prev=runpy.run_path(str(HERE/"status28.py"))
read, save, uses=(old[k] for k in ('read','save','uses'))


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory() as tmp:
        prev['run'](Path(tmp))
        for file in ('status28.csv','optima28.csv'):
            assert (Path(tmp)/file).read_bytes()==(HERE/'receipts'/file).read_bytes()
        rows=read(Path(tmp)/'status28.csv')
        prior=read(Path(tmp)/'optima28.csv')
        passages,extras=old['baseline'](read(HERE/'receipts/grid-status.csv'))
        main=old['wider'](passages,uses('applications26'),extras,Path(tmp))
    for r in uses('applications27')+uses('applications28'):
        if r['assessment']!='U' and r['id'] in main:
            main[r['id']].append((r['application'],r['assessment']))
    fresh=uses('applications29')
    assert [(r['id'],r['assessment']) for r in fresh] == list(zip(
        'G25 G31 M13 M13 D51 D51 D51 D54 D54 D54 V15 V15 V15'.split(),'CCWUWWUWWCWWC'))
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
    options('29',{(178,100):4096,(177,101):4096})
    options('29 plus three local comparisons',{(178,101):8192,(177,102):8192},local=True)
    options('29 plus A24 lead',{(178,101):4096},['A24'])
    options('29 plus 16 leads except A24',{(178,100):9216,(177,101):9216},sorted(set(extras)-{'A24'}))
    options('29 plus 17 leads',{(178,101):9216},sorted(extras))
    options('29 plus 17 leads and three local comparisons',{(178,102):18432},sorted(extras),True)
    saved=main['M13'][:]
    main['M13'].append((fresh[3]['application'],'W'))
    options('29 if second M13 admitted',{(178,100):8192,(177,101):8192})
    main['M13']=saved
    for r in rows:
        k=r['id']
        for col in ('grade','whole_count','missing_whole','missing_two_whole','whole_urls'):
            r[col+'_29']=r[col+'_28']
        r['comparisons_29']=' '.join('applications29-uses.csv#L'+str(i)
            for i,u in enumerate(fresh,2) if u['id']==k)
        if k in main:
            urls=[u for u,g in main[k] if g=='W']
            assert len(urls)==len(set(urls))<=2
            if k in ('D51','D54','M13','V15'):
                assert r['grade_28']=='C' and r['whole_count_28']=='0'
                r.update(grade_29='W',whole_count_29=str(len(urls)),missing_whole_29='0',
                         missing_two_whole_29=str(int(len(urls)<2)),whole_urls_29=' '.join(urls))
            assert urls==r['whole_urls_29'].split()
    for pop,n,a,b in [('operation',65,31,52),('wider',197,88,189),('junction',34,32,33)]:
        group=[r for r in rows if r['population']==pop]
        assert len(group)==n and sum(int(r['missing_whole_29']) for r in group)==a
        assert sum(int(r['missing_two_whole_29']) for r in group)==b
        print(pop,n,a,b,Counter(r['grade_29'] for r in group))
    save(out/'status29.csv',rows)
    save(out/'optima29.csv',prior+plans)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
