"""Recompute the one-address-per-row trade-off, leaving quarantined leads separate."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy,sys

HERE=Path(__file__).resolve().parent
old=runpy.run_path(str(HERE/'scope-status.py'))
read, save, uses=(old[k] for k in ('read','save','uses'))


def run(out):
    with TemporaryDirectory() as tmp:
        passages,extras=old['baseline'](read(HERE/'receipts/grid-status.csv'))
        main=old['wider'](passages,uses('applications26'),extras,Path(tmp))
    for r in uses('applications27')+uses('applications28')+uses('applications29')+uses('applications30')+uses('applications31')+uses('applications32'):
        if r['assessment']!='U' and r['id'] in main:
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
        if expected:
            assert expected==front
        counts=Counter(sum(g=='W' for u,g in v) for v in slots.values())
        for (a,b),n in sorted(front.items(),reverse=True):
            plans.append(dict(pool=label,rows=len(slots),options=sum(map(len,slots.values())),
                one_or_more_W=len(slots)-counts[0],two_W=sum(n for t,n in counts.items() if t>=2),full_assignments=total,
                distinct_graded=a,distinct_whole=b,optimal_assignments=n))
    options('32',{(180,102):8192,(179,103):8192})
    for r in uses('cluster36'):
        assert r['assessment']=='W' and r['id'] in main
        assert not any(u==r['application'] for grp in main.values() for u,g in grp)
        main[r['id']].append((r['application'],'W'))
    options('36',{(180,103):65536,(179,104):65536})
    for r in uses('v37'):
        assert r['assessment']=='W' and r['id']=='V20'
        assert not any(u==r['application'] for grp in main.values() for u,g in grp)
        main[r['id']].append((r['application'],'W'))
    group={r['id']:r['whole_urls_37'].split() for r in read(out/'status37.csv') if r['population']=='wider'}
    assert group=={k:[u for u,g in v if g=='W'] for k,v in main.items()}
    options('37',{(181,104):131072,(180,105):131072})
    options('37 plus three local comparisons',None,local=True)
    options('37 plus A24 lead',None,['A24'])
    options('37 plus 17 leads',None,sorted(extras))
    options('37 plus 17 leads and three local comparisons',None,sorted(extras),True)
    save(out/'optima37.csv',plans)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
