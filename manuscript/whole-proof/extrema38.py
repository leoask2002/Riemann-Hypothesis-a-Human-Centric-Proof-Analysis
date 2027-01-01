"""Small independent subspace tests of the prescribed-extrema reduction."""
from functools import cache
from itertools import product
from fractions import Fraction
from frame37 import spaces


def image(f,x):
    # The columns of A are binary vectors, x is a functional on the target.
    return sum(((a&x).bit_count()%2)<<j for j,a in enumerate(f))


def lines(f,j):
    return [u for u in range(1,1<<len(f)) if (u&image(f,j)).bit_count()%2==0]


@cache
def rank(f,U):
    return len({image(f,x) for x in U}).bit_length()-1


def defect(J,E,maps,prices):
    active=[(A,y) for A,y in zip(maps,prices) if A is not None]
    pairs=[(U,d-1) for U,d in spaces(3) if J<=U<=E]
    def maximize(ys):
        vals={}
        for U,d in pairs:
            vals[U]=d-sum(y*(rank(A,U)-rank(A,J)) for (A,_),y in zip(active,ys))
        best=max(vals.values())
        largest=frozenset.union(*(U for U,v in vals.items() if v==best))
        assert vals[largest]==best
        return best,largest
    ys=tuple(y for _,y in active)
    value,largest=maximize(ys)
    assert value==maximize(tuple(min(1,y) for y in ys))[0]
    # Build cosets explicitly, including quotienting each image by A^*(J).
    scores=[]
    for U,d in pairs:
        quotient={min(x^j for j in J) for x in U}
        assert len(quotient)==2**d
        val=d
        for A,y in active:
            residue={min(image(A,x)^image(A,j) for j in J) for x in quotient}
            assert len(residue)==2**(rank(A,U)-rank(A,J))
            val-=y*(len(residue).bit_length()-1)
        scores.append(val)
    assert max(scores)==value
    return largest


def run():
    feasibility=tests=0
    h=Fraction(1,2)
    maps=list(product(range(8),repeat=2))
    for a,b in product(maps,repeat=2):
        # Lengths 1 and 2. Low budgets force annihilation of the full image.
        for s,t in product((0,1),repeat=2):
            annihilator={i for i in range(1,8) if (s or not image(a,i)) and (t or not image(b,i))}
            eligible={i for i in range(1,8) if lines(a,i) and lines(b,i) and
                      rank(a,frozenset([0,i]))<=s and 2*rank(b,frozenset([0,i]))<=2*t}
            assert eligible==annihilator
            feasibility+=1
    for i in range(1,8):
        J=frozenset((0,i))
        for A,B in zip(maps,maps[13:]+maps[:13]):
            x,y=lines(A,i)[-1],lines(B,i)[0]
            F=frozenset(u for u in range(8) if y in lines(B,u))
            E=frozenset(u for u in F if x in lines(A,u))
            for prices in product((0,h,1,2),repeat=2):
                U=defect(J,E,(A,B),prices)
                V=defect(J,F,(None,B),prices)
                assert U<=V
                tests+=1
    assert min(h*y+max(0,1-y) for y in (0,h,1,2))==h
    print(feasibility,'feasibility comparisons and',tests,'two-interval flags')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
