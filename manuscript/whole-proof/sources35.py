"""Reconcile the recorded whole uses. Source identity is a stress test of access."""
from collections import defaultdict,Counter
from itertools import combinations
from pathlib import Path
from urllib.parse import unquote
import re,runpy,sys
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
s=runpy.run_path(str(HERE/'status35.py'))
R,read,save=(s[k] for k in ('R','read','save'))
TABLES=('second antecedents-eighteen additional j26-second end-combined transfers-sixteen '
        'applications26 applications27 applications28 applications29 applications30 applications31 '
        'applications32 body32 places33 character33 local34 costs34 scales34 field35 arith35').split()


def link(u):
    f=unquote(u.split('#')[0])
    if f.startswith('https://arxiv.org/'):
        f='arxiv:'+re.sub(r'v[0-9]+$','',re.sub(r'\.pdf$','',f.split('/',4)[4]))
    gh=re.fullmatch(r'https://github.com/([^/]+/[^/]+)/blob/([a-f0-9]{40})/(.+)',f)
    if gh:
        repo,rev,path=gh.groups()
        return repo+'/'+path,repo
    return f,f


def records(out):
    with TemporaryDirectory() as tmp:
        runpy.run_path(str(HERE/'history.py'))['main'](Path(tmp))
        prior=read(Path(tmp)/'history-passages.csv')
        detail={r['id']:r for r in read(Path(tmp)/'history.csv')}
    main=read(out/'status35.csv')
    loc=read(out/'local35.csv')
    pop={r['id']:r['population'] for r in main}
    pop.update({r['body']:'local' for r in loc})
    urls={r['id']:r['whole_urls_35'].split() for r in main}
    urls.update({r['body']:[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W'] for r in loc})
    src=defaultdict(list)
    for n,r in enumerate(prior,2):
        k,u=r['id'],r['url']
        if r['grade']!='W' or r['pool'] not in ('fixed','augmentation','wider-selected'):
            continue
        meta=detail[k]
        src[k,u].append(dict(origin='history-passages.csv#L'+str(n),pool=r['pool'],
              target=meta['target'] or meta['catalogue_span'],consumer=meta['consumer_or_right_anchor'],
              date=r['date_as_recorded'],basis=r['date_basis'],locator=r['locator'],
              preserved=r['preserved_or_proposed'],missing=r['limitation']))
    for table in TABLES:
        for n,r in enumerate(s['uses'](table),2):
            if r.get('assessment',r.get('grade'))!='W':
                continue
            u=r.get('application',r.get('applied_at'))
            for k in r['id'].split():
                src[k,u].append(dict(origin=table+'-uses.csv#L'+str(n),pool='application',
                    target=r['target'],consumer=r.get('consumer',r.get('consumer_or_anchor')),
                    date=r['date'],basis=r['provenance'],locator=r['authors']+' · '+r['theorem'],
                    preserved=r['preserved'],missing=r['missing']))
    byfile=defaultdict(set)
    for k,entries in urls.items():
        for u in entries:
            for a in src[k,u]:
                if a['date']:
                    byfile[link(u)[0]].add(a['date'])
    for k,entries in urls.items():
        for j,u in enumerate(entries,1):
            assert len(src[k,u])==1,(k,u,len(src[k,u]))
            f,repo=link(u)
            a=src[k,u][0]
            date=a['date']
            month=re.match(r'^arxiv:(?:[^/]+/)?([0-9]{2})(0[1-9]|1[0-2])',f)
            hint=''
            if not date and month:
                y,m=month.groups()
                hint=('19' if int(y)>=91 else '20')+y+'-'+m
            value,why=date,'recorded' if date else 'unresolved'
            if not date:
                year=re.search(r'\b(?:19|20)\d\d\b',a['locator'])
                post=re.search(r'wordpress\.com/(\d{4})/(\d{2})/(\d{2})/',u)
                if len(byfile[f])==1:
                    value,why=next(iter(byfile[f])),'same resource in another row'
                elif hint:
                    value,why=hint,'initial arXiv ID only'
                elif year and k!='V06':
                    value,why=year.group(),'year in locator'
                elif post:
                    value,why='-'.join(post.groups()),'post URL'
            yield dict(population=pop[k],id=k,slot=j,application=u,resource=f,repository_or_resource=repo,
                       **a,date_or_lead=value,lead_basis=why,independence='unverified')


def matching(edges):
    # A source can serve one slot in this deliberate no-reuse test.
    right={}
    def add(k,seen):
        for u in sorted(edges[k]):
            if u in seen:
                continue
            seen.add(u)
            if u not in right or add(right[u],seen):
                right[u]=k
                return True
        return False
    for k in sorted(edges):
        add(k,set())
    # Alternating reachability gives a vertex cover of equal size (an upper bound).
    left=set(edges)-set(right.values())
    stack=list(left)
    while stack:
        k=stack.pop()
        for u in edges[k]:
            if right[u] not in left:
                left.add(right[u])
                stack.append(right[u])
    nbr={u for k in left for u in edges[k]}
    assert len(edges)-len(left)+len(nbr)==len(right)
    assert all(k not in left or edges[k]<=nbr for k in edges)
    assert len(right)==len(set(right.values())) and all(u in edges[k] for u,k in right.items())
    return right,left,nbr


def cover(edges):
    # Exact minimum number of resources needed to revisit at least one W per covered row.
    if not edges:
        return set()
    forced={next(iter(us)) for us in edges.values() if len(us)==1}
    left={k:us for k,us in edges.items() if us.isdisjoint(forced)}
    if not left:
        return forced
    reuse=Counter(u for us in left.values() for u in us)
    if max(reuse.values())==1:
        return forced|{min(us) for us in left.values()}
    branch=max(left.values(),key=lambda us:sum(reuse[u] for u in us))
    def trial(u):
        return forced|{u}|cover({k:us for k,us in left.items() if u not in us})
    return min(map(trial,sorted(branch)),key=len)


def scenarios(rows):
    for group in ('operation','junction','wider','local','pooled'):
        for key in ('resource','repository_or_resource'):
            e=defaultdict(set)
            for r in rows:
                if group in ('pooled',r['population']):
                    e[r['id']].add(r[key])
            chosen=cover(e)
            assert all(us&chosen for us in e.values())
            available=set().union(*e.values())
            singletons=Counter(next(iter(us)) for us in e.values() if len(us)==1)
            for n in (1,2):
                slots={(k,i):us for k,us in e.items() for i in range(n)}
                right,left,nbr=matching(slots)
                yield dict(population=group,key=key,requested_per_row=n,covered_rows=len(e),
                        resources=len(available),minimum_revisit=len(chosen),
                        max_first_losses_one_withdrawal=max(singletons.values()),
                        largest_losses_at=' '.join(sorted(u for u,v in singletons.items() if v==max(singletons.values()))),
                        distinct_within_row=sum(min(n,len(us)) for us in e.values()),
                        no_reuse_max=len(right),cover_left=len(slots)-len(left),cover_right=len(nbr))


def run(out):
    rows=list(records(out))
    print('Uncapped',Counter(r['population'] for r in rows))
    for x in ('date','date_or_lead','consumer','target'):
        print('No',x,Counter(r['population'] for r in rows if not r[x]))
    assert len(rows)==194 and all(r['target'] and r['locator'] and r['preserved'] and r['missing'] for r in rows)
    print('Date status',Counter(r['lead_basis'] for r in rows))
    save(out/'whole35.csv',rows)
    summary=list(scenarios(rows))
    assert len(summary)==20 and len({r['resource'] for r in rows})==176
    save(out/'sensitivity35.csv',summary)
    for r in summary:
        print(*[v for k,v in r.items() if k!='largest_losses_at'])
    tests=[]
    for pop,size in [('operation',65),('junction',34),('wider',197),('local',35)]:
        base=[r for r in rows if r['population']==pop]
        for test,allowed in [
            ('register',lambda r:True),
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
    save(out/'holds35.csv',tests)
    paired={r['id']:r for r in read(HERE/'relations35.csv')}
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
    assert len(paired)==35 and len(compare)==37
    save(out/'pairs35.csv',compare)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
