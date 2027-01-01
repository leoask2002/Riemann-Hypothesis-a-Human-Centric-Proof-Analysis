"""Exact small controls for ranks-twenty-four.md, plus companion window tests."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as words, product
from math import log, pi
from cmath import exp


def replace(word,m):
    t=max(word)
    if t<=m:
        return [m]*len(word)
    spend=len(word)*t-sum(word)
    w=[t]*len(word)
    for i in range(len(w)-1):
        cost=min(spend,t-m)
        spend-=cost
        w[i]-=cost
    return w


def recurrence(caps):
    a=[caps[0]]
    for b in caps[1:]:
        a.append(min(b,1+a[-1]))
    assert a==[min(caps[i]+j-i for i in range(j+1)) for j in range(len(a))]
    return a


def hull(a):
    def s(l,r):
        return F(a[r]-a[l],r-l)
    v=[]
    for i in range(len(a)):
        while len(v)>1 and s(v[-2],v[-1])<=s(v[-1],i):
            v.pop()
        v.append(i)
    c=[a[0]]
    for l,r in zip(v,v[1:]):
        c.extend(a[l]+(i-l)*s(l,r) for i in range(l+1,r+1))
    for i,x in enumerate(c):
        assert x==max([a[i]]+[a[l]+s(l,r)*(i-l)
                             for l in range(i) for r in range(i+1,len(a))])
    return c


def score(c,m,x):
    return m*c[0]+sum((b-a)*v for a,b,v in zip(c,c[1:],x))


def profiles():
    count=0
    for n in range(1,7):
        for q in range(1,5):
            for prefix in words(range(q+1),n):
                a=recurrence(list(prefix)+[q])
                if a[-1]!=q:
                    continue
                c=hull(a)
                assert all(b>=a for a,b in zip(c,c[1:]))
                assert all(x+z<=2*y for x,y,z in zip(c,c[1:],c[2:]))
                count+=1
    print("rank profiles",count)


def counts():
    # Enumerate targets independently of the formula, using strict thresholds.
    cases=0
    for n in range(1,5):
        for q in range(1,4):
            targets=list(words(range(4),q))
            freqs=[tuple(sum(v<u for v in t) for u in range(1,5)) for t in targets]
            for p in words(range(q+1),n):
                a=recurrence(list(p)+[q])
                if a[-1]!=q:
                    continue
                c=hull(a)
                for x in words(range(4),n):
                    cap=[a[sum(v<u for v in x)] for u in range(1,5)]
                    best=min(sum(t) for t,f in zip(targets,freqs) if all(i<=j for i,j in zip(f,cap)))
                    assert best==score(a,0,x)>=score(c,0,x)
                    cases+=1
    print("enumerated target minima",cases)


def pooling():
    cases=0
    samples=list(words(range(-1,5),3))
    a=[j//2 for j in range(7)]
    c=hull(a)
    for m in [0,1]:
        for u,v in product(samples,repeat=2):
            x=sorted(max(m,i) for i in u+v)
            w=sorted(replace(u,m)+replace(v,m))
            assert all(sum(w[:j])<=sum(x[:j]) for j in range(7))
            assert score(a,m,x)>=score(c,m,x)>=score(c,m,w)
            cases+=1
    x=[F(1,2)]*2+[2]*4
    w=[0,1]+[2]*4
    for k in [0,6]:
        aa=[j//2 for j in range(7+k)]
        t=[0]*(k//2)+[F(1,2),2,2]
        xx=[0]*k+x
        assert all(sum(i<u for i in t)<=aa[sum(i<u for i in xx)] for u in [0,F(1,2),1,2,3])
        assert score(aa,0,[0]*k+w)==5>sum(t)==score(aa,0,xx)
    assert recurrence([0,2,3,4,4])==[0,1,2,3,4]
    print("pooled comparisons",cases,"and both raw-increment failures")


def nullities():
    n=0
    for p,q in [(3,2),(3,3),(4,2)]:
        for sizes in product(range(1,5),repeat=2):
            for ranks in product(*(range(min(k,p)+1) for k in sizes)):
                e=sum(sizes)-sum(ranks)
                if 4*e>sum(sizes):
                    continue
                for drop in product(*(range(k+1) for k in sizes)):
                    r=q-max(0,max(a-b for a,b in zip(ranks,drop))-(p-q))
                    assert sum(max(0,a-b-p+r) for a,b in zip(sizes,drop))<=e
                    assert sum(max(0,a-p+r) for a in sizes)<=e+sum(drop)
                    n+=1
    print("nullity comparisons",n)


def windows():
    # g(t)=1 on [1,4], zero elsewhere. Primitives in logarithmic measure.
    def integral(a,b):
        return max(0,log(min(b,4)/max(a,1)))
    for i in range(1,64):
        x=i/8
        assert integral(x,2*x)==integral(2*x/2,2*x)
    for s in [1,1+2j,0.2+0.5j,2+3j]:
        b=(1-exp(-s*log(2)))/s
        a=(exp(s*log(2))-1)/s
        assert abs(a-exp(s*log(2))*b)<1e-12
        # Missing initial interval for the forward average on [1,infinity).
        correction=(exp(s*log(2))-1-s*log(2))/(s*s)
        assert abs(correction)>1e-5
    assert abs(exp(2j*pi)-1)<1e-12
    print("window identities and boundary controls")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    profiles()
    counts()
    pooling()
    nullities()
    windows()
