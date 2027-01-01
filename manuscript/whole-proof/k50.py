"""Compare exact coefficient expansions to the first-row formula in k50.md."""
from itertools import product
from math import comb, inf
from random import Random


def val(x,p):
    """Valuation in units of w for an integer. The scalar w satisfies w^2 = p."""
    if not x:
        return inf
    e=0
    while x % p == 0:
        x //= p
        e+=2
    return e


def drop(A,i,j):
    return [row[:j]+row[j+1:] for k,row in enumerate(A) if i!=k]


def det(A):
    if not A:
        return 1
    return sum((-1)**j*x*det(drop(A,0,j)) for j,x in enumerate(A[0]))


def powers(n,q):
    if n==1:
        yield (q,),1
    else:
        for i in range(q+1):
            for tails,c in powers(n-1,q-i):
                yield (i,)+tails,comb(q,i)*c


def check(A,p,d,B=None):
    # Clear the unit determinant of B to use N=adj(B).
    if B is None:
        B=A
    assert all((x**(p**d)-y)%p==0 for a,b in zip(A,B) for x,y in zip(a,b))
    n=len(A)
    I=range(n)
    D=det(B)
    if D%p==0:
        return
    N=[[(-1)**(i+j)*det(drop(B,j,i)) for j in I] for i in I]
    def act(V):
        return [sum(V[k]*N[k][j] for k in I) for j in I]
    for i in I:
        assert act(B[i])==[D*int(i==j) for j in I]
    q=p**d
    actual=inf
    for expts,c in powers(n,q):
        # Direct multinomial expansion, retaining all columns before valuation.
        L=[c]*n
        for i,t in enumerate(expts):
            for k in I:
                L[k]*=A[i][k]**t
        for j,x in enumerate(act(L)):
            wexp=sum(expts[1:])+int(j==0)-1
            if expts[0]==q and j==0:
                x-=D
            actual=min(actual,wexp+val(x,p))
    R=act([x**q-y for x,y in zip(A[0],B[0])])
    a=min(val(x,p)-int(j>0) for j,x in enumerate(R))
    units=[k for k,x in enumerate(A[0]) if x%p]
    b=2*d
    if len(units)==1:
        b+=1+min(val(A[i][units[0]],p) for i in range(1,n))
    expected=min(a,q-1,b)
    assert actual==expected,(A,p,d,actual,expected)
    return (len(units),a==expected,q-1==expected,b==expected)


def run():
    count=0
    modes=set()
    for p,d,n in [(5,1,2),(5,2,2),(7,1,2),(7,2,2),(5,1,3),(5,2,3)]:
        entries=(0,1,-1,p,p*p) if n==2 else (0,1)
        for flat in product(entries,repeat=n*n):
            A=[flat[i*n:i*n+n] for i in range(n)]
            mode=check(A,p,d)
            if mode:
                modes.add(mode)
                count+=1
    assert {x[0] for x in modes}=={1,2,3}
    assert all(any(mode[i] for mode in modes) for i in range(1,4))
    assert any(sum(mode[1:])>1 for mode in modes)
    assert count==1052 and len(modes)==6
    print(count,'invertible cases and',len(modes),'patterns of support size and minimizing terms')

    # Vary the second matrix freely under the congruence alone. Such
    # pairs need not be images of the same Witt matrix.
    r=Random(2)
    count=0
    for n,p,d in [(2,5,1),(2,7,1),(2,5,2),(3,5,1),(3,5,2),(4,5,1)]:
        for _ in range(250):
            M=[[r.randrange(-p,p) for _ in range(n)] for _ in range(n)]
            B=[[a**(p**d)+p**r.randrange(1,6)*r.randrange(-1,2) for a in row] for row in M]
            if check(M,p,d,B):
                count+=1
    assert count==1154
    print(count,'invertible pairs with the second matrix varied under the congruence')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
