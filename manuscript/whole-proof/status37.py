"""Propagate the new reviews, keeping Edition 16 and every earlier status column intact."""
from collections import Counter,defaultdict
from pathlib import Path
import runpy,sys
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
R=HERE/'receipts'
prev=runpy.run_path(str(HERE/'status36.py'))
read,save,uses=(prev[k] for k in ('read','save','uses'))
tables=['g37','lift37','frame37','v37']


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory() as tmp:
        prev['run'](Path(tmp))
        for name in ('local36.csv','status36.csv'):
            assert (Path(tmp)/name).read_bytes()==(R/name).read_bytes()
    by=defaultdict(list)
    for table in tables:
        for n,a in enumerate(uses(table),2):
            assert all(a.values()) and a['independent']=='unverified'
            by[a['id']].append((table+'-uses.csv#L'+str(n),a))
    print('Review 37',Counter(a['assessment'] for v in by.values() for _,a in v))
    main=read(R/'status36.csv')
    loc=read(R/'local36.csv')
    assert set(by)<={r['id'] for r in main}|{r['body'] for r in loc}
    for r in main:
        k=r['id']
        for col in ('grade','whole_count','missing_whole','missing_two_whole','whole_urls','without_1512'):
            r[col+'_37']=r[col+'_36']
        r['new_reviews_37']=' '.join(p for p,_ in by[k])
        if r['population']=='forwarding':
            assert not by[k] and k=='G07'
            continue
        urls=r['whole_urls_36'].split()
        for _,a in by[k]:
            if a['assessment']=='W':
                assert a['application'] not in urls
                urls.append(a['application'])
        assert len(urls)==len(set(urls))
        if k=='G31':
            # A frame constituent and a failed transfer. Neither compares the complete chain.
            assert r['grade_36']=='T' and [a['assessment'] for _,a in by[k]]==['C','U']
        if k=='V20':
            grades=[r['grade_36']]+[a['assessment'] for _,a in by[k]]
            r['grade_37']=next(g for g in 'WCTU' if g in grades)
            assert bool(urls)==(r['grade_37']=='W')
        if r['population']=='operation':
            r['without_1512_37']=min(2,len(set(urls)-{'https://arxiv.org/abs/1512.03144'}))
        r.update(whole_urls_37=' '.join(urls),whole_count_37=min(len(urls),2),
                 missing_whole_37=int(not urls),missing_two_whole_37=int(len(urls)<2))
    for pop,size,first,second in [('operation',65,31,50),('junction',34,32,33),('wider',197,84,183)]:
        group=[r for r in main if r['population']==pop]
        print(pop,len(group),Counter(r['whole_count_37'] for r in group))
        assert len(group)==size and sum(r['missing_whole_37'] for r in group)==first
        assert sum(r['missing_two_whole_37'] for r in group)==second
    assert Counter(r['without_1512_37'] for r in main if r['population']=='operation')=={0:32,1:19,2:14}
    assert len(main)==297
    save(out/'status37.csv',main)
    for r in loc:
        k=r['body']
        r['first_36'],r['second_36']=r['first_gap'],r['second_gap']
        r['new_reviews_37']=' '.join(p for p,_ in by[k])
        for _,a in by[k]:
            assert r['target']==a['target']
            r['grades']=(r['grades']+' '+a['assessment']).strip()
            r['urls']=(r['urls']+' '+a['application']).strip()
        full=[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W']
        assert len(full)==len(set(full))
        r.update(uncapped=len(full),counted=min(len(full),2),first_gap=int(not full),second_gap=int(len(full)<2))
    totals=[sum(int(r[col]) for r in loc) for col in ('first_gap','second_gap','strict_first_gap','strict_second_gap')]
    assert totals==[20,24,33,34] and len(loc)==35 and sum(r['uncapped'] for r in loc)==28
    print('Local gaps',totals)
    save(out/'local37.csv',loc)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
