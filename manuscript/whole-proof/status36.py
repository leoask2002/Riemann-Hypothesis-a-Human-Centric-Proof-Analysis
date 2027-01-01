"""Propagate the new reviews, keeping Edition 16 and every earlier status column intact."""
from collections import Counter,defaultdict
from pathlib import Path
import runpy,sys
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
R=HERE/'receipts'
prev=runpy.run_path(str(HERE/'status35.py'))
read,save,uses=(prev[k] for k in ('read','save','uses'))
tables=['cluster36','lift36','g36','j36']


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory() as tmp:
        prev['run'](Path(tmp))
        for name in ('local35.csv','status35.csv'):
            assert (Path(tmp)/name).read_bytes()==(R/name).read_bytes()
    by=defaultdict(list)
    for table in tables:
        for n,a in enumerate(uses(table),2):
            assert all(a.values()) and a['independent']=='unverified'
            by[a['id']].append((table+'-uses.csv#L'+str(n),a))
    print('Review 36',Counter(a['assessment'] for v in by.values() for _,a in v))
    main=read(R/'status35.csv')
    loc=read(R/'local35.csv')
    assert set(by)<={r['id'] for r in main}|{r['body'] for r in loc}
    for r in main:
        k=r['id']
        for col in ('grade','whole_count','missing_whole','missing_two_whole','whole_urls','without_1512'):
            r[col+'_36']=r[col+'_35']
        r['new_reviews_36']=' '.join(p for p,_ in by[k])
        if r['population']=='forwarding':
            assert not by[k] and k=='G07'
            continue
        urls=r['whole_urls_35'].split()
        for _,a in by[k]:
            if a['assessment']=='W':
                assert a['application'] not in urls
                urls.append(a['application'])
        assert len(urls)==len(set(urls))
        if r['population']=='operation' or k in ('C04','C06','C16'):
            grades=[r['grade_35']]+[a['assessment'] for _,a in by[k]]
            r['grade_36']=next(g for g in 'WCTU' if g in grades)
            assert bool(urls)==(r['grade_36']=='W')
        if r['population']=='operation':
            r['without_1512_36']=min(2,len(set(urls)-{'https://arxiv.org/abs/1512.03144'}))
        r.update(whole_urls_36=' '.join(urls),whole_count_36=min(len(urls),2),
                 missing_whole_36=int(not urls),missing_two_whole_36=int(len(urls)<2))
    for pop,size,first,second in [('operation',65,31,50),('junction',34,32,33),('wider',197,85,184)]:
        group=[r for r in main if r['population']==pop]
        print(pop,len(group),Counter(r['whole_count_36'] for r in group))
        assert len(group)==size and sum(r['missing_whole_36'] for r in group)==first
        assert sum(r['missing_two_whole_36'] for r in group)==second
    assert Counter(r['without_1512_36'] for r in main if r['population']=='operation')=={0:32,1:19,2:14}
    assert len(main)==297
    save(out/'status36.csv',main)
    for r in loc:
        k=r['body']
        r['first_35'],r['second_35']=r['first_gap'],r['second_gap']
        r['new_reviews_36']=' '.join(p for p,_ in by[k])
        for _,a in by[k]:
            assert r['target']==a['target']
            r['grades']=(r['grades']+' '+a['assessment']).strip()
            r['urls']=(r['urls']+' '+a['application']).strip()
        full=[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W']
        assert len(full)==len(set(full))
        r.update(uncapped=len(full),counted=min(len(full),2),first_gap=int(not full),second_gap=int(len(full)<2))
    totals=[sum(int(r[col]) for r in loc) for col in ('first_gap','second_gap','strict_first_gap','strict_second_gap')]
    assert totals==[22,25,33,34] and len(loc)==35 and sum(r['uncapped'] for r in loc)==24
    print('Local gaps',totals)
    save(out/'local36.csv',loc)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
