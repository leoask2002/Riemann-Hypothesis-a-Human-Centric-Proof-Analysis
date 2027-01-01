"""Compute the actual coefficient columns before testing the claimed elementary divisors.
Use pi^2=p and matrices over the rational-integer subring of the unramified base.
"""
from collections import Counter
from itertools import product
from math import comb,prod


def compositions(n,k):
    if k==1:
        yield (n,)
        return
    for a in range(n+1):
        for b in compositions(n-a,k-1):
            yield (a,)+b


def coeffs(M,N,p,q):
    # The coefficient of Y_i X^alpha is pi^h times an ordinary integer.
    size=len(M)
    for alpha in compositions(q,size):
        mult=1
        rem=q
        for a in alpha:
            mult*=comb(rem,a)
            rem-=a
        powers=[mult*prod(M[i][j]**a for i,a in enumerate(alpha)) for j in range(size)]
        for i in range(size):
            h=q-alpha[0]+(i!=0)
            yield h,[N[i][j]*powers[0]-N[i][0]*powers[j] for j in range(1,size)]


def digit(h,x,p):
    if not x:
        return 10**9,0
    while x%p==0:
        x//=p
        h+=2
    return h,x%p


def rank(rows,p):
    pivots={}
    for r in rows:
        v=list(r)
        for i,y in enumerate(v):
            c=v[i]
            if not c:
                continue
            if i not in pivots:
                pivots[i]=[(x*pow(c,-1,p))%p for x in v]
                break
            v=[(x-c*z)%p for x,z in zip(v,pivots[i])]
    return len(pivots)


def test(M,p,d):
    q=p**d
    m=len(M)-1
    # In the arithmetic specialization one may take N=M here.
    N=M
    a=M[0]
    bad=not a[0]%p
    units=[j for j in range(m) if a[j+1]%p]
    expected=[1 if not bad or j in units else q+1 for j in range(m)]
    diag=expected.copy()
    if bad:
        assert units
        for j in units[1:]:
            diag[j]=2*d+2
    original=[10**9]*m
    matrix=[]
    for h,row in coeffs(M,N,p,q):
        for j,x in enumerate(row):
            original[j]=min(original[j],digit(h,x,p)[0])
        if bad:
            r=units[0]
            for j in units[1:]:
                # Clear the pivot denominator by a unit.
                row[j]=a[r+1]**q*row[j]-a[j+1]**q*row[r]
        reduced=[]
        for x,e in zip(row,diag):
            v,c=digit(h,x,p)
            assert v>=e
            reduced.append(c if v==e else 0)
        if any(reduced):
            matrix.append(reduced)
    assert original==expected and rank(matrix,p)==m
    return not bad,len(units),tuple(sorted(diag))


def families():
    counts=Counter()
    for p,d,m in [(5,1,1),(5,1,2),(7,1,2),(5,2,2)]:
        for a in product(range(p),repeat=m+1):
            if not any(a):
                continue
            pivot=next(i for i,t in enumerate(a) if t)
            # Complete this row to an invertible matrix over the local base.
            M=[list(a)]+[[int(i==j) for j in range(m+1)] for i in range(m+1) if i!=pivot]
            for trial in range(2):
                if trial:
                    M=[[v+(-1)**(i+j)*p for j,v in enumerate(row)] for i,row in enumerate(M)]
                    M[1]=[x+3*y for x,y in zip(M[1],M[0])]
                counts[test(M,p,d)]+=1
    # Both types of improvement in the same example.
    M=[[0,1,2,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]]
    assert test(M,5,1)==(False,2,(1,4,6))
    assert test(M,5,2)==(False,2,(1,6,26))
    print(sum(counts.values())+2,'DVR matrices, including exponents (1,4,6) and (1,6,26)')


def quotient():
    # F_p[t]/(t^2) represents reduction modulo p. Include arbitrary rows,
    # repeated or zero columns, and the case e=0. Encode a+t*b by a+p*b.
    p=2
    def mul(x,y):
        return ((x%2)*(y%2)) + 2*((x//2*(y%2)+y//2*(x%2))%2)
    pairs=list(product(range(4),repeat=2))
    n=0
    for q in [1,2,4]:
        def power(x):
            return x if q==1 else x%2
        def dot(u,v):
            return mul(u[0],v[0])^mul(u[1],v[1])
        for x,y in product(pairs,repeat=2):
            predicted=mul(y[0],power(x[1]))==mul(y[1],power(x[0]))
            values=[(dot(y,tuple(map(power,v))),power(dot(x,v))) for v in pairs]
            assert predicted==all(mul(a,d)==mul(b,c) for (a,b),(c,d) in product(values,repeat=2))
            if x[1]%2==y[1]%2==0:
                assert all((mul(a,d)^mul(b,c))%2==0 for (a,b),(c,d) in product(values,repeat=2))
                if q>1:
                    assert predicted==(mul(y[1],power(x[0]))==0)
            n+=1
    print(n,'vector tests with all column pairs over dual numbers')


def projective():
    count=0
    for p in (2,3,5,7):
        points=[(x,y) for x,y in product(range(p),repeat=2) if x or y]
        for x,y in points:
            for a,b in points:
                for t in range(p):
                    assert (y*(a-t*b)-(x-t*y)*b)%p==(a*y-b*x)%p
                    count+=1
    print(count,'preserved residue tests')


def leading_products():
    # A=column 0 in a 3 by 3 permutation shear, the two unit columns
    # have first entry 1. Expand L_2^q-L_1^q with L_1=X0 and
    # L_2=X0+pi*X2. Compare the distinct positions d=1,3.
    p=5
    terms=[]
    for d in (1,3):
        q=p**d
        powers=[digit(t+1,comb(q,t),p) for t in range(1,q+1)]
        assert min(v for v,c in powers)==2*d+2
        assert [i+1 for i,(v,c) in enumerate(powers) if v==2*d+2]==[1]
        assert powers[0][1]==1
        # The remaining terms, containing X1^q, occur at q+1 or higher.
        assert q+1>2*d+2
        terms.append(((q,0),(q-1,1)))
    # Both products also contain the same two Y-factors.
    assert tuple(map(sum,zip(terms[0][0],terms[1][1])))==tuple(map(sum,zip(terms[0][1],terms[1][0])))
    # For one position, distinct monomials in the two leading forms stay distinct.
    for (a,b),(c,e) in terms:
        assert len({(a*i+c*j,b*i+e*j) for i,j in product(range(8),repeat=2)})==64
    print('Within-position separation and a cross-position collision')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    quotient()
    families()
    projective()
    leading_products()
