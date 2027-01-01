"""Exact margin certificates plus a floating-point diagnostic on the pre-exponential terms."""
from math import log, log1p, exp
from itertools import product


def upper(e,n,N,m,D):
    d = n*N
    a = N*log(D)+d*log(d)
    r = N*log(N)+2*a
    # log((2R+1)^d + 1), without exponentiating a large positive value
    z = d*(r+log(2+exp(-r)))
    original = (1+d*N)*a + (z+log1p(exp(-z)))*d*N*(m+1)
    coarse = 12*(m+1)*d**3*N*log(2*D*d)
    loss = 2*(m+1)*d*N+2*m
    return [(x+loss)/log(2*D) for x in (original,coarse)]


def test():
    assert 10**3<2**10 and 2*10>2**4
    assert 12*4*10**4*13//3+2*(2*4*10**2+6)<2**21
    assert 12*4*10**4*4>2**20
    assert 20<6**2 and 6*20>6**2
    assert 12*4*20**3*10*3+1606<4**12
    assert 12*4*20**3*10*2>4**11
    assert 3*(20*201+51*20**2*10*4)+1606<4**11
    assert 20**40>6**66 and 66*20**2*10*4>4**10
    exact,coarse = upper(1,2,10,3,3)
    assert 4**10<exact<4**11<coarse<4**12
    print("normalized endpoint",exact,coarse)
    count = admissible = 0
    for e,n,D in product(range(1,8),[1,2,3,4,6,8,80],[1,2,3,5,23,10**14]):
        for N,m in product(range(1,4*e+7),range(2*e+2)):
            exact,coarse = upper(e,n,N,m,D)
            assert exact<=coarse<=(2*e*n)**21
            count+=1
            if n>=2 and D>=3:
                assert exact<=(2*e*n)**11 and coarse<=(2*e*n)**12
                admissible+=1
    print(count,'scalar cases,',admissible,'with stronger lower bounds')


if __name__=='__main__':
    if not __debug__:
        raise ValueError("Enable assertions")
    test()
