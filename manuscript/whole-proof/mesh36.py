"""G31 rounding certificate. All coordinates scaled by the sum of the ranks."""
from itertools import product,combinations
from fractions import Fraction as Q
from functools import cache


@cache
def f(u):
    return Q(u,1+u)


def run():
    n=5
    cases=strong=0
    grid=range(n+1)
    for count in range(1,n+2):
        for S in combinations(grid,count):
            marks=sorted({0,*S,n})
            g=max(b-a for a,b in zip(marks,marks[1:]))
            for D,y in product(grid,grid):
                m=max(0,y-D)
                Y=max((v for v in S if v<=y),default=S[0])
                M=min(v for v in S if v>=Y-D)
                assert Y-D<=M<=Y and max(abs(y-Y),abs(m-M))<=g
                for A,beta,(p,q) in product(range(4),range(4),[(1,1),(1,2),(1,3),(2,5)]):
                    d=A-beta
                    if d<=0 and y!=n:
                        continue
                    t,T=(m,M) if d>0 else (y,Y)
                    c=d*(p*y+(q-p)*t)
                    C=d*(p*Y+(q-p)*T)
                    u=q*A*y-c
                    U=q*A*Y-C
                    L=q*beta+2*max(d,0)*(q-p)
                    assert 0<=min(u,U) and C-c<=q*abs(d)*g and u-U<=L*g
                    if d>0 and S[0]==0 and S[-1]==n:
                        a=y-Y
                        assert C-c<=d*((q-p)*g-q*a)
                        assert u-U<=q*beta*a+d*(q-p)*g
                        strong+=1
                    B=(y+D)%3
                    base=q*B
                    shift=(q-p)*(D%3)
                    assert f(base+shift+u)-f(base+shift+U)<=f(base+L*g)-f(base)
                    cases+=1
    print('G31 rounding trials',cases,'with endpoints and positive cost',strong)
    assert (cases,strong)==(69552,13824)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
