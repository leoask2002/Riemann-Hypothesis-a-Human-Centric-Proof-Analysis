"""Earlier order and constrained optimization uses, recomputed on finite inputs."""
from itertools import combinations, permutations, product
from fractions import Fraction as F
from pathlib import Path
from math import log10
import runpy


def postorder(root, requires, caller):
    seen, order=set(), []
    def charge(v):
        seen.add(v)
        order.append(v)
    def visit(v):
        for u in sorted(requires.get(v,()),reverse=caller):
            if u not in seen:
                visit(u)
                if caller:
                    charge(u)
        if not caller:
            charge(v)
    visit(root)
    if caller:
        charge(root)
    assert len(order)==len(seen)
    assert all(order.index(u)<order.index(v) for v in seen for u in requires.get(v,()))
    return order


def orders():
    checked=0
    for n in range(1,7):
        pairs=list(combinations(range(n),2))
        for bits in range(1<<len(pairs)):
            deps={j:[] for j in range(n)}
            for i,(u,v) in enumerate(pairs):
                if bits>>i&1:
                    deps[v].append(u)
            needed={n-1}
            for j in reversed(range(n)):
                if j in needed:
                    needed.update(deps[j])
            for caller in (False,True):
                order=postorder(n-1,deps,caller)
                assert set(order)==needed
                assert sum(1<<u for u in order)==sum(1<<u for u in needed)
            checked+=1
    print(checked,"DAGs in each charging convention")
    project=Path(__file__).resolve().parents[2]/"analysis/strategy_comparison/compare_example_orders.py"
    data=runpy.run_path(str(project))
    charges=data["COST"]
    outcomes=set()
    for u,v in product([("A","B"),("D",)],[("B","C"),("E",)]):
        deps={"T":"UVC","U":u,"V":v}
        records=data["plan_orders"](u,v)
        for caller in (False,True):
            o=postorder("T",deps,caller)
            [row]=[r for r in records if r[4]=="".join(o)]
            assert sum(charges[x] for x in o)==row[0]
        outcomes.update(r[:2] for r in records)
    queue=["T"]
    for x in queue:
        queue.extend({"T":"UVC","U":"AB","V":"BC"}.get(x,""))
    assert sum(charges[x] for x in queue)==17+charges["B"]+charges["C"]
    return outcomes


def compare(data,expected,miss):
    points=sorted(set(data))
    y0=None
    efficient=[]
    for x,y in points:
        if y0 is None or y<y0:
            efficient.append((x,y))
            y0=y
    assert efficient==expected
    # Tighten first coordinate by a unit, minimizing second and breaking ties on first.
    cap=efficient[-1][0]
    result=[]
    while cap>=efficient[0][0]:
        y,x=min((y,x) for x,y in points if x<=cap)
        result.append((x,y))
        cap=x-1
    assert result==efficient[::-1]
    unsupported=[]
    for x,y in efficient:
        lo=max([F(y-v,u-x) for u,v in efficient if x<u]+[0])
        hi=min([F(y-v,u-x) for u,v in efficient if x>u],default=None)
        if hi is not None and lo>hi:
            unsupported.append((x,y))
    assert unsupported==miss
    print(len(data),"feasible plans,",len(points),"distinct points. Unsupported",miss)


def budgets():
    compare(orders(),[(15,-1),(16,-2),(17,-4)],[(16,-2)])
    compare([(4,23),(7,21),(9,18)],[(4,23),(7,21),(9,18)],[(7,21)])
    p=[77,94,71,63,96,82,85,75,72,91,99,63,84,87,79,94,90]
    d=[65,90,90,77,95,84,70,94,66,92,74,97,60,60,65,97,93]
    w=[80,87,68,72,66,77,99,85,70,93,98,72,100,89,67,86,91]
    def dot(v,mask):
        return sum(a*b for a,b in zip(v,mask))
    points=[(-dot(p,m),-dot(d,m)) for m in product((0,1),repeat=len(p)) if dot(w,m)<=900]
    compare(points,[(-955,-906),(-949,-915),(-948,-939),(-943,-940),(-936,-942),
                    (-935,-947),(-934,-971),(-927,-972),(-918,-983)],
                   [(-949,-915),(-943,-940),(-936,-942),(-935,-947),(-927,-972)])
    A=[[5,1,4,7],[6,2,2,6],[2,8,4,4],[3,5,7,1]]
    B=[[3,6,4,2],[1,3,8,3],[5,2,2,3],[4,2,3,5]]
    def cost(a,order):
        return sum(a[i][j] for i,j in enumerate(order))
    compare([(cost(A,s),cost(B,s)) for s in permutations(range(4))],
        [(6,24),(9,17),(12,13),(16,11),(19,10),(22,7)],[(16,11),(19,10)])
    assert int(float(format(53548,'.2e')))==53500
    assert log10(1)==0 and int(float(2**53+1))!=2**53+1


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    budgets()
