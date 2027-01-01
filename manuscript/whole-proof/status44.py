"""Rebuild comparative inventories without transferring counts between scopes."""
from collections import Counter
import csv,sys
from pathlib import Path
from pins44 import TABLES
from single32 import R,read,save


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    base=read('status38')
    alluses=read('whole43')
    items={r['body']:r for r in read('extra42')}
    cross=read('crosswalk42')
    changes=[]
    keys={r['id'] for r in base if r['population']=='wider'}
    assert (len(base),len(alluses),len(keys),len(items),len(cross))==(297,210,197,64,105)
    for table in TABLES:
        with (R.parent/(table+'-uses.csv')).open(newline='') as f:
            for line,r in enumerate(csv.DictReader(f),2):
                ref=f'{table}-uses.csv#L{line}'
                k=r['id']
                scope={'B44-143':'two-degree rescaling','G28':'wider denominator rule','C09':'wider minimal type',
                       '1145677':'additional balanced theta product',
                       'G31':'trace calculation' if r['assessment']=='C' else 'unsuccessful theta comparison'}.get(k)
                assert scope and r['independent']=='unverified'
                changes.append([ref,k,scope,r['assessment'],r['application']])
                if r['assessment']!='W':
                    continue
                if k=='B44-143':
                    assert r['target'].endswith('KeyOne.lean#L84-L99')
                    continue
                if k in keys:
                    assert not any(x['id']==k for x in alluses)
                    u=r['application']
                    alluses.append(dict(population='wider',id=k,slot='1',application=u,
                        resource=u.split('#')[0],repository_or_resource='/'.join(u.split('/')[3:5]),
                        origin=ref,pool=scope,target=r['target'],consumer=r['consumer'],date=r['date'],
                        basis=r['provenance'],locator=r['authors']+' · '+r['theorem'],
                        preserved=r['preserved'],missing=r['missing'],date_or_lead=r['date'],
                        lead_basis='recorded',independence='unverified'))
                else:
                    assert k=='1145677' and items[k]['whole']=='0'
                    a=items[k]
                    assert all(r[b]==a[b] for b in ('target','consumer'))
                    a['references']+=' '+ref
                    a['grades']+=' W'
                    a.update(whole='1',first_gap='0',second_gap='1')
                    cross.append(dict(ref=ref,**r))
    blind=read('blind-gaps44')
    assert len(blind)==31
    queue=[]
    for gap in blind:
        if gap['scope']=='off path':
            continue
        code=gap['id']
        evidence=[r for r in changes if r[1]==code]
        count=sum(r[3]=='W' for r in evidence)
        queue.append([code,gap['name'],gap['scope'],' '.join(r[0] for r in evidence),
                      count,int(count==0),int(count<2),1,1])
    assert len(queue)==21 and sum(r[4] for r in queue)==1
    save(out,'pilot44','id name ownership evidence count first_gap second_gap exact_target_gap independent_gap',queue)
    assert len(alluses)==len({(r['id'],r['application']) for r in alluses})==212
    assert len(cross)==106 and Counter(r['assessment'] for r in cross)=={'C':95,'W':11}
    assert sum(not x['consumer'] for x in alluses)==69
    save(out,'changes44','source id scope grade application',changes)
    for table,data in [('whole44',alluses),('extra44',list(items.values())),('crosswalk44',cross)]:
        assert all(list(r)==list(data[0]) for r in data)
        save(out,table,' '.join(data[0]),[list(r.values()) for r in data])
    status=[]
    for i,r in enumerate(base,2):
        pop,k=r['population'],r['id']
        found=[(j,x) for j,x in enumerate(alluses,2) if x['population']==pop and x['id']==k]
        n=len(found)
        assert n==int(r['whole_count_38'] or '0')+{'C02':2,'G28':1,'C09':1}.get(k,0)
        assert all(x['independence']=='unverified' for _,x in found)
        grade='W' if n else r['grade_38']
        entry=[grade,n,int(n==0),int(n<2),int(pop!='forwarding'),' '.join(str(j) for j,_ in found)]
        if pop=='forwarding':
            entry=['forwarding','','','','','']
        status.append([pop,k,r['title'],i,*entry])
    save(out,'register44','population id title status38_line grade count first_gap second_gap independent_gap whole44_lines',status)
    def distribution(ls):
        a,b,c=(sum(min(n,2)==j for n in ls) for j in range(3))
        return [len(ls),a,b,c,a+b]
    dates=[]
    for mode,drop in [('method',()),('hold C09',('C09',)),('hold new',('G28','C09')),
                      ('hold new and section uses',('G28','C09'))]:
        for name,col in [('register',None),('dated','date'),('including leads','date_or_lead')]:
            cnt=Counter(r['id'] for r in alluses if r['population']=='wider' and r['id'] not in drop
                        and (mode!='hold new and section uses' or r['pool']!='method after extensionality')
                        and (not col or r[col]))
            assert set(cnt)<=keys
            dates.append([mode,name,sum(cnt.values()),*distribution([cnt[k] for k in keys])])
    save(out,'wider44','rule dates records denominator need_first one two_or_more need_second',dates)
    for r in dates:
        print(*r)
    totals=[]
    for pop in ['operation','junction','wider']:
        totals.append([pop,'method',*distribution([r[5] for r in status if r[0]==pop])])
    for g in read('gaps43'):
        if g['population'] in ('local','direct meetings'):
            totals.append(list(g.values()))
    for rule,orbit,theta,tensor in [('method',1,1,2),('hold new theta',1,0,2),
        ('hold mixed',0,1,2),('hold both',0,0,2),('hold both and one tensor',0,0,1),
        ('hold both and both tensors',0,0,0)]:
        ls=[{'1199762':tensor,'1271979':orbit,'1145677':theta}.get(k,int(v['whole'])) for k,v in items.items()]
        totals.append(['additional',rule,*distribution(ls)])
    totals.append(['additional','entire statement',*distribution([0]*64)])
    totals+=[['new target spans','local operation',*distribution([r[4] for r in queue])],
             ['new target spans','exact target',*distribution([0]*21)]]
    assert [(row[3],row[-1]) for row in totals[:3]]==[(31,50),(32,33),(82,182)]
    save(out,'gaps44','population scope denominator need_first one two_or_more need_second',totals)
    pairs=read('pairs38')+read('extra-pairs41')+read('pairs43')
    assert len(pairs)==53 and all(x['independent']=='unverified' for x in pairs)
    print('Pair comparisons, unverified',len(pairs))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
