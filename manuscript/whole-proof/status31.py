"""Keep the existing whole-use threshold and replay two separate sensitivities."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import status30 as prev


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory() as tmp:
        prev.run(Path(tmp))
        for name in ['status30.csv','optima30.csv']:
            assert (Path(tmp)/name).read_bytes()==(prev.HERE/'receipts'/name).read_bytes()
        rows=prev.read(Path(tmp)/'status30.csv')
    new=prev.uses('applications31')
    assert [(r['id'],r['assessment']) for r in new]==[(k,'C') for k in 'G09 G08 G08 G17 G31'.split()]
    assert len({r['application'] for r in new})==5
    assert all(r['independent']=='unverified' for r in new)
    assert len(rows)==len(set(r['id'] for r in rows))==297
    for r in rows:
        for name in ['grade','whole_count','missing_whole','missing_two_whole','whole_urls']:
            r[name+'_31']=r[name+'_30']
        r['comparisons_31']=' '.join('applications31-uses.csv#L'+str(i)
            for i,u in enumerate(new,2) if u['id']==r['id'])
    for group,n,a,b,c in [('operation',65,31,20,14),('junction',34,32,1,1),('wider',197,87,101,9)]:
        selected=[r for r in rows if r['population']==group]
        assert len(selected)==n
        assert Counter(int(r['whole_count_31']) for r in selected)=={0:a,1:b,2:c}
        assert sum(int(r['missing_whole_31']) for r in selected)==a
        assert sum(int(r['missing_two_whole_31']) for r in selected)==a+b
        print(group,n,a,a+b,Counter(r['grade_31'] for r in selected))
    ops={r['id']:int(r['whole_count_31']) for r in rows if r['population']=='operation'}
    assert Counter(r['grade_31'] for r in rows if r['population']=='operation')=={'W':34,'C':30,'T':1}
    for which,expected in [('G09',(30,51)),('G17',(31,50))]:
        assert ops[which]==int(which=='G17')
        counts=Counter(n+(k==which) for k,n in ops.items())
        assert (counts[0],counts[0]+counts[1])==expected
    prev.save(out/'status31.csv',rows)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
