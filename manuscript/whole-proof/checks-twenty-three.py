"""Exact finite controls. None constructs the arithmetic or geometric objects."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from random import Random


def exponent():
    total=0
    for d in range(2,41):
        for ell in range(d,5*d+1):
            D=d*(ell-d+1)
            degree_sum=d*sum(range(d,ell+1))
            diff=F(degree_sum,D*(D-1)//2)-F(1,d)
            assert diff==F(2*d*d-d+1,d*(D-1))
            if ell>=2*d:
                assert diff<=F(4,ell)
            if ell==d:
                assert diff>2
            total+=1
    return total


def roundings():
    # Check the first and last stabilizer cancellation at integral orders.
    tests=0
    for m in range(2,6):
        for steps in product(range(-2,4),repeat=m):
            for e in (1,2,5):
                d=3
                total=sum(ceil(e*(F(s,3)+(d if j==0 else 0))) for j,s in enumerate(steps))-e*d
                assert total==sum(ceil(e*F(s,3)) for s in steps)
                assert 0<=total-ceil(F(e*sum(steps),3))<=m-1
                served=F(sum(steps),3)+F(2,5)
                q=max(ceil(e*served),total)
                assert q>=total and q>=e*served and q-floor(e*served)>=0
                tests+=1
        assert sum(ceil(F(1,2*m)) for _ in range(m))-ceil(F(1,2))==m-1
    return tests


def frames():
    # Synthetic weighted means. Check the exact signed identity and the budget
    # before applying monotonicity of the real logarithmic penalty.
    rng=Random(23)
    def val():
        return F(rng.randint(-37,37),rng.randint(1,6))
    strict=equal=0
    for i in range(4000):
        n=rng.randrange(1,7)
        weights=[rng.randrange(1,18) for _ in range(n)]
        def mean(values):
            assert len(values)==n
            return sum(w*x for w,x in zip(weights,values))/sum(weights)
        ask,D0,CD,A,L,E0,ga,fo,muC=[val() for _ in range(9)]
        main=D0-A*L+E0
        ds,costs,gaps,p,raises,net=([] for _ in range(6))
        for j in range(n):
            lm,E,muM=val(),val(),val()
            ht,c,rho,d,g=[abs(val()) for _ in range(5)]
            h=D0+CD+fo-muC-A*lm-d
            muN=muM-ht+ga+fo-E-c-rho
            net.append(muN-h)
            costs.append(ht+c+rho-muM+E-E0+A*(L-lm))
            ds.append(d)
            gaps.append(g)
            p.append(muN+g-h)
            raises.append(abs(val()) if i%4 else F(0))
        s=mean(net)
        assert ask-main+mean(ds)+muC-s==CD+ask-ga+mean(costs)
        H=abs(val())+max(F(0),s-muC)
        mu_min=min(muC,s-H+abs(val()))
        assert s-mu_min<=H and mu_min<=muC
        z=max(p)
        U=z-s
        def trial(a):
            top=[x+y for x,y in zip(p,a)]
            avg=mean([x+y-max(F(0),t-z) for x,y,t in zip(net,a,top)])
            residual=mean([g+max(F(0),z-t) for g,t in zip(gaps,top)])
            assert avg==z-residual
            v=max(z-H-mu_min,residual)
            assert 0<=v and z-v<=min(avg,H+mu_min)
            return v
        v=trial(raises)
        assert v<=trial([F(0)]*n)==U
        # Exact breakpoint certificate. The only extra breakpoint can be
        # the first crossing with the fixed height cap. On the remaining
        # intervals V is affine, giving convex objective by concavity of P.
        if i<500:
            tips=[x+y for x,y in zip(p,raises)]
            def given(x):
                return mean([g+max(F(0),x-t) for t,g in zip(tips,gaps)])
            def diff(x):
                return x-H-mu_min-given(x)
            def budget(x):
                return max(given(x),x-H-mu_min)
            cuts=sorted(set(tips))
            if diff(cuts[-1])>=0:
                hi=next(x for x in cuts if diff(x)>=0)
                lo=max([x for x in cuts if x<hi]+[min(cuts[0],H+mu_min)-1])
                cross=(lo*diff(hi)-hi*diff(lo))/(diff(hi)-diff(lo))
                assert diff(cross)==0
                cuts=sorted(set(cuts+[cross]))
            assert budget(cuts[0]-1)==budget(cuts[0])
            assert budget(cuts[-1]+1)==budget(cuts[-1])+1
            for x,y in zip(cuts,cuts[1:]):
                for w in (1,2,3):
                    assert 4*budget((w*x+(4-w)*y)/4)==w*budget(x)+(4-w)*budget(y)
        strict+=int(v<U)
        equal+=int(v==U)
    # Negative control from a rejected test generator. With s=0, H=1,
    # mu_min=-2, z=s+U=1 and zero raises, z-H-mu_min=2>U.
    # This is outside LatNum and shows why that premise matters.
    assert 0-(-2)>1 and 1-1-(-2)>1
    assert strict and equal
    return strict,equal


def burnside():
    # A subset of GL(2,F_2) forming a basis of the entire matrix algebra.
    def mul(x,y):
        return tuple((x[2*i]*y[j]+x[2*i+1]*y[2+j])%2 for i,j in product(range(2),repeat=2))
    def trace(x):
        return x[0]^x[3]
    group=[x for x in product(range(2),repeat=4) if (x[0]*x[3]-x[1]*x[2])%2]
    def independent(rows):
        return len({tuple(sum(w*x for w,x in zip(v,col))%2 for col in zip(*rows))
                    for v in product(range(2),repeat=len(rows))})==2**len(rows)
    basis=[]
    for x in group:
        if independent(basis+[x]):
            basis.append(x)
    assert len(basis)==4 and trace((1,0,0,1))==0
    def gram(a):
        return [[trace(mul(x,y)) for y in a] for x in a]
    assert independent(gram(basis))
    for g in group:
        inv=next(h for h in group if mul(h,g)==(1,0,0,1))
        change=[mul(mul(g,x),inv) for x in basis]
        assert gram(basis)==gram(change) and independent(change)
    return len(group)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(exponent(),"degree comparisons")
    print(roundings(),"rounded compositions")
    print(frames(),"strict and equal frame budgets")
    print(burnside(),"trace basis changes")
