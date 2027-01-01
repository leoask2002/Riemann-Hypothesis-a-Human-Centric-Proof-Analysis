"""Arithmetic checks for the local coefficient orbits at fixed kernel."""
from math import gcd,lcm
from sympy import n_order,totient
from g37 import exponent,odd,phi


def split(m,p):
    r=1
    while m%p==0:
        r*=p
        m//=p
    return r,m


def small(m,p):
    r,M=split(m,p)
    units={k for k in range(m) if gcd(k,m)==1}
    subgroup={pow(p,j,M) for j in range(phi(M))}
    conjugates={k for k in units if k%M in subgroup}
    assert len(conjugates)==phi(r)*len(subgroup)
    copies=0
    remaining=set(units)
    while remaining:
        a=min(remaining)
        orbit={(a*k)%m for k in conjugates}
        assert orbit<=remaining and len(orbit)==len(conjugates)
        remaining-=orbit
        copies+=1
    assert copies*len(subgroup)==phi(M)
    assert len(subgroup)==(1 if M==1 else int(n_order(p,M)))


def count(b,p):
    r,s=split(odd(b),p)
    f=int(n_order(p,lcm(4,b//r)))
    top=p**f-1
    h=(top&-top).bit_length()-1
    J,rem=divmod(2**(h-1)*phi(s),f)
    assert rem==0 and J>0
    return s,f,h,J


def run():
    for p in (3,5,7,11,13):
        for m in range(1,151):
            small(m,p)
    tests=0
    for p in (3,5,7,11,13,17,31,97):
        for b in range(1,129):
            s,f,h,J=count(b,p)
            _,F,H,rho=count(s,p)
            u=max(0,(b&-b).bit_length()-1-H)
            assert (f,h,J)==(F*2**u,H+u,rho)
            # A synthetic modulus q=b+1 exercises the threshold expression.
            # No assertion about realization of an order-b character at that modulus.
            k=exponent(b+1,b,p,b)
            for t in (k-2,k+2):
                M=2**t*s
                assert t>=h and M%lcm(4,split(b,p)[1])==0
                order=f*2**(t-h)
                assert int(n_order(p,M))==order and int(totient(M))==J*order
                orbit_size=phi(split(b,p)[0])*order
                fibers=2*(phi(b)//phi(odd(b)))
                assert orbit_size*J*fibers==phi(b)*2**t
                tests+=1
    assert [exponent(11,5,3,b) for b in (1,5)]==[23,25]
    assert [count(b,3)[-1] for b in (1,5)]==[2,8]
    assert 2*sum(count(b,3)[-1] for b in (1,5))==20
    slopes=0
    for p in (3,5,7,11,13):
        for w in range(1,129):
            r=odd(w)
            rpower,r0=split(r,p)
            j=0
            while rpower>1:
                rpower//=p
                j+=1
            for T in (w,2*w):
                lhs=sum(2*(T//w)*(phi(b)//phi(odd(b)))*count(b,p)[-1]
                        for b in range(1,w+1) if w%b==0)
                rhs=2*(T//r)*(1+j)*sum(count(s,p)[-1] for s in range(1,r0+1) if r0%s==0)
                assert lhs==rhs
                slopes+=1
    assert 2*count(1,3)[-1]==4
    print(slopes,'increments verified')
    print('750 explicit coset partitions and',tests,'order comparisons. Example gives 20 orbits per depth.')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
