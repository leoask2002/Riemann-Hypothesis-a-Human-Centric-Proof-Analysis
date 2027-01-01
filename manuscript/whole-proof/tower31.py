"""Ordinary class numbers by reduced irrational cycles. Finite descent controls."""
from math import gcd,isqrt
from itertools import product


def cycles(D):
    s=isqrt(D)
    assert s*s<D
    pool={(a,b) for b in range(1,s+1) for a in range(1,s+1)
          if (D-b*b)%(4*a)==0 and s-b<2*a<=s+b and gcd(a,b,(b*b-D)//(4*a))==1}
    lengths=[]
    while pool:
        start=a,b=next(iter(pool))
        steps=0
        while (a,b) in pool:
            pool.remove((a,b))
            steps+=1
            b=2*a*((s+b)//(2*a))-b
            assert (D-b*b)%(4*a)==0
            a=(D-b*b)//(4*a)
        assert (a,b)==start
        lengths.append(steps)
    return sorted(lengths)


def example():
    p,q=17,41
    D=p*q
    assert all(r%i for r in (p,q) for i in range(2,isqrt(r)+1))
    assert p%8==1 and q%16==9 and pow(p,(q-1)//2,q)==q-1
    assert all(pow(2,(r-1)//4,r)==r-1 for r in (p,q)) and D%16==9
    tests=[cycles(d) for d in (8,D,8*D)]
    assert tests==[[1],[5]*5+[9],[6,6,8,12]]
    assert 132**2-5**2*D==-1
    pell=[(x,y,e) for y in range(1,337) for e in (-1,1)
          if (x:=isqrt(2*D*y*y+e))**2==2*D*y*y+e]
    assert pell==[(12545,336,1)]
    assert 9*D+2*56**2==12545 and 2*3*56==336
    a,b,c=map(len,tests)
    assert 2*a*b*c==4*12
    assert 7**2-2*2**2==q and (7-3)%4==0 and p%4==1
    roots={r:[i for i in range(r) if i*i%r==2] for r in (p,q)}
    assert len(roots[p])==len(roots[q])==2
    v=[int((7+2*i)%r==0) for r in (p,q) for i in roots[r]]
    assert v[:2]==[0,0] and sum(v)==1
    assert len({tuple((i*int(t<2)+j*v[t]+k)%2 for t in range(4))
                for i,j,k in product(range(2),repeat=3)})==8
    print('Ordinary classes',a,b,c,'first biquadratic class number',12)


def norm_models():
    # Cyclic and split groups of order four have different quotients by doubles.
    for sizes,expected in [((4,),2),((2,2),4)]+[((2**j,),2) for j in range(1,12)]:
        group=list(product(*(range(n) for n in sizes)))
        doubles={tuple((2*x)%n for x,n in zip(v,sizes)) for v in group}
        assert len(group)==len(doubles)*expected
    # Quotient of a cyclic Galois group vs a two-generator one.
    for p in (2,3,5):
        for k in range(1,5):
            assert sum((p*i)%p**k==0 for i in range(p**k))==p
        assert sum((p*i)%p==(p*j)%p==0 for i,j in product(range(p),repeat=2))==p**2
    # Short F2 chains with identity above the last stage. Enforce the
    # codimension-one condition on composites, not on the single maps alone.
    def maps(a,b):
        for cols in product(range(2**b),repeat=a):
            out=[]
            for v in range(2**a):
                x=0
                for i,c in enumerate(cols):
                    if (v>>i)&1:
                        x^=c
                out.append(x)
            yield out
    counts=[0,0,0]
    for a,b,d in product(range(4),range(3),range(3)):
        for f in maps(b,a):
            for g in maps(d,b):
                if len(set(f))*2<2**a or len(set(g))*2<2**b:
                    continue
                image={f[i] for i in g}
                if len(image)*2<2**a:
                    counts[2]+=1
                    continue
                attains=(len(image)==2**d and a==d+1) or (len(set(g))==2**d and b==d+1)
                assert max(a,b,d)==d+int(attains)
                counts[int(attains)]+=1
    assert min(counts)>0
    print('Maximum d, d+1, invalid composite',counts)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    example()
    norm_models()
