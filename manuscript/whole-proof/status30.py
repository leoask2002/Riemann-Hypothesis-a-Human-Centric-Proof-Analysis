"""Recompute the Review 30 wider allocation and retain all earlier columns."""
import runpy
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
old=runpy.run_path(str(HERE/'scope-status.py'))
prev=runpy.run_path(str(HERE/"status29.py"))
read, save, uses=(old[k] for k in ('read','save','uses'))


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory() as tmp:
        prev['run'](Path(tmp))
        for file in ('status29.csv','optima29.csv'):
            assert (Path(tmp)/file).read_bytes()==(HERE/'receipts'/file).read_bytes()
        rows=read(Path(tmp)/'status29.csv')
        prior=read(Path(tmp)/'optima29.csv')
        passages,extras=old['baseline'](read(HERE/'receipts/grid-status.csv'))
        main=old['wider'](passages,uses('applications26'),extras,Path(tmp))
    for r in uses('applications27')+uses('applications28')+uses('applications29'):
        if r['assessment']!='U' and r['id'] in main:
            main[r['id']].append((r['application'],r['assessment']))
    fresh=uses('applications30')
    assert [(r['id'],r['assessment']) for r in fresh] == list(zip(
        'V19 V19 V19 V19 A03 A19 J06 A18 G13'.split(),'WWUUCCCWC'))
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
    options('30',{(179,101):4096,(178,102):4096})
    options('30 plus three local comparisons',{(179,102):8192,(178,103):8192},local=True)
    options('30 plus A24 lead',{(179,102):4096},['A24'])
    options('30 plus 16 leads except A24',{(179,101):9216,(178,102):9216},sorted(set(extras)-{'A24'}))
    options('30 plus 17 leads',{(179,102):9216},sorted(extras))
    options('30 plus 17 leads and three local comparisons',{(179,103):18432},sorted(extras),True)
    for r in rows:
        k=r['id']
        for col in ('grade','whole_count','missing_whole','missing_two_whole','whole_urls'):
            r[col+'_30']=r[col+'_29']
        r['comparisons_30']=' '.join('applications30-uses.csv#L'+str(i)
            for i,u in enumerate(fresh,2) if u['id']==k)
        if k=='A18':
            assert r['whole_count_29']=='1' and fresh[7]['application'] not in r['whole_urls_29']
            r.update(whole_count_30='2',missing_two_whole_30='0',whole_urls_30=r['whole_urls_29']+' '+fresh[7]['application'])
        if k in main:
            urls=[u for u,g in main[k] if g=='W']
            assert len(urls)==len(set(urls))<=2
            if k=='V19':
                assert r['grade_29']=='C' and r['whole_count_29']=='0'
                r.update(grade_30='W',whole_count_30=str(len(urls)),missing_whole_30='0',
                         missing_two_whole_30=str(int(len(urls)<2)),whole_urls_30=' '.join(urls))
            assert urls==r['whole_urls_30'].split()
    for pop,n,a,b in [('operation',65,31,51),('wider',197,87,188),('junction',34,32,33)]:
        group=[r for r in rows if r['population']==pop]
        assert len(group)==n and sum(int(r['missing_whole_30']) for r in group)==a
        assert sum(int(r['missing_two_whole_30']) for r in group)==b
        print(pop,n,a,b,Counter(r['grade_30'] for r in group))
    for r in rows:
        r['without_1512_30']=''
        if r['population']=='operation':
            urls=r['whole_urls_30'].split()
            assert len(set(urls))==len(urls)==int(r['whole_count_30'])
            r['without_1512_30']=len(set(urls)-{old['DISPUTED']})
    assert Counter(r['without_1512_30'] for r in rows if r['population']=='operation')=={0:32,1:20,2:13}
    save(out/'status30.csv',rows)
    save(out/'optima30.csv',prior+plans)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
