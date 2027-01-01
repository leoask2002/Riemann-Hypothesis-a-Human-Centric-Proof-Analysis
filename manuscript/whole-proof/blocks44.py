"""Check joint and separate matchings independently and verify exact frame examples."""
from fractions import Fraction as F
from itertools import product, permutations
from functools import lru_cache
import numpy as np


@lru_cache(None)
def placements(columns):
    if not columns:
        return {0}
    old=placements(columns[:-1])
    return old | {x|1<<j for x in old for j in range(columns[-1].bit_length())
                  if columns[-1]>>j&1 and not x>>j&1}


def augment(columns,p):
    owner={}
    def visit(i,seen):
        for j in range(p):
            if j in seen or not columns[i]>>j&1:
                continue
            seen.add(j)
            if j not in owner or visit(owner[j],seen):
                owner[j]=i
                return True
        return False
    for i in range(len(columns)):
        visit(i,set())
    assert len(owner)==len(set(owner.values()))
    assert all(columns[i]>>j&1 for j,i in owner.items())
    return owner


def cost(v,k):
    if not k:
        assert v==0
        return 0
    return v*v/k


def patterns():
    cases=checks=0
    for p,n in [(1,4),(2,5),(3,4),(4,3)]:
        for pat in product(range(2**p), repeat=n):
            joint=augment(pat,p)
            R=len(joint)
            assert R==max(x.bit_count() for x in placements(pat))
            for cut in range(1,n):
                cases+=1
                one,two=pat[:cut],pat[cut:]
                plans=[]
                for columns,orig in [(one,True),(two,False)]:
                    choices=placements(columns)
                    r=max(x.bit_count() for x in choices)
                    start=sum(1<<j for j,i in joint.items() if (i<cut)==orig)
                    plans.append(next(x for x in choices if x.bit_count()==r and x&start==start))
                a,b=plans
                s=(a^b).bit_count()
                d=(a&b).bit_count()
                assert s+d==R
                if not R:
                    continue
                for q in ([F(0)] if not d else [F(1)] if not s else [F(1,3),F(1,2),F(2,3)]):
                    v=[[q/(2*d) if (a & b) >> j & 1 else (1-q)/s if x>>j&1 else 0
                        for j in range(p)] for x in plans]
                    assert sum(map(sum,v))==1
                    assert sum(t*t for row in v for t in row)==cost(1-q,s)+cost(q,2*d)
                    assert sum((u+w)**2 for u,w in zip(*v))==cost(1-q,s)+cost(q,d)
                    checks+=1
    print('Binary patterns with splits, exact trial costs',cases,checks)


def rotation():
    rng=np.random.default_rng(4401)
    for k in range(300):
        n=2+k%7
        basis=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        a,b=np.sort(rng.random((2,n)),axis=1)
        tr=np.trace(np.diag(a)@basis@np.diag(b)@basis.conj().T).real
        assert a@b[::-1]-1e-10<=tr<=a@b+1e-10
        if n<=5:
            assert abs(min(a@x for x in permutations(b))-a@b[::-1])<1e-10
    print('Unitary trials',300)


def exact():
    for axes,u,w,e,B in [((0,1,2,3),F(1),F(1),0,1),
                         ((1,3,2,3),F(1),F(1),0,F(3,2)),
                         ((1,3,2,3),F(6,5),F(3,5),F(1,10),F(4,3))]:
        masses=[F(0)]*4
        assert axes[0]!=axes[1] and axes[2]!=axes[3]
        for j,x in zip(axes,(u,w,u,w)):
            masses[j]+=x
        assert ((u-1)**2+(w-1)**2)/2==e
        assert 4*sum(m*m for m in masses)/sum(masses)**2==B
    from sympy import Matrix, Rational, sqrt, eye, zeros
    row=zeros(5)
    for j,(x,y) in enumerate([(1,0),(-Rational(1,2),sqrt(3)/2),(-Rational(1,2),-sqrt(3)/2)]):
        M=zeros(5,2)
        M[j,0]=1
        M[3,1],M[4,1]=x,y
        assert M.T*M==eye(2)
        row+=M*M.T
    assert 5*(row*row).trace()/36==Rational(25,24)
    assert 6*(F(16,175)+F(1,75))<1 and 5*(F(16,100)+F(1,25))==1
    assert 6*(cost(F(1,2),3)+cost(F(1,2),3))==1
    assert 5*(cost(F(1,2),3)+cost(F(1,2),2))==F(25,24)
    print('Three Gaussian frames and the sharp three-block obstruction checked')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    patterns()
    rotation()
    exact()
