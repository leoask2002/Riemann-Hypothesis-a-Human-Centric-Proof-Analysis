"""Reconcile source comparisons, previous credit and remaining role gaps at distinct scopes."""
from collections import Counter
import csv
from pathlib import Path
import sys
from pins47 import TABLES,HERE,PAIRS
from single32 import read,save


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    entries=[]
    for table in TABLES:
        name=table+'-uses.csv'
        with (HERE/name).open(newline='') as f:
            for line,r in enumerate(csv.DictReader(f),2):
                assert all(r.values()) and r['independent']=='unverified'
                entries.append(dict(ref=f'{name}#L{line}',**r))
    assert len(entries)==12 and Counter(r['assessment'] for r in entries)=={'W':1,'C':9,'U':2}
    assert len({(r['id'],r['application']) for r in entries})==len(entries)
    assert len({r['step'].split('#')[0] for r in entries})==11
    order=sorted(entries,key=lambda r:r['id'])
    save(out,'crosswalk47',' '.join(order[0]),[list(r.values()) for r in order])
    reg=read('register44')
    assert len(reg)==297
    op={r['id']:r for r in reg if r['population'] in ('operation','junction')}
    scope={k:v['title'] for k,v in op.items()}
    scope['1361233']='Local product valuation comparison'
    assert set(PAIRS)=={r['id'] for r in entries}
    save(out,'changes47','source id scope grade application',[
        [r['ref'],r['id'],scope[r['id']],r['assessment'],r['application']]
        for r in entries])
    loc=read('local38')
    for r in loc:
        k=r['body']
        vals=[a for a in entries if a['id']==k]
        r['first_38'],r['second_38']=r['first_gap'],r['second_gap']
        r['new_reviews_47']=' '.join(a['ref'] for a in vals)
        for a in vals:
            assert r['target']==a['target']
            r['grades']=(r['grades']+' '+a['assessment']).strip()
            r['urls']=(r['urls']+' '+a['application']).strip()
        full=[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W']
        assert len(full)==len(set(full))
        r.update(uncapped=len(full),counted=min(len(full),2),first_gap=int(not full),second_gap=int(len(full)<2))
    totals=[sum(int(r[col]) for r in loc) for col in ('first_gap','second_gap','strict_first_gap','strict_second_gap')]
    assert totals==[19,23,33,34] and len(loc)==35 and sum(r['uncapped'] for r in loc)==30
    assert [r['body'] for r in loc if int(r['first_38'])!=r['first_gap']]==['1361233']
    save(out,'local47',' '.join(loc[0]),[list(r.values()) for r in loc])
    pairs=[r for name in ('pairs38','extra-pairs41','pairs43','pairs45') for r in read(name)]
    assert len(pairs)==57 and all(r['independent']!='yes' for r in pairs)
    gaps=read('gaps46')
    def confirm(label,rule,rows):
        s=next(q for q in gaps if q['population']==label and q['scope']==rule)
        n,f,g=len(rows),sum(int(r['first_gap']) for r in rows),sum(int(r['second_gap']) for r in rows)
        assert list(s.values())[2:]==list(map(str,[n,f,g-f,n-g,g]))
    for pop in ('operation','junction','wider'):
        rows=[r for r in reg if r['population']==pop]
        assert all((int(r['count'])<1)==int(r['first_gap']) and
                   (int(r['count'])<2)==int(r['second_gap']) for r in rows)
        confirm(pop,'method',rows)
    confirm('additional','method',read('extra44'))
    confirm('local','method',read('local38'))
    confirm('direct meetings','selected subset',read('meetings40'))
    confirm('new target spans','local operation',read('pilot45'))
    s=next(q for q in gaps if q['population']=='local' and q['scope']=='method')
    gaps.insert(gaps.index(s)+1,dict(s,scope='hold equality case'))
    s.update(need_first='19',one='4')
    confirm('local','method',loc)
    save(out,'gaps47',' '.join(gaps[0]),[list(q.values()) for q in gaps])
    todo=read('pending47')
    assert sum(int(r['open_pairs']) for r in todo)==2791
    assert sum(int(r['equal']) for r in todo)==2426
    assert len(todo)==566 and sum(len(r['missing_inputs'].split()) for r in todo)==1775
    print('12 comparisons in 11 files on 8 labels, one new local method use')
    print('Pair checks without independent verification',len(pairs))
    print('Need first',*[i for i,r in op.items() if r['population']=='operation' and r['first_gap']=='1'])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
