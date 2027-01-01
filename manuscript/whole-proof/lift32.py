"""Exact checks for the modular-function repair and the two parameter comparisons."""
from fractions import Fraction as Q
from math import comb, gcd

def euler(exponents, degree):
    a = [1] + [0] * degree
    for d, v in exponents.items():
        for t in range(d, degree + 1, d):
            for _ in range(abs(v)):
                for i in (range(degree, t - 1, -1) if v > 0 else range(t, degree + 1)):
                    a[i] += a[i - t] * (-1 if v > 0 else 1)
    return a

def mul(a, b, degree):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(degree+1)]

def xcoords(a, x, degree):
    a = a[:degree+1]
    power = [1] + [0] * degree
    c = []
    for j in range(degree+1):
        t = a[j]
        c.append(t)
        for k in range(degree+1):
            a[k] -= t * power[k]
        power = mul(power, x, degree)
    assert not any(a)
    return c

def order(level, c, ex):
    return Q(level,24*gcd(level,c*c))*sum(Q(gcd(d,c)**2*b,d) for d,b in ex.items())

def theta(i,m):
    return max(0,(5*m-1-i)//7-(5 if i else 2))

def pi(i,m,r):
    return (5*r-m)//7 if i else max(0,(5*r-m+2)//7-5)

def dot(a,b):
    assert len(a)==len(b)
    return sum(t*z for t,z in zip(a,b))

def verify():
    X = {1:-3,2:1,5:-1,10:3}
    Z = {1:-5,2:5,5:1,10:-1}
    F = {25:1,50:2,1:-1,2:-2}
    assert [[order(10,c,p) for c in (1,2,5,10)] for p in (X,Z)] == [[-1,0,0,1],[-1,1,0,0]]
    tab = [[order(50,c,p) for c in (1,2,5,10,25,50)]
           for p in (X,{5*d:b for d,b in X.items()},{5*d:b for d,b in Z.items()},F)]
    assert tab == [[-5,0,0,1,0,1],[-1,0,-1,0,0,5],[-1,1,-1,1,0,0],[-4,-5,0,0,4,5]]

    N = 200
    x = [0] + euler(X,N-1)
    phi = [0]*5 + euler(F,N-5)
    assert euler(Z,N) == [1]+[5*t for t in x[1:]]
    powers = [[1]+[0]*N]
    for _ in range(10):
        powers.append(mul(powers[-1],x,N))
    coeffs = [[1,20,150,500,625],[15,305,2325,7875,10000],
              [85,1750,13525,46500,60000],[215,4475,35000,122000,160000],
              [205,4300,34000,120000,160000]]
    p = powers[5][:]
    for j,row in enumerate(coeffs):
        for l,c in enumerate(row,1):
            assert c % 5**((5*l-5+j+6)//7) == 0
            v = [powers[l][i//5] if i%5==0 else 0 for i in range(N+1)]
            p = [a-c*b for a,b in zip(p,mul(v,powers[j],N))]
    assert not any(p)
    z5 = [comb(5,i)*5**i for i in range(6)] + [0]*35
    for i in (0,1):
        for m in range(5):
            b = xcoords((powers[m] if i else mul(phi,powers[m],N))[::5],x,40)
            if not i:
                b = mul(b,z5,40)
            assert max(r for r,t in enumerate(b) if t)==5*m+(0 if i else 9)
            assert all(not t or t % 5**max(0,pi(i,m,r))==0 for r,t in enumerate(b))
            if (i,m)==(0,0):
                initial = b[1:10]
                assert initial == [1,40,794,9125,64475,286000,780000,1200000,800000]
    for m in range(1,16):
        assert theta(0,m) >= (m-4+6)//7
        assert theta(1,m)+1 >= (m-1+6)//7
    failures = [(m,r) for r in range(1,5) for m in range(1,5*r+1)
                if theta(1,m)+pi(1,m,r)<theta(0,r)+1]
    assert failures == [(m,1) for m in range(1,6)]+[(m,2) for m in range(4,9)]

    rows = [[1,1,1,2,1,0,0,0,0,0],[0,0,0,4,0,1,1,1,0,0]]
    assert all(dot(row,initial+[0])%5==0 for row in rows)
    assert xcoords(powers[3][::5],x,3)[3] == 2836265
    assert xcoords(mul(phi,powers[3],N)[::5],x,2)[2] == 64
    assert (2836265 * 64 // 5) % 5 == 2
    # Test the other order of composition without losing a digit.
    small=[]
    for m in range(5):
        v=xcoords(mul(phi,powers[m],N)[::5],x,8)[1:]+[0,0]
        assert all(dot(v,row)%5==0 for row in rows)
        small.append([t%5 for t in v[:8]])
    assert small==[[1,0,4]+[0]*5]+[[0,j,(-j)%5]+[0]*5 for j in [1,0,-1%5,3]]
    states=[]
    for m in range(8):
        v=xcoords(mul(phi,powers[m],N)[::25],x,5)[1:]
        col=[]
        for r,t in enumerate(v,1):
            z=t*5**theta(0,m)
            denom=5**(1+theta(0,r))
            assert z%denom==0
            col.append((z//denom)%5)
        assert col[3:]==[0,0]
        states.append(tuple(col[:3]))
    assert states==[(0,3,2),(3,0,2),(3,2,0),(1,1,3),(1,3,1),(4,1,0),(0,0,0),(0,0,0)]
    v=states[0]
    seen=[]
    for j in range(1,13):
        assert v not in seen and any(v)
        seen.append(v)
        assert (v[0]==v[2])==(j%3==2)
        v=tuple(sum(w*t for w,t in zip(v,row))%5 for row in zip(*states[1:4]))
    assert v==states[0] and seen[3]==tuple(3*t%5 for t in states[0])
    print('Twelve nonzero states',seen)
    cols = []
    for m in range(1,11):
        w = 5**theta(1,m)
        u = powers[m][::5]
        assert [(w*t)%5 for t in xcoords(u,x,2)[1:]] == [row[m-1] for row in rows]
        cols.append([w*t for t in xcoords(mul(phi,u,40)[::5],x,8)[1:]])
    residues = [[dot(row[:8],c)%25 for c in cols] for row in rows]
    assert residues == [[5*(a+3*b)%25 for a,b in zip(*rows)],[10*b%25 for b in rows[1]]]
    print("Corrected numerator",initial)
    print("Two rows before division, modulo 25",residues)
    a,b = Q(8,9),Q(1,9)
    slopes = [(a-1)/4,(1-a)/4-b/2,Q(3,4)-5*a/4+3*b]
    assert slopes == [Q(-1,36)]*3
    assert [sum(t*z for t,z in zip((11,6,1),row)) for row in zip(
        (-1,1,0),(1,-1,-2),(3,-5,12))] == [-2,0,0]

    # Exact dimensions in the elementary unweighted example.
    assert [comb(3*m+4,5)>100*comb(m+3,4) for m in range(1,5)] == [False]*3+[True]
    assert comb(15,5)<=100*comb(7,4)<comb(16,5)<=100*comb(8,4)
    print("Jacobi minimax exponent",slopes[0],"and horizontal interpolation minimum degree",11)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
