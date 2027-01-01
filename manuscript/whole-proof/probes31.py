"""Exact controls for ordered words, integral values, and finite support counting."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import comb
from arith30 import I, multiply, root, sub, trace, transvection, word


def diag(a,b,c):
    return (a,0,0,0,b,0,0,0,c)


def tail(p):
    q=p**2
    z=root(p,2)
    a=z%p
    powers=[diag(pow(z,i,q),1,pow(z,-i,q)) for i in range(p-1)]
    U=word([transvection(0,1,q),transvection(1,2,q),transvection(2,0,q),
            diag(1+p,pow(1+p,-1-a,q),pow(1+p,a,q))],range(4))
    assert U[1] and U[5] and U[6]
    conj=[multiply(multiply(t,U),powers[-i]) for i,t in enumerate(powers)]
    for n in range(1,p+2):
        A=word(conj,[i%(p-1) for i in range(n)])
        vals=[trace(multiply(sub(A,I),t))%q for t in powers]
        assert vals==[p*n*(pow(z,i,q)-(1+a)+pow(z,1-i,q))%q for i in range(p-1)]
        assert vals[:2]==[0,0] and bool(vals[2])==(n%p!=0)
    # With p-torsion in a quotient, (T-1)^2 may kill a nonconstant function.
    v=list(range(p))
    diff=lambda w:[(y-x)%p for x,y in zip(w,w[1:]+w[:1])]
    assert diff(v)==[1]*p and diff(diff(v))==[0]*p
    assert (pow(z,-1,p)-z)%p
    # Equality of the t and a,ta tests determines the same inversion throughout.
    signatures={}
    for t,x,y in product(range(1,p),repeat=3):
        if t*t%p==1:
            continue
        sig=tuple((1+i+pow(i,-1,p))%p for i in [t,x,t*x,y,t*y])
        old=signatures.setdefault(sig,(t,x,y))
        assert (t,x,y) in (old,tuple(pow(i,-1,p) for i in old))


def cubes(p):
    # In order U W V a single block always has the same diagonal.
    # Every cube varies the U, W, V exponents in different blocks.
    z=root(p,2)
    totals=0
    for depth in (1,3):
        m=p**depth
        for seed in range(4):
            A=[transvection(0,1,1),transvection(2,0,m),transvection(1,2,1)]
            B=[sub(a,I) for a in A]
            assert all(multiply(b,b)==(0,)*9 for b in B)
            # Trace through degree three from matrix-unit products.
            terms=[]
            for ids in combinations(range(9),3):
                coeff=word(B,[i%3 for i in ids])[::4]
                if any(coeff):
                    assert sum(coeff)==m
                    terms.append((*ids,coeff.index(m)))
            counts=[0]*3
            for x,y,w in product(range(p),repeat=3):
                e=(x,seed,seed,seed,seed,y,seed,w,seed)
                u=I
                for j in range(0,9,3):
                    one=multiply(multiply(transvection(0,1,e[j]),transvection(2,0,m*e[j+1])),
                                 transvection(1,2,e[j+2]))
                    assert one[::4]==(1,1,1)
                    u=multiply(u,one)
                lead=[0]*3
                for i,j,k,l in terms:
                    lead[l]+=e[i]*e[j]*e[k]
                assert all((v-1-m*a)%(m*p)==0 for v,a in zip(u[::4],lead))
                for h in range(3):
                    t=(pow(z,h,p),1,pow(z,-h,p))
                    value=sum((v-1)*b for v,b in zip(u[::4],t))
                    assert value%m==0
                    counts[h]+=bool((value//m)%p)
                    totals+=1
            # Every restriction has a nonzero xyz coefficient from positions 0,5,7.
            assert min(counts)>=(p-3)*p*p and 5*min(counts)>=2*p**3
    return totals


def rank(vectors,p):
    basis={}
    for v in vectors:
        x=[a%p for a in v]
        for j in range(len(x)):
            if not x[j]:
                continue
            if j not in basis:
                inv=pow(x[j],-1,p)
                basis[j]=[(a*inv)%p for a in x]
                break
            x=[(a-x[j]*b)%p for a,b in zip(x,basis[j])]
    return len(basis)


def supports(p):
    # Nonintegral X=y/p. In Y=pX the four polynomials are Y,Y+1,Y-1,pY.
    # With k monic factors the product module has basis 1,Y,...,Y^k,
    # plus pY^(k+1) if the scaled factor is present. Nested monics give
    # a triangular basis. The last generator comes from the full product.
    pool=range(16)
    candidates={}
    for mask in pool:
        k=(mask&7).bit_count()
        def vector(S):
            coeff=[1]
            for j,(a,b) in enumerate([(1,0),(1,1),(1,-1),(p,0)]):
                if S>>j&1:
                    coeff=[a*x+b*y for x,y in zip([0]+coeff,coeff+[0])]
            coeff+=[0]*(5-len(coeff))
            if mask&8:
                assert coeff[k+1]%p==0
                coeff[k+1]//=p
            return coeff
        vectors={S:vector(S) for S in pool if not S&~mask}
        choices=[]
        for S,v in vectors.items():
            outside=[u for T,u in vectors.items() if T&~S]
            if rank(outside+[v],p)>rank(outside,p):
                choices.append(S)
        candidates[mask]=choices
        assert rank([vectors[S] for S in choices],p)==len(choices)<=mask.bit_count()+1
        for y in range(p):
            X=Q(y,p)
            vals=[p*X,p*X+1,p*X-1,p*p*X]
            assert all(v.denominator==1 for v in vals)
            actual=sum(1<<j for j,v in enumerate(vals) if v%p)
            assert actual&mask in choices
    for mask in pool:
        for smaller in pool:
            if not smaller&~mask:
                assert all(S&smaller in candidates[smaller] for S in candidates[mask])
    # Reducing coefficients of pX before evaluating at 1/p loses a nonzero value.
    assert p%p==0 and (p*Q(1,p))%p==1


def sampling():
    base=401*Q(11,4)*Q(7,10)**20
    assert base<Q(89,100) and 2*base**18<1
    for p in [18,36,54,72]:
        m=20*p
        assert Q(400,4*m)<=Q(5,18)<Q(1,2)
        miss=Q(comb(5*m-3*m//2,m),comb(5*m,m))
        assert miss<=Q(7,10)**m
        assert 2*comb(20*m+p,p)*miss<1
    d=62
    short=sum(d**i for i in range(4))
    assert 60*short==14534100
    assert 3*min(short,360*(d+1))+1+2*2==68045


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    sampling()
    for p in [5,7,11]:
        tail(p)
        supports(p)
        print(p,cubes(p),'normalized trace checks')
