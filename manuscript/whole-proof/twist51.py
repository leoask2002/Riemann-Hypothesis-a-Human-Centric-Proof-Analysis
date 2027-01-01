"""Check two duplicated sources (optional Lean root) and the finite twist algebra."""
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
import sys


def check_source(root):
    folder=root/'src/GroundTheory/HeightsAndTheta/Heights/HilbertSamuel'
    a,b='TwistIntersectionAnyDegree','TwistIntersectionInt'
    def body(prefix,name):
        return (folder/(prefix+name+'.lean')).read_text().splitlines()
    first,second=[body('P',name)[15:108] for name in (a,b)]
    assert [i for i,(u,v) in enumerate(zip(first,second),16) if u!=v]==[17]
    assert len(first)==len(second)==93 and first[1].replace(a,b)==second[1]
    x,y=body('Statements',a)[10:23],body('Statements',b)[11:24]
    assert len(x)==len(y)==13 and x[1:]==y[1:] and x[0].replace(a,b)==y[0]
    assert '1 ≤ D' in x[5] and 'Λ _ hII' in first[2]
    print('Two matching proposition bodies and 92 of 93 matching theorem lines')


def check_routes(inputs):
    # Count only edges whose two ends are project declarations. No ID cutoff.
    import csv
    import duckdb
    import numpy as np
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import breadth_first_order
    db=duckdb.connect()
    db.execute('set threads=3')
    db.read_parquet(str(inputs/'constants.parquet')).create_view('k')
    db.read_parquet(str(inputs/'edges.parquet')).create_view('e')
    n=db.execute('select max(id)+1 from k').fetchone()[0]
    e=db.execute("""select src_id,dst_id from e join k a on a.id=src_id
        join k b on b.id=dst_id where via='value'
        and a.origin='project' and b.origin='project'""").fetchnumpy()
    graph=coo_matrix((np.ones(len(e['src_id']),np.uint8),(e['src_id'],e['dst_id'])),
                     shape=(n,n)).tocsr()
    for route in [(1365439,1364669,1364668,1364365,1364364,812293),
                  (1365439,1364794,1364793,1364560,1364559,812293),
                  (1365439,1365417),(1365439,1365437),(1365439,1365438),
                  (1484703,55490),(1484722,1484719),(1484722,1484721),(1484727,1484726)]:
        assert all(graph[x,y] for x,y in zip(route,route[1:]))
    fields=dict(db.execute("""select id,name from k where kind='theorem' and
        name like 'GlobalTheory.Mem.LiteralAutomorphy.LitCoh.%'""").fetchall())
    assert len(fields)==12 and fields[812293].endswith('.pt')
    for c,expected in [(1364668,'pt'),(1364794,'pt lf lt le'),(1365417,'lf lt le gf uo gw'),
                       (1365439,'pt lf lt le gf uo gw lfK ltK leK bk')]:
        reachable=set(breadth_first_order(graph,c,directed=True,return_predecessors=False))
        assert 1038945 not in reachable
        assert {v.split('.')[-1] for k,v in fields.items() if k in reachable}==set(expected.split())
    with Path(__file__).with_name('solo51c.csv').open() as f:
        sites={int(r['meeting']):r['role'] for r in csv.DictReader(f)}
    assert len(sites)==240
    singles=db.execute('select id from k where id in ('+','.join(map(str,sites))+
                       ') and value_dag=1 and value_tree=1 and refs_value=1').fetchall()
    assert len(singles)==80 and all(sites[c]=='relay' for c, in singles)
    print('Two paths to LitCoh.pt, four projection sets, four missing root inputs and 80 relays')


def run():
    # The degree is a product in this model. A metric logarithm is represented
    # by an integer, so all averages and all arithmetic below are exact.
    cases=subsets=increments=0
    for n in range(1,6):
        for degrees in product((-1,0,2),repeat=n):
            omit=[prod(degrees[:j]+degrees[j+1:]) for j in range(n)]
            for e in (1,2,3):
                for diagonal in (False,True):
                    if diagonal and len(set(degrees))!=1:
                        continue
                    cases+=1
                    logs=[tuple((1 if diagonal else 1+j)*(k+1)-2 for k in range(e))
                          for j in range(n)]
                    # Direct product of (a, u) and (b, v) is (ab, av+bu).
                    # Compute all embeddings first and average at the end.
                    def evaluate(mask):
                        total=0
                        for k in range(e):
                            a,h=1,0
                            for j,d in enumerate(degrees):
                                u=(k-j if not diagonal else k)+int(bool(mask>>j&1))*logs[j][k]
                                a,h=a*d,a*u+d*h
                            total+=h
                        return Fraction(total,e)
                    v=[evaluate(m) for m in range(1<<n)]
                    expected=[d*Fraction(sum(u),e) for d,u in zip(omit,logs)]
                    for mask in range(1<<n):
                        subsets+=1
                        assert v[mask]-v[0]==sum(expected[j] for j in range(n) if mask>>j&1)
                        for j in range(n):
                            if mask>>j&1:
                                continue
                            increments+=1
                            assert v[mask|1<<j]-v[mask]==expected[j]
                        if diagonal:
                            assert v[mask]-v[0]==mask.bit_count()*expected[0]
    # Without annihilation of mixed factors this conclusion fails even
    # for a symmetric bilinear model. Let the added coordinate be 1.
    def bad(h,k):
        return h+k+h*k
    assert bad(1,1)-bad(0,0)==3 and bad(1,0)+bad(0,1)-2*bad(0,0)==2
    # An unweighted average over distinct places loses complex multiplicity.
    assert Fraction(0+3+3,3)!=Fraction(0+3,2)
    print(cases,'families,',subsets,'subsets,',increments,'one-slot increments')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    if len(sys.argv)>1:
        check_source(Path(sys.argv[1]))
    if len(sys.argv)>2:
        check_routes(Path(sys.argv[2]))
    run()
