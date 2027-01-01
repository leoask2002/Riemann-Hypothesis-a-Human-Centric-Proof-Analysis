"""Check the dimension reduction, triangular frame construction and source example."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import numpy as np
from sympy import Matrix, Rational as Q, eye, sqrt
from margins42 import sequence, pool, weighted, by_faces, simultaneous, groups


def tail(x,y):
    # x and y are counts at the same increasing list of distinct labels.
    loss=max(sum(y[:j])-sum(x[:j]) for j in range(len(x)+1))
    z=[]
    for m in y:
        z.append(max(m-loss,0))
        loss=max(0,loss-m)
    return tuple(z)


def rank(x,y):
    # Unrelated search over unused row subsets, with no prefix formula.
    u=[i for i,n in enumerate(x) for _ in range(n)]
    v=[i for i,n in enumerate(y) for _ in range(n)]
    @lru_cache(None)
    def go(i,free):
        if i==len(u):
            return 0
        tests=[1+go(i+1,free^(1<<j)) for j,b in enumerate(v) if free>>j&1 and b>=u[i]]
        return max([go(i+1,free)]+tests)
    return go(0,2**len(v)-1)


@lru_cache(None)
def frame(n,p):
    """Columns of squared norm p/n with nested saturated eigenspaces."""
    assert 0<p<=n
    t=F(p,n)
    basis=np.eye(p)
    data=np.zeros((p,n))
    for k in range(n):
        i,z=divmod(k*t,1)
        if z+t<=1:
            data[:,k]=float(t)**0.5*basis[:,i]
        else:
            v=(z+t-1)/z
            u=t-v
            assert 0<v<t and (z+u)*v-u*v==z+t-1 and z+u+v==z+t
            col=np.array([float(u)**0.5,float(v)**0.5])
            data[:,k]=basis[:,i:i+2]@col
            g=np.diag([float(z),0])+np.outer(col,col)
            vals,rot=np.linalg.eigh(g)
            assert np.allclose(vals,[float(z+t-1),1],atol=1e-11,rtol=0)
            basis[:,i:i+2]=basis[:,i:i+2]@rot[:,::-1]
    f=basis.T@data
    assert np.max(abs(f@f.T-np.eye(p)))<1e-11
    assert np.max(abs((f*f).sum(axis=0)-float(t)))<1e-11
    for k in range(1,n):
        assert np.all(abs(f[:k*p//n,k:])<1e-11)
    return f


def verify(x,y,t):
    n,p=sum(x),sum(y)
    z=tail(x,y)
    r=sum(z)
    assert r==rank(x,y)
    if r==0:
        return False
    rows=[(F(a,n),F(b,p)) for a,b in zip(x,z) if a+b]
    value=weighted(rows,t)
    assert value==by_faces(rows,t)
    u=[i for i,m in enumerate(x) for _ in range(m)]
    v=[i for i,m in enumerate(y) for _ in range(m)]
    f=np.zeros((p,n))
    s,h=0,p-r
    for a,b in pool(rows):
        assert (a*n).denominator==(b*p).denominator==1
        i,j=int(a*n),int(b*p)
        assert i>=j and i>0
        if j:
            m=value*a*b/(t*b+(1-t)*a)
            f[h:h+j,s:s+i]=float(m/j)**0.5*frame(i,j)
        s+=i
        h+=j
    assert (s,h)==(n,p)
    assert all(abs(f[i,j])<1e-11 for i in range(p) for j in range(n) if v[i]<u[j])
    assert abs((f*f).sum()-1)<1e-11
    cost=float(t)*n*((f*f).sum(axis=0)**2).sum()+float(1-t)*p*((f@f.T)**2).sum()
    assert abs(cost-float(value))<1e-10
    return True


def source():
    # King and Schnoor, v1 lines 517-521. Only the fourth and fifth columns
    # in row two change in the separate repair tested below.
    g=Matrix([[1,Q(2,3),-1/sqrt(6),-Q(1,6),Q(1,6)],
              [0,sqrt(5)/3,sqrt(5)/sqrt(6),sqrt(5)/sqrt(6),-sqrt(5)/sqrt(6)],
              [0,0,0,sqrt(5)/sqrt(6),sqrt(5)/sqrt(6)]])
    assert (g.T*g).diagonal()==Matrix([[1,1,1,Q(61,36),Q(61,36)]])
    g[1,3],g[1,4]=sqrt(5)/6,-sqrt(5)/6
    assert g*g.T==Q(5,3)*eye(3) and (g.T*g).diagonal()==Matrix([[1]*5])
    # Independently verify both triangles of the Naimark example.
    gram=3*g.T*g
    for h,rows in [(gram,[(3,),(5,1),(5,4,0),(5,5,2,0),(5,5,5,0,0)]),
                   (5*eye(5)-gram,[(2,),(4,0),(5,1,0),(5,3,0,0),(5,5,0,0,0)])]:
        for j,spectrum in enumerate(rows,1):
            values=h[:j,:j].eigenvals()
            assert sorted([e for e,num in values.items() for _ in range(num)],reverse=True)==list(spectrum)
    print('Printed norm failure, corrected frame and ten prefix spectra verified')


def budgets():
    x,y=(1,2),(2,1)
    old=groups(x,y)
    new=[(F(a,3),F(b,3)) for a,b in zip(x,tail(x,y))]
    assert simultaneous(old,0,F(1,2)) and not simultaneous(new,0,F(1,2))
    assert simultaneous(new,F(1,8),F(1,2)) and simultaneous(new,0,F(2,3))
    for e in (F(0),F(1,25),F(1,10),F(1,9),F(1,4)):
        assert simultaneous(new,e/(1-e),F(1,2))==(e>=F(1,9))
    for rows,weights,e,eta in [([0,1,2],[1,1,1],0,0),([0,2,2],[1,1,1],0,F(2,3)),
                               ([0,2,2],[F(4,3),F(2,3),F(2,3)],F(1,9),F(1,2))]:
        target=[sum(w for w,i in zip(weights,rows) if i==k) for k in range(3)]
        assert sum((w-1)**2 for w in weights)==3*e
        assert F(3*sum(v*v for v in target),sum(weights)**2)-1==eta
    print('Exact rank and energy thresholds verified at both endpoints')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    source()
    budgets()
    for n in range(1,32):
        for p in range(1,n+1):
            frame(n,p)
    checks=nonzero=0
    for n,p in product(range(1,6),repeat=2):
        for x,y in product(sequence(n),sequence(p)):
            for t in (F(1,7),F(1,2),F(6,7)):
                checks+=1
                nonzero+=verify(x,y,t)
    print(checks,'weighted trials,',nonzero,'nonzero constructions,',frame.cache_info().currsize,'frame sizes')
