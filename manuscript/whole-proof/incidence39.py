"""Independent incidence checks for the complex flag argument on small examples."""
from itertools import product,combinations_with_replacement
from functools import cache
from frame37 import spaces
from extrema38 import rank
import sympy as sp


@cache
def top(A,U):
    # Enumerate source lines in the kernel after projection to the dual of U.
    return {x for x in range(1,1<<len(A)) if all(
        sum((a&u).bit_count() for k,a in enumerate(A) if x>>k&1)%2==0 for u in U)}


def flags():
    S=[(u,d) for u,d in spaces(3) if d>0]
    chains=[(a,b) for a,r in S for b,s in S if a<=b]
    cases=0
    for A in product(range(8),repeat=2):
        for U,V in chains:
            assert bool(top(A,U)&top(A,V))==(rank(A,V)<2)
            assert len(top(A,U))+1==2**(2-rank(A,U))
            assert len(top(A,V))+1==2**(2-rank(A,V))
            cases+=1
    maps=[(1,2),(1,4),(2,),(4,)]
    early=[(U,4-d) for U,d in spaces(4) if d>0 and all(top(A,U) for A in maps)]
    late=[(U,4-d) for U,d in spaces(4) if d>0 and all(top(A,U) for A in maps[:2])]
    assert min(x+y for _,x in early for _,y in late)==3
    assert min(x+y for U,x in early for V,y in late if U<=V)==4
    print(cases,'two-step checks, separate 3, joint 4')


def tangents():
    cases=0
    tested=0
    for Q in range(2,10):
        for r in range(1,Q):
            h=Q-r
            for count in range(1,7):
                for cs in combinations_with_replacement(range(h+1),count):
                    if sum(cs)>r*h:
                        continue
                    rows=[[] for _ in range(h)]
                    j=0
                    for i,c in enumerate(cs):
                        for _ in range(c):
                            rows[j%h].append(i)
                            j+=1
                    assert all(len(row)==len(set(row))<=r for row in rows)
                    assert sum(map(len,rows))==sum(cs)
                    cases+=1
                    if not sum(cs) or Q>6 or count>4:
                        continue
                    # Exact row rank via independently formed coefficient matrix.
                    mat=[]
                    for j,row in enumerate(rows):
                        for i in row:
                            mat.append([int(k==j)*i**z for k in range(h) for z in range(r)])
                    assert sp.Matrix(mat).rank()==sum(cs)
                    tested+=1
    print(cases,'incidence schedules and',tested,'rational tangent ranks')


def four():
    x,y=sp.symbols('x y')
    v=sp.Matrix([x,y])
    def eq(R):
        return sp.expand(sp.Matrix.hstack(v,R*v).det())
    quarter=eq(sp.Matrix([[0,-1],[1,0]]))
    assert quarter==x**2+y**2
    assert set(sp.solve(quarter.subs(x,1),y))=={sp.I,-sp.I}
    assert eq(sp.Matrix([[1,1],[0,1]]))==-y**2
    assert eq(sp.eye(2))==0
    print('two complex lines, a double line and a pencil checked')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    flags()
    tangents()
    four()
