"""Rational incidence check and differential-operator tests, independent of modular descent."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, comb

I=tuple(range(1,7))
E=list(combinations(I,2))
P=[frozenset((1,*z)) for z in combinations(I[1:],2)]
inside=lambda p,e:(e[0] in p)==(e[1] in p)

def forward(v):
    c,d=v[:10],v[10:]
    j=sum(d)
    k=F(j+sum(c),2)
    r=[F(sum(u for u,p in zip(c,P) if inside(p,e))+
          sum(w for i,w in zip(I,d) if i not in e),4) for e in E]
    assert sum(r)==3*k+j
    return j,k,r

def inverse(j,r):
    k=F(sum(r)-j,3)
    b=k+F(j,2)
    return [sum(w for w,e in zip(r,E) if inside(p,e))-b for p in P]+[
            b-sum(w for w,e in zip(r,E) if i in e) for i in I]

def test_profile():
    for a in range(16):
        v=[int(i==a) for i in range(16)]
        j,k,r=forward(v)
        assert inverse(j,r)==v
        j,k,r=forward(inverse(v[0],v[1:]))
        assert [j]+r==v
    v=[int(2 not in p) for p in P]+[1,1,0,0,0,0]
    assert {tuple(sorted(p)) for p,w in zip(P,v) if w}=={
        (1,4,6),(1,3,6),(1,3,5),(1,4,5),(1,3,4),(1,5,6)}
    assert forward(v)==(2,4,[0]+[1]*14)
    w=[2*int(p=={1,2,3}) for p in P]+[2,2,2,0,0,0]
    assert forward(w)==(6,4,[1+int(a>=4) for a,b in E])
    assert forward([1]*16)==(6,8,[2]*15)
    # A uniform target with the right total but no integral coefficients.
    assert inverse(0,[1]*15)==[1]*10+[0]*6
    assert inverse(3,[1]*15)==[F(1,2)]*16
    assert min(inverse(6,[30]+[0]*14))<0
    count=0
    for v in product(range(2),repeat=16):
        j,k,r=forward(v)
        assert inverse(j,r)==list(v)
        if k.denominator==1 and all(u.denominator==1 for u in r):
            count+=1
    return count

def op(f,D):
    # z=s log q, derivative 2 d/dz - D
    return [2*(i+1)*x-D*y for i,(x,y) in enumerate(zip(f[1:]+[0],f))]

def test_derivative():
    count=0
    for n,D,r in product(range(1,5),range(-3,4),range(9)):
        for j in range(10):
            f=[int(i==j) for i in range(10)]
            g=f
            for _ in range(r):
                g=[(-1)**(n-1)*u for u in op(g,D)]
            val=sum(comb(r,i)*2**i*(-D)**(r-i)*factorial(i)*f[i] for i in range(r+1))
            assert g[0]==(-1)**((n-1)*r)*val
            count+=1
        # Nonzero jet of exp(Dz/2) with constant one.
        h=[F(D**i,2**i*factorial(i)) for i in range(r+1)]
        for _ in range(r):
            h=op(h,D)
        assert h[0]==int(r==0)
    return count

if __name__=='__main__':
    if not __debug__:
        raise ValueError("Enable assertions")
    print('Two inverses on bases, both examples, 65536 binary tuples, integral profiles',test_profile())
    print('Signed differential tests',test_derivative())
