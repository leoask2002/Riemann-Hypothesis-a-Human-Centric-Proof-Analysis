"""Extend the frozen crosswalk. Keep lead, publication and authorship separate."""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
import runpy,sys

HERE=Path(__file__).resolve().parent
s=runpy.run_path(str(HERE/'sources35.py'))
R,read,save,link,scenarios=(s[k] for k in ('R','read','save','link','scenarios'))


def run(out):
    main=read(out/'status36.csv')
    loc=read(out/'local36.csv')
    pop={r['id']:r['population'] for r in main}
    pop.update({r['body']:'local' for r in loc})
    urls={r['id']:r['whole_urls_36'].split() for r in main}
    urls.update({r['body']:[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W'] for r in loc})
    old=list(s['records'](R))
    assert len(old)==194 and [{k:str(v) for k,v in r.items()} for r in old]==read(R/'whole35.csv')
    by={(r['id'],r['application']):r for r in old}
    for table in runpy.run_path(str(HERE/'status36.py'))['tables']:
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
    leads={(r['id'],r['application']):r for r in read(out/'dating36.csv')}
    anchors={(r['id'],r['application']):r for r in read(out/'anchors36.csv')}
    clusters=defaultdict(list)
    for a in read(out/'uses36.csv'):
        clusters[a['id']].append(a)
    rows=[]
    for k,us in urls.items():
        for j,u in enumerate(us,1):
            r=by.pop((k,u))
            assert r['slot']==j
            if not r['date']:
                d=leads.pop((k,u))
                assert r['date_or_lead']==d['lead_35']
                r.update(date_or_lead=d['lead_36'],lead_basis=d['status'] if d['status']!='retained' else r['lead_basis'])
            if not r['consumer']:
                a=anchors.pop((k,u))
                assert a['slot']==str(j)
                if a['status']=='project pair':
                    r.update(target=a['target'],consumer=a['consumer'])
                if a['status']=='structural only':
                    assert clusters[k]
                    for col in ('target','consumer'):
                        r[col]=' '.join(p[col] for p in clusters[k])
                    assert (r['target'],r['consumer'])==(a['target'],a['nearest'])
            if k=='C04' and j==1:
                assert u=='https://stacks.math.columbia.edu/tag/01KA' and not r['date']
                [a]=[e for e in s['s']['uses']('cluster36') if e['id']==k]
                assert (a['target'],a['consumer'])==(r['target'],r['consumer'])
                r.update(date='2025-08-26',date_or_lead='2025-08-26',lead_basis='pinned section',
                         basis='Stacks snapshot, 01J8 within 01KA, applied in 01KE. See cluster36.md.',
                         locator='Stacks Project, 01J8 to 01KE · https://github.com/stacks/stacks-project/blob/b2a696dee36ce361fd0b251be1130f7079253c2c/schemes.tex#L3868-L3885',
                         target=a['target'],consumer=a['consumer'])
            rows.append(r)
    assert not by and not leads and not anchors
    assert sum(not r['consumer'] for r in rows)==69
    print('Uncapped',Counter(r['population'] for r in rows))
    for x in ('date','date_or_lead','consumer','target'):
        print('No',x,Counter(r['population'] for r in rows if not r[x]))
    assert len(rows)==201 and all(r['target'] and r['locator'] and r['preserved'] and r['missing'] for r in rows)
    print('Date status',Counter(r['lead_basis'] for r in rows))
    save(out/'whole36.csv',rows)
    summary=list(scenarios(rows))
    assert len(summary)==20 and len({r['resource'] for r in rows})==183
    save(out/'sensitivity36.csv',summary)
    for r in summary:
        print(*[v for k,v in r.items() if k!='largest_losses_at'])
    tests=[]
    for pop,size in [('operation',65),('junction',34),('wider',197),('local',35)]:
        base=[r for r in rows if r['population']==pop]
        for test,allowed in [
            ('register',lambda r:True),
            ('hold_implicit_242301',lambda r:r['id']!='242301'),
            ('hold_new_scope_choices',lambda r:r['origin'] not in ('cluster36-uses.csv#L3','cluster36-uses.csv#L4',
                'cluster36-uses.csv#L5','lift36-uses.csv#L2','lift36-uses.csv#L3')),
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
    save(out/'holds36.csv',tests)
    paired={r['id']:r for r in read(HERE/'relations35.csv')+read(HERE/'relations36.csv')}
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
    assert len(paired)==39 and len(compare)==41
    save(out/'pairs36.csv',compare)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
