"""Rational controls for fixing G31 blocks before map data."""
from fractions import Fraction as F
from math import ceil, comb, factorial
from itertools import product
from g31advance27 import singer


def upper():
    # Taylor bounds with a geometric majorant for the remaining terms.
    lo=sum(F(1,factorial(i)) for i in range(15))
    hi=lo+F(16,15*factorial(15))
    assert 1+17*hi<48 and 46*4096>hi**12
    count=0
    for n in (6,9,12,15,22,24,26,28,35,50,80):
        s=F(1,10**n)
        E=tau=theta=s**6
        for G in (F(1),1+s,F(3,2),F(8),F(257),1/s**2,1/s**9):
            M=ceil(3*G/s)
            K=ceil(F(M,18))
            m=ceil(4096*M*s/3)
            b,r=divmod(M-K,m)
            assert b>0 and m<=K and m<=m+r<2*m
            assert M==K+(b-1)*m+(m+r)
            edges=comb(K,2)+(b-1)*comb(m,2)+comb(m+r,2)
            assert 2*edges<=K*(K-1)+(M-K)*(2*m-2)
            assert abs(F(edges,comb(M,2))-F(1,324))<=3000*s
            def trace(k):
                return ((1+E)/(1-E)**2*((1+theta)*(1-F(1,k))+
                         (1+E)**2*G/(k*(1-tau)))-1)
            top=trace(K)
            other=trace(m)
            assert 0<=top<=other and trace(m+r)<=other
            coeff=(1+17*hi/(1-tau))/(1-E)
            bias=(E+E**2)/(1-E)
            assert coeff<48 and (1-6*s)*top+2*bias<6*s
            assert other+2*bias+2*E/(1-E)<46/hi**12
            # In the intermediate range the fixed margin is needed.
            if n>=24:
                slack=(48-coeff)/hi**24-bias
                assert slack>0 and top<4*slack**2
            count+=1
    print(count,'ceiling, edge, trace and width budgets')
    # A block need not have a small cost. Check the aggregate directly,
    # allowing ranks to vary and one source column to be restored.
    count=0
    for v in product(((-5,),(-1,1),(4,),(-2,0,4)),repeat=4):
        labels=sum(v,())
        S=F(sum(labels),len(labels))
        u=max(labels)-S
        for L in (F(1,4),F(1),F(5)):
            R=[len(v[0])+1,len(labels)-len(v[0])]
            lost=[sum(min(L,max(S-z,0))/L for z in zlist)
                  for zlist in (v[0],sum(v[1:],()))]
            costs=[n/r for n,r in zip(lost,R)]
            assert sum(r*c for r,c in zip(R,costs))<=len(labels)*u/(L+u)
            count+=1
    print(count,'pooled label tests')


def lower():
    for p in (59,101,127,191,257,383):
        P=p+1
        N=P*P-P+1
        hist=singer(p)
        assert len(hist)==N and F(P*(hist[0]-1),P*P)==F(P-1,P)
        M=9*P*P
        K=ceil(F(M,18))
        h=P//8
        s=F(3*P,M)
        alpha=F(K,M)+F(P,1000*h)
        assert alpha<F(1,15) and alpha*M<N
        assert F(P-h,P)>=F(7,8)
        # D=2^(1000 M) gives Z>1000 M by log(2)>1/2.
        # Thus u/Z <= 1/15 * (1+P/(1000 M)) < 67/1000.
        # For any x in [1/18,67/1000], x+4x log(1/x) is increasing.
        assert F(1,15)*(1+F(P,1000*M))<F(67,1000)
        assert sum((F(11,4)**i)/factorial(i) for i in range(9))>F(1000,67)
        assert F(1,1000)+F(67,1000)*(1+4*F(11,4))+6*s<F(7,8)
        for D in (2,13,1000):
            squares=[D*D]*h+[1]*(P-h)
            metric=[1]*h+[D*D]*(P-h)
            assert {x*y for x,y in zip(squares,metric)}=={D*D}
            # Cross edge to any unstretched axis. Without the multiplier,
            # this value is smaller but the Singer directions change.
            assert F(P*squares[0],P*D*D)==1
            assert F(P,h+(P-h)*D*D)<1
        print(p,'max marked fraction',float(alpha),'strict finite failure')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    upper()
    lower()
