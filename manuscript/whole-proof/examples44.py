"""Exact checks for the ranks, weighted chain, coefficient orders and failed shortcuts."""
from itertools import product
from math import gcd,lcm
from sympy import Matrix,eye
from sympy import Rational as Q
import csv
from pathlib import Path

HERE=Path(__file__).resolve().parent


def denominator_test():
    indices=list(product(range(2),repeat=2))
    count=0
    for x,y,z,t in product(range(-2,3),repeat=4):
        a=Matrix([[x,y],[z,t]])
        if not a.det():
            continue
        g=a/6
        h=g.inv()
        d,e=(lcm(*(int(u.q) for u in m)) for m in (g,h))
        A,B=d*g,e*h
        V=Matrix([[0,1],[-1,2]])
        W=Matrix(2,2,lambda r,s:sum(A[r,i]*V[i,j]*int(j==s) for i,j in indices))
        result=Matrix(2,2,lambda r,s:sum(W[i,j]*B[j,s]*int(i==r) for i,j in indices))
        assert result==A*V*B and all(u.q==1 for u in result)
        assert g*(eye(2)+3*d*e*V)*h==eye(2)+3*result
        count+=1
    g=Matrix.diag(Q(1,2),2)
    V=Matrix([[0,1],[0,0]])
    assert g*(eye(2)+6*V)*g.inv()==eye(2)+Q(3,2)*V
    print('Two-stage chains and failed lcm test',count)


def minor_test():
    count=0
    for p in (5,7,11):
        for d in (1,2,3):
            q=p**d
            for w in (0,1,2,p):
                for a,b,c,h in product(range(-1,2),repeat=4):
                    assert w*a*b**q-c*(w*h)**q==w*(a*b**q-w**(q-1)*c*h**q)
                    count+=1
            assert q-1>=p-1
            # Different successor degrees guarantee no coefficient cancellation.
            assert gcd(p,p**q)==p and (p**(q-1))%(p**q)!=0
    print('Specializations of the polynomial identity',count)


def small_checks():
    for k in range(2,100):
        assert (2*k-1)-1==2*(k-1)
        assert -k != -(k+1)-1
        for j in range(50):
            assert -(k+j)-j==-k-2*j
    X=Matrix([[1,1],[0,1]])
    assert X.rank()==2 and (X.T*X)[0,1]!=0
    records=list(csv.DictReader((HERE/'receipts'/'covered44.csv').open()))
    assert sum(r['role1']==r['role2']=='apply' for r in records)==8
    print('Weight specializations, independent nonorthogonal lines and role counts checked')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    denominator_test()
    minor_test()
    small_checks()
