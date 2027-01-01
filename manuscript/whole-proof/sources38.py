"""Extend the frozen crosswalk. Keep lead, publication and authorship separate."""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
import runpy,sys

HERE=Path(__file__).resolve().parent
s=runpy.run_path(str(HERE/'sources35.py'))
R,read,save,link,scenarios=(s[k] for k in ('R','read','save','link','scenarios'))


def run(out):
    main=read(out/'status38.csv')
    loc=read(out/'local38.csv')
    pop={r['id']:r['population'] for r in main}
    pop.update({r['body']:'local' for r in loc})
    urls={r['id']:r['whole_urls_38'].split() for r in main}
    urls.update({r['body']:[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W'] for r in loc})
    old=read(R/'whole37.csv')
    assert len(old)==207
    for a in old:
        a['slot']=int(a['slot'])
    by={(r['id'],r['application']):r for r in old}
    for table in runpy.run_path(str(HERE/'status38.py'))['tables']:
        for i,r in enumerate(s['s']['uses'](table),2):
            if r['assessment']!='W':
                continue
            k,u=r['id'],r['application']
            assert (k,u) not in by
            f,repo=link(u)
            by[k,u]=dict(population=pop[k],id=k,slot=urls[k].index(u)+1,application=u,resource=f,
                repository_or_resource=repo,origin=table+'-uses.csv#L'+str(i),pool='application',
                target=r['target'],consumer=r['consumer'],date=r['date'],basis=r['provenance'],
                locator=r['authors']+' · '+r['theorem'],preserved=r['preserved'],missing=r['missing'],
                date_or_lead=r['date'],lead_basis='recorded',independence='unverified')
    rows=[]
    for k,us in urls.items():
        for j,u in enumerate(us,1):
            r=by.pop((k,u))
            assert r['slot']==j
            rows.append(r)
    assert not by
    assert sum(not r['consumer'] for r in rows)==69
    print('Uncapped',Counter(r['population'] for r in rows))
    for x in ('date','date_or_lead','consumer','target'):
        print('No',x,Counter(r['population'] for r in rows if not r[x]))
    assert len(rows)==208 and all(r['target'] and r['locator'] and r['preserved'] and r['missing'] for r in rows)
    print('Date status',Counter(r['lead_basis'] for r in rows))
    save(out/'whole38.csv',rows)
    summary=list(scenarios(rows))
    assert len(summary)==20 and len({r['resource'] for r in rows})==190
    save(out/'sensitivity38.csv',summary)
    for r in summary:
        print(*[v for k,v in r.items() if k!='largest_losses_at'])
    tests=[]
    for pop,size in [('operation',65),('junction',34),('wider',197),('local',35)]:
        base=[r for r in rows if r['population']==pop]
        for test,allowed in [
            ('register',lambda r:True),
            ('hold_implicit_242301',lambda r:r['id']!='242301'),
            ('hold_relation_kernel',lambda r:r['id']!='1361224' or r['slot']==1),
            ('hold_wang',lambda r:r['id']!='1361220'),
            ('hold_prime_only',lambda r:r['id']!='1361225' or r['slot']==1),
            ('hold_teaching',lambda r:r['id']!='V20'),
            ('hold_all_three',lambda r:r['id'] not in ('1361220','V20') and
                         (r['id']!='1361225' or r['slot']==1)),
            ('nonblank_date',lambda r:bool(r['date'])),
            ('date_or_lead',lambda r:bool(r['date_or_lead'])),
            ('suspend_flags',lambda r:r['id'] not in ('H02','H13') and r['resource']!='arxiv:1512.03144'
             and not (r['id'] in ('G17','1361221','D41','D51','D54') and r['slot']==2)),
            ('nonblank_date_and_flags',lambda r:bool(r['date']) and r['id'] not in ('H02','H13')
             and r['resource']!='arxiv:1512.03144' and not (r['id'] in ('G17','1361221','D41','D51','D54') and r['slot']==2))
        ]:
            counts=Counter(r['id'] for r in base if allowed(r))
            tests.append(dict(population=pop,rule=test,size=size,records=sum(counts.values()),
                    need_first=size-len(counts),need_second=size-sum(v>=2 for v in counts.values())))
    local_gaps={r['rule']:(r['need_first'],r['need_second']) for r in tests if r['population']=='local'}
    assert local_gaps['hold_relation_kernel']==(20,24)
    assert local_gaps['hold_wang']==(21,23) and local_gaps['hold_prime_only']==(20,24)
    assert local_gaps['hold_all_three']==(21,24) and local_gaps['suspend_flags']==(20,24)
    save(out/'holds38.csv',tests)
    paired={r['id']:r for r in read(HERE/'relations35.csv')+read(HERE/'relations36.csv')+read(HERE/'relations37.csv')+read(HERE/'relations38.csv')}
    index=defaultdict(list)
    for r in rows:
        index[r['id']].append(r)
    assert paired.keys()=={k for k,items in index.items() if len(items)>=2}
    compare=[]
    for k,items in index.items():
        for a,b in combinations(items,2):
            assert a['application']!=b['application']
            compare.append(dict(population=a['population'],**paired[k],left=a['application'],right=b['application'],
                        same_path=int(a['resource']==b['resource']),
                        same_repository_or_resource=int(a['repository_or_resource']==b['repository_or_resource']),
                        independent='unverified'))
    print('Paired',len(paired),len(compare),Counter(r['relation'] for r in compare))
    assert len(paired)==42 and len(compare)==46
    save(out/'pairs38.csv',compare)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
