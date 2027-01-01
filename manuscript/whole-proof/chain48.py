"""Exact checks for the mixed-characteristic application and the twisted minors."""
from fractions import Fraction as F
from itertools import product
from math import comb, floor


def v2(x):
    assert x
    return (abs(x) & -abs(x)).bit_length()-1


def mixed(e):
    q = 2**e
    r = q+1
    # Coefficient list at X^(r-j) Y^j. L=2Y-X. Directly expand L^r-X^q L.
    a = [comb(r,j)*(-1)**(r-j)*2**j for j in range(r+1)]
    a[0] += 1
    a[1] -= 2
    # Independently form (u'N')_1 (uM)_0^q - (u'N')_0 (uM)_1^q.
    # The relevant columns are X,L and L,L. Coefficients of (uM)_1^q
    # are obtained by q successive multiplications.
    h = [1]
    for _ in range(q):
        h = [-x+2*y for x,y in zip(h+[0],[0]+h)]
    h = [-x for x in h]
    h[0] += 1
    d = [-x+2*y for x,y in zip(h+[0],[0]+h)]
    assert d == [-x for x in a]
    assert min(v2(t) for t in d if t) == v2(d[1]) == e+1
    assert all((v - (2*q if j==1 else -2*r*q if j==2 else 0)) % (4*q)==0
               for j,v in enumerate(a))
    # At a_2 = sqrt(2), beta has order e, the shifted branch leaves order 1/2.
    assert v2(1-r*r)-F(1,2) == e+F(1,2)
    assert v2(d[1])-F(1,2)-v2(r*q) == F(1,2)
    # Opposite charge on the unshifted branch.
    assert v2(2)-F(1,2)-e < 0
    # Omitting the agreement of the first rows gives a nonzero constant term.
    assert d[0] == 0 and d[0]-1 == -1


def radii():
    tested = 0
    for e in range(2,13):
        for nu in (F(1,7),F(1,3),F(1,2),F(3,5),F(6,7)):
            bs = ([nu-1] if nu<F(1,2) else [-nu] if nu>F(1,2)
                  else [F(j,2) for j in range(-1,2*e+1)])
            for b in bs:
                d = 1-nu
                limit = floor((e+1)/d)+1
                m = max(2, floor((b+1)/d)+1)
                assert m<=limit and e+1>nu+b
                if nu!=F(1,2):
                    assert m==2
                if b==e:
                    assert m==limit==2*e+3
                for n in range(3,limit+5):
                    val = (n-2)*d-nu-b
                    assert (val>0)==(n>m)
                tested += 1
    return tested


def finite():
    # F_25 = F_5[z]/(z^2-2), encoded by a+5b. Frobenius conjugates.
    def mult(x,y):
        a,b = x%5,x//5
        c,d = y%5,y//5
        return (a*c+2*b*d)%5 + 5*((a*d+b*c)%5)
    def sub(x,y):
        return (x%5-y%5)%5 + 5*((x//5-y//5)%5)
    def power(x):
        z = 1
        for _ in range(5):
            z = mult(z,x)
        return z
    K = range(25)
    times = [[mult(x,y) for y in K] for x in K]
    diff = [[sub(x,y) for y in K] for x in K]
    fr = [power(x) for x in K]
    assert all(fr[fr[x]]==x for x in K)
    # Check theta_i = det(alpha)^(5^i) (t_i - t_{i-1}^5)
    # by its four independent coefficients, including the wrapped edge.
    ngl = 0
    for a,b,c,d in product(K,repeat=4):
        det = diff[times[a][d]][times[b][c]]
        if not det:
            continue
        ngl += 1
        for i in range(2):
            x,y,z,w = (fr[a],fr[b],fr[c],fr[d]) if i else (a,b,c,d)
            u,v,l,h = (a,b,c,d) if i else (fr[a],fr[b],fr[c],fr[d])
            def minor(j,k,r,s):
                return diff[times[j][fr[s]]][times[k][fr[r]]]
            delta = fr[det] if i else det
            assert (minor(z,w,l,h),minor(x,y,l,h),minor(z,w,u,v),minor(x,y,u,v)) == (
                0,delta,diff[0][delta],0)
    assert ngl == (25**2-1)*(25**2-25)
    return ngl


def jets():
    # Inverse coordinate t_i=sum_j s_(i-j)^(p^j), truncated to total degree D.
    # Frobenius shifts both the index and the power in the difference.
    from collections import Counter
    for p in (2,3,5):
        for f in (1,2,3,5):
            for D in (1,p,p**2+1,p**4):
                def expand(i):
                    return Counter(((i-j)%f,p**j) for j in range(6) if p**j<=D)
                for i in range(f):
                    val = expand(i)
                    val.subtract((ix,p*deg) for (ix,deg) in expand(i-1) if p*deg<=D)
                    assert val == Counter({(i,1):1})
    # At f=2,m=p, theta_0^(p+1) has a t_0^p t_1^p term.
    for p in (2,3,5,7):
        assert sum((-1)**j*comb(p+1,j) for j in range(p+2)
                   if (p+1-j,p*j)==(p,p))%p == p-1


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    for e in range(2,11):
        mixed(e)
    jets()
    print('9 shifted applications, 48 series truncations, 4 leakage tests,',
          radii(),'cutoffs,',finite(),'invertible matrices over F_25')
