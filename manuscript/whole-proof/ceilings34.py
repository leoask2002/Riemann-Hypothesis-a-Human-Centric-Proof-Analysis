"""Exact ceiling checks for the second rank-cutoff comparison."""
from fractions import Fraction as F
from itertools import product
from math import ceil

def ceil_root(n, d):
    lo,hi=0,1
    while hi**d<n:
        hi*=2
    while lo+1<hi:
        j=(lo+hi)//2
        if j**d<n:
            lo=j
        else:
            hi=j
    assert (hi-1)**d<n<=hi**d
    return hi

def check():
    count=0
    branches=set()
    for r,A,E,lam in product((2,4,6),(1,2,4),range(1,51),(F(1),F(3,2),F(5,2),F(7))):
        C=max(2,(2*A)**(r+1))+1
        b=E/lam**(r+1)
        m=ceil(C*max(1,b))
        D=ceil_root(A**(r+1)*E*m**r,r+1)
        assert m*lam>=C and m*lam**(r+1)>=C*E and D<m*lam
        branches.add((b>1,b==1,m!=C*max(1,b)))
        count+=1
    assert len(branches)==4
    # With C=1 and E=lambda=A=1 the required strict comparison fails.
    assert ceil_root(1,3)==1
    print(count,'two-ceiling tests including all four rounding cases')

if __name__=='__main__':
    check()
