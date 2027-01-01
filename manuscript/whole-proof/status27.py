"""Recompute the Review 27 wider allocation and retain all earlier columns."""
import runpy
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
old=runpy.run_path(str(HERE/'scope-status.py'))
read, save, uses=(old[k] for k in ('read','save','uses'))


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory() as tmp:
        old['run'](Path(tmp))
        for file in ('scope-status.csv','scope-optima.csv'):
            assert (Path(tmp)/file).read_bytes()==(HERE/'receipts'/file).read_bytes()
        rows=read(Path(tmp)/'scope-status.csv')
        prior=read(Path(tmp)/'scope-optima.csv')
        passages,extras=old['baseline'](read(HERE/'receipts/grid-status.csv'))
        main=old['wider'](passages,uses('applications26'),extras,Path(tmp))
    fresh=uses('applications27')
    assert [(r['id'],r['assessment']) for r in fresh] == list(zip(
        'G31 G08 G08 R07 R08 A03 D28 D34 D28 D34'.split(),'TCCCCCWWWC'))
    assert all(r['independent']=='unverified' for r in fresh)
    for r in fresh:
        if r['id'] in main:
            assert not any(u==r['application'] for grp in main.values() for u,g in grp)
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
    options('27',{(178,94):512,(177,95):512})
    options('27 plus three local comparisons',{(178,95):1024,(177,96):1024},local=True)
    options('27 plus A24 lead',{(178,95):512},['A24'])
    options('27 plus 16 leads except A24',{(178,94):1152,(177,95):1152},sorted(set(extras)-{'A24'}))
    options('27 plus 17 leads',{(178,95):1152},sorted(extras))
    options('27 plus 17 leads and three local comparisons',{(178,96):2304},sorted(extras),True)
    for r in rows:
        k=r['id']
        for col in ('grade','whole_count','missing_whole','missing_two_whole','whole_urls'):
            r[col+'_27']=r[col+'_26']
        r['comparisons_27']=' '.join('applications27-uses.csv#L'+str(i)
            for i,u in enumerate(fresh,2) if u['id']==k)
        if k in main:
            urls=[u for u,g in main[k] if g=='W']
            assert len(urls)==len(set(urls))<=2
            if k in ('D28','D34'):
                assert r['grade_26']=='C' and r['whole_count_26']=='0'
                r.update(grade_27='W',whole_count_27=str(len(urls)),missing_whole_27='0',
                         missing_two_whole_27=str(int(len(urls)<2)),whole_urls_27=' '.join(urls))
            assert urls==r['whole_urls_27'].split()
    for pop,n,a,b in [('operation',65,31,52),('wider',197,94,193),('junction',34,32,33)]:
        group=[r for r in rows if r['population']==pop]
        assert len(group)==n and sum(int(r['missing_whole_27']) for r in group)==a
        assert sum(int(r['missing_two_whole_27']) for r in group)==b
        print(pop,n,a,b,Counter(r['grade_27'] for r in group))
    save(out/'status27.csv',rows)
    save(out/'optima27.csv',prior+plans)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
