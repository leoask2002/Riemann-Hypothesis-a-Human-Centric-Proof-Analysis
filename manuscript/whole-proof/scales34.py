"""Check the exact page intervals, the numerical minus bound and the real error supremum."""
from fractions import Fraction as F
from itertools import product
from decimal import Decimal as D, localcontext


def run():
    # For each exponent e, z is in [max(1,(e-1)/b),e/b]. Only its left endpoint can maximize e/z.
    cases=0
    for i in range(1,80):
        b=2+8*F(i,80*52)
        ratios=[]
        for e in range(2,500):
            lo=max(1,(e-1)/b)
            if lo<=e/b:
                ratios.append(e/lo)
                assert e>=3 and ratios[-1]<=3
                cases+=1
        assert max(ratios)==3 and ratios.count(3)==1
        assert b+1>3
    print('Page intervals',cases)
    with localcontext() as ctx:
        ctx.prec=55
        ctx.Emax=10**10
        tests=0
        primes=[3,5,7]
        sums={l:D(l).ln() for l in primes}
        # W=s/2 is tight in the positive envelope. Use exp(4W)=(Nt)^2 exactly.
        for N,t,C in product(range(1,16),range(1,20),map(D,[-4,0,1,12])):
            x=D(N*t)
            s=x.ln()
            h=sum(l*(s+sums[l])**2 for l in primes)
            bound=x*x*(3*s+max(C,0)*h)
            for n in range(N+1):
                value=3*n*t*t*s+C*(n*t)**2*h
                assert value-bound<=D('1e-39')
                if N==n==1 and C>=0:
                    assert abs(value-bound)<D('1e-39')
                tests+=1
        print('Minus comparisons',tests)
        c=0
        for h,K,C in product([1,2,3],map(D,[-10,0,10]),map(D,[-4,0,5])):
            # x^eps=h^20, no nonintegral powers. Check the variable term separately.
            a=D(h)**5
            d=D(h)**16
            cap=(2*a*max(C,0)).exp()
            values=[(C*2*a*i/60).exp() for i in range(61)]
            assert max(values)==cap
            if h>=2:
                assert (D(2).ln()+abs(C))*d.exp()+abs(K)*(8*a).exp()+cap < (D(h)**20/2).exp()
            c+=len(values)
        print('Power terms',c)


if __name__=='__main__':
    run()
