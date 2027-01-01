"""Exact checks for loss-nineteen.md. All log enclosures are rational."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


@lru_cache(None)
def log_bounds(x):
    assert x>=1
    z=(x-1)/(x+1)
    # atanh series, remaining terms bounded by a geometric sum.
    s=sum(2*z**j/j for j in range(1,130,2))
    return s,s+2*z**131/(131*(1-z*z))


def check():
    vals=list(map(F,[0,1,2,3,5]))
    heights=[F(1,2),F(1),F(2),F(3),F(5)]
    trials=equal=0
    for u,h,y in product(vals,heights,[F(1,j) for j in range(1,7)]):
        a,b=log_bounds(1/y)
        assert a+y-1>=0
        if u:
            l,r=log_bounds(1+h/u)
            if y*(1+h/u)==1:
                assert (y-1)*u+y*h==0 and (a,b)==(l,r)
                equal+=1
            else:
                assert u*r < (y-1+a)*u+y*h
        else:
            assert y*h>0
        trials+=1
    mixes=0
    for k,c,P,K3,K7,A,I in product([F(4),F(7)],vals,vals,[-2,1],[-1,2],vals,[-3,0,1,6]):
        w=c*(1+k*A)
        D=(1+w)*P-w*I
        L=c*I+K7
        M=c*P+K7
        assert D+L+k*A*(K3+L)==P+M+k*A*(K3+M)
        mixes+=1
    for x,b,q in product(heights,heights,vals):
        y=1/(1+x)
        l,r=log_bounds(1+x)
        assert (r+y-1)*q+y*x*b<l*(q+b)
    a,b=log_bounds(F(12,5))
    l,r=log_bounds(F(2))
    assert F('2.4505')<F('2.8')*a<=F('2.8')*b<F('2.4515')
    assert F('3.5355')<F('2.8')*a/r<=F('2.8')*b/l<F('3.5365')
    assert 0+2==1+1 and 0+2*(1+4*(l-F(1,2)))>1+(1+4*(r-F(1,2)))
    print(trials,"tangents including",equal,"contacts,",mixes,"mixed substitutions,",
          len(vals)*len(heights)**2,"savings and two log bases")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    check()
