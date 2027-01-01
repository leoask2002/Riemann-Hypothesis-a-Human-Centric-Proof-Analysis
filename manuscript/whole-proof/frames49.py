"""Finite checks independent of the determinant proof. All prices are scaled by q."""
from itertools import combinations, permutations, product


def bounds(a,b,q,u,v,m):
    # u and v mark the source and partner. Entry zero counts singletons.
    aa=(0 if u else a[0],)+a[1:]
    A=[sum(aa[i:]) for i in range(len(a)+1)]
    B=[q*sum(b[i:]) for i in range(len(b)+1)]
    head=min(A[0],B[0])
    if v and not u:
        head=min(head,A[1]+B[1])
    C=head+sum(min(A[i],B[i]) for i in range(1,min(m,len(a)))) if m else 0
    boxes=lambda z:sum(i*t for i,t in enumerate(z,1) if i>1)
    D=min(aa[0],q*(sum(b[1:]) if v else sum(b)))+sum(a[1:])+min(boxes(a),q*boxes(b))
    return C,D


def prices():
    # Maximize total pivot cost independently over all partial permutations.
    rows=range(3)
    placements=[[(i,j) for i,j in zip(I,J)] for n in range(4)
                for I in combinations(rows,n) for J in permutations(rows,n)]
    assert len(placements)==34
    tests=0
    for z,q,u,v in product(product(rows,repeat=6),(1,2,3),range(2),range(2)):
        a,b=z[:3],z[3:]
        costs={}
        for i,j in product(rows,repeat=2):
            left=sum(a[h] for h in rows if h>=i and not (h==0 and u))
            right=q*sum(b[j:])
            choices=[left,right]
            if i==j==0 and v and not u:
                choices.append(sum(a[1:])+q*sum(b[1:]))
            costs[i,j]=min(choices)
        best=[0]*4
        for pivots in placements:
            n=len(pivots)
            best[n]=max(best[n],sum(costs[p] for p in pivots))
        for m in range(4):
            C,D=bounds(a,b,q,u,v,m)
            assert max(best[:m+1])==C<=D
            tests+=1
    for M,q in product(range(1,51),(1,2,5,9)):
        a=(0,q*M)+(0,)*(2*M-2)
        b=(0,)*(2*M-1)+(1,)
        assert bounds(a,b,q,False,False,2*M)==(2*q,3*M*q)
    return tests


def mul(a,b):
    # Binary coefficients in F2[t] modulo t^2.
    return ((a&1)*b ^ (a&2)*(b&1)) & 3


def lattices():
    # All row lattices containing t^2 O^h, h = 1,2. Adjoining t^2 O^h
    # cannot raise cost or spoil a congruence. The triangular basis at
    # height two has rows (t^a,b), (0,t^c), with deg b < c.
    for j,a,c in product(range(3),repeat=3):
        for b in range(1<<c):
            if (b<<(2-a))%(1<<c):
                continue
            yield (j,a+c),((1<<j,0),(1<<a,b),(0,1<<c))


def brute():
    # Minimize actual costs without choosing a pivot permutation or invoking Smith form.
    # In the equal-characteristic model use q=1,2 so t^(2/q) exists.
    L=list(lattices())
    assert len(L)==45
    checks=0
    for q,P in product((1,2),product(range(2),repeat=4)):
        valid={(u,v):set() for u,v in product(range(2),repeat=2)}
        for s,X in L:
            left=[]
            for a,b in X:
                if q==2:
                    a,b=mul(a,a),mul(b,b)
                left.append((mul(a,P[0])^mul(b,P[2]),mul(a,P[1])^mul(b,P[3])))
            for t,Y in L:
                # Bad singleton-singleton, singleton-tall or tall-any pair.
                bad=0
                for i,(x,y) in enumerate(left):
                    for j,(a,b) in enumerate(Y):
                        if mul(x,a)^mul(y,b):
                            bad|=4 if i else 2 if j else 1
                for (u,v),costs in valid.items():
                    if not bad & (4 if u else 6 if v else 7):
                        costs.add(s+t)
        rank=2 if P[0]*P[3]!=P[1]*P[2] else int(any(P))
        for (u,v),options in valid.items():
            frontier=[s for s in sorted(options) if not any(
                r!=s and all(x<=y for x,y in zip(r,s)) for r in options)]
            for w in product(range(3),repeat=4):
                opt=q*min(sum(x*y for x,y in zip(w,s)) for s in frontier)
                C,_=bounds(w[:2],w[2:],q,u,v,rank)
                assert opt<=2*C
                if P in [(0,0,0,0),(1,0,0,0),(1,0,0,1)]:
                    assert opt==2*C
                checks+=1
    return checks


def boundaries():
    # Exact arithmetic in Z[W]/(W^2-p) with M=I, B=I+p*z*E01.
    tests=0
    for p,e,z in product((2,3,5),range(3),(-1,0,1)):
        def times(a,b):
            return (a[0]*b[0]+p*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
        def power(a):
            x=(1,0)
            for _ in range(p**e):
                x=times(x,a)
            return x
        def add(a,b):
            return (a[0]+b[0],a[1]+b[1])
        W=(0,1)
        vals=[(0,0),(1,0),W,(1,1),(-1,2)]
        for a,b,c,d in product(vals,repeat=4):
            u,v=times(W,b),times(W,c)
            main=times(power(a),v)
            S=add(times(power(a),add(v,times((-p*z,0),d))),times(power(u),d))
            original=add(main,times(power(u),d))
            assert S[0]%p==0 and all((x-y)%p==0 for x,y in zip(S,original))
            if e:
                assert all((x-y)%p==0 for x,y in zip(S,main))
            if (a,b,c,d)==(vals[1],vals[1],vals[0],vals[1]) and not e and not z:
                assert S==W and S[1]%p
            if (a,b,c,d)==(vals[1],vals[0],vals[0],vals[1]) and e and z==1:
                assert S==(-p,0) and S[0]%(p*p)
            tests+=1
    return tests


if __name__=='__main__':
    if not __debug__:
        raise ValueError("Enable assertions")
    print(prices(),"pivot maxima,",brute(),"minimum lattice costs,",boundaries(),"ring evaluations")
