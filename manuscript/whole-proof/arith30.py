"""Small matrix tests of the finite trace comparison. Standard library only."""
from itertools import product
from math import gcd

I = (1,0,0, 0,1,0, 0,0,1)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def multiply(a,b):
    return tuple(a[i]*b[j]+a[i+1]*b[j+3]+a[i+2]*b[j+6]
                 for i in (0,3,6) for j in range(3))


def trace(a):
    return a[0]+a[4]+a[8]


def transvection(i,j,t):
    return tuple(x+t*(k==3*i+j) for k,x in enumerate(I))


def word(basis,w):
    a = I
    for i in w:
        a = multiply(a,basis[i])
    return a


def root(p,n):
    z = next(t for t in range(2,p) if len({pow(t,j,p) for j in range(p-1)})==p-1)
    z = pow(z,p**(n-1),p**n)
    assert pow(z,p-1,p**n)==1 and (z*z-1)%p
    return z


def check(p,depth,u):
    # Two points can be closer to each other than either is to the diagonal.
    m = p**depth
    q = m*p
    v = u+m
    z = root(p,depth+1)
    torus = [(pow(z,k,q),0,0, 0,1,0, 0,0,pow(z,-k,q)) for k in range(p-1)]
    def letters(c):
        return (transvection(0,1,1),transvection(1,2,1),transvection(2,0,c))
    left, right = letters(u), letters(v)
    count = 0
    for k in range(4):
        for w in product(range(3),repeat=k):
            a = sub(word(right,w),word(left,w))
            for t in torus:
                f = trace(multiply(a,t))
                assert f%m==0
                if k<3:
                    assert f==0
                if w==(0,1,2):
                    assert f%q==m*t[0]%q and f%q
                count += 1
    # Every first-layer representative U^a W^c V^b has identical diagonal.
    # The order U V W gives a different leading value in the same class.
    first = set()
    for a,b,c in product(range(p),repeat=3):
        x = multiply(transvection(0,1,a),transvection(2,0,c*v))
        x = multiply(x,transvection(1,2,b))
        assert x[::4]==(1,1,1)
        first.add((x[1]%p,x[5]%p,(x[6]//v)%p))
    assert len(first)==p**3
    # Evaluate four augmentation factors with a nontrivial tail. Test both
    # differences of points and the difference with the full diagonal target.
    def aug(c):
        a,b,d = letters(c)
        return tuple(sub(x,I) for x in (a,b,d,multiply(a,b),multiply(b,d),word((a,b,d),(0,1,2))))
    aa,bb = aug(u),aug(v)
    tails = ((),(1,),(2,0),(0,1,2))
    rows = 0
    for w in product(range(len(aa)),repeat=4):
        x,y = word(aa,w),word(bb,w)
        for t in tails:
            a,b = multiply(x,word(left,t)),multiply(y,word(right,t))
            # All torus powers follow by linearity on the three diagonal entries.
            assert all(x%q==0 for x in sub(b,a)[::4])
            assert all(x%(p* (u or m))==0 for x in b[::4])
            rows+=1
    # Reconstruct on longer words by summing finite differences up to order 3.
    # Evaluate the actual two traces, then reconstruct from their short values.
    def short(w):
        return sub(word(right,w),word(left,w))[::4]
    table = {w:short(w) for k in range(4) for w in product(range(3),repeat=k)}
    def reconstruct(w):
        out=(0,0,0)
        for mask in range(1<<len(w)):
            k=mask.bit_count()
            if k>3:
                continue
            # Word length six. Each subword of length k occurs with coefficient
            # sum_{j=k}^3 (-1)^{j-k} binom(6-k,j-k).
            c=(-10,6,-3,1)[k]
            a=table[tuple(i for j,i in enumerate(w) if mask>>j&1)]
            out=add(out,tuple(c*x for x in a))
        return out
    long = 0
    for w in product(range(3),repeat=6):
        assert all(x%q==0 for x in sub(short(w),reconstruct(w)))
        long+=1
    return count,len(first)*(p-1),rows,long


def two_dimensional():
    # Embed in the outer two coordinates and cancel the common middle line.
    count=0
    for p,d in product((5,7,11),(1,2,3)):
        m=p**d
        u,v=transvection(0,2,1),transvection(2,0,m)
        z=root(p,d+1)
        for k in range(p-1):
            torus=(pow(z,k,p*m),0,0, 0,1,0, 0,0,pow(z,-k,p*m))
            for a in (u,v):
                assert trace(multiply(a,torus))==trace(torus)
            assert trace(multiply(multiply(u,v),torus))-trace(torus)==m*torus[0]
            count+=1
    assert count==60
    return count


def main():
    print("Two-dimensional comparisons",two_dimensional())
    cases=[check(p,d,u) for p in (5,7,11) for d in (1,2,3)
           for u in ([0] if d==1 else [0,p])]
    print("Cases, short traces, first-layer representatives, fourth differences, reconstructions",
          len(cases),*map(sum,zip(*cases)))
    m=2*3*7*11
    deg=sum(gcd(i,m)==1 for i in range(m))
    f=next(i for i in range(1,m) if pow(11,i,m//11)==1)
    places=sum(gcd(i,m//11)==1 for i in range(m//11))//f
    assert (deg,f,places)==(120,6,2)
    r=deg//2+places
    print("Cyclotomic example with hypothetical zero class contribution",r,
          deg//2*sum(r**j for j in range(4)))


if __name__=="__main__":
    main()
