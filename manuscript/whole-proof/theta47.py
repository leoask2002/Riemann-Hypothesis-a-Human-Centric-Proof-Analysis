"""Integer and rational checks of the examples in theta47.md."""
from fractions import Fraction as F
from math import gcd


def mu(d):
    n, s = d, 1
    for i in range(2,d+1):
        if n%i == 0:
            n //= i
            if n%i == 0:
                return 0
            s = -s
    return s


def check():
    for m in range(2,151):
        weight = [0]*m
        for d in range(1,m+1):
            if m%d == 0:
                for r in range(m//d):
                    weight[d*r] += mu(d)
        assert weight == [int(gcd(t,m)==1) for t in range(m)]
    for q,gen in [(7,3),(13,2),(19,2),(31,3)]:
        log = {pow(gen,i,q):i for i in range(q-1)}
        assert len(log) == q-1 and log[q-1]%3 == 0
        # Exact reduction in Z[omega,zeta] by 1+omega+omega^2
        # and 1+zeta+...+zeta^(q-1) for each sign of psi.
        for sign in (1,-1):
            h = [[0]*q for _ in range(3)]
            for x,i in log.items():
                for y,j in log.items():
                    h[(i-j)%3][(x+sign*y)%q] += 1
            for a in range(2):
                for b in range(q-1):
                    v = h[a][b]-h[2][b]-h[a][-1]+h[2][-1]
                    assert v == (q if (a,b)==(0,0) else 0)
        a = b = 0
        mass = F(1)
        for idx in (-1,1):
            assert b-a-1 == idx
            mass *= F(q)**(b-a-2-(a-b)//3)
            a,b = b-1,a+1
        assert (a,b) == (0,0) and mass*q == 1
        ret = mass*q*F(q,q-1)**2
        assert ret != 1 and (q != 7 or ret == F(49,36))
    for n in (5,13,17,29,37,41,65,85):
        b = next(x for x in range(0,2*n*n,2) if (x*x+1)%(n*n)==0)
        lam = (b*b+1)//(n*n)
        det = 4*n*n*lam-4*b*b
        x,y = F(b,2*n*n),F(1,2*n*n)
        assert (4*n*n*x-2*b,4*n*n*y) == (0,2)
        assert (2*b*x-lam,2*b*y) == (-2*y,2*x)
        assert F(det,-4) == -1
        assert (n*n*x-F(b,2),n*n*y) == (0,F(1,2))
        # Square both sides after extracting the sign. For
        # f(w)=sqrt(1-w)*w^d the squares agree after clearing 1-w.
        s = 1 if n%8==1 else -1
        for d in range(10):
            for w in (F(1,7),F(-2,5)):
                assert (1+w)*(-w)**(2*d) == (1+w)/(1-w)*(1-w)*w**(2*d)
                assert ((-w)**d==s*w**d) == (d%2 == (n%8==5))
    print("149 sieves, 8 exact Gauss products, 4 return factors, 8 fixed points passed")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    check()
