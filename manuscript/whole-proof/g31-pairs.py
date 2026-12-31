"""Shared-start local products, using direct expansion over Z[sqrt(p)]."""
from pathlib import Path
from runpy import run_path

test = run_path(str(Path(__file__).with_name("g31-smith-independent.py")))
mul, sub, val, power, smith = [test[k] for k in ("mul","sub","val","power","smith")]
zero = (0,0)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scalar(p,n):
    # w^n for nonnegative n
    return (0,p**(n//2)) if n%2 else (p**(n//2),0)


def linear_keys(B,q,p):
    n = len(B)
    forms = [[(x,0) if i==0 else (0,x) for i,x in enumerate(col)] for col in zip(*B)]
    powers = [power(f,q,p) for f in forms]
    keys = []
    for c in range(1,n):
        f = {}
        for b in range(n):
            for alpha in powers[0].keys() | powers[c].keys():
                v = sub(mul(forms[c][b],powers[0].get(alpha,zero),p),
                        mul(forms[0][b],powers[c].get(alpha,zero),p))
                if v != zero:
                    f[b,alpha] = v
        keys.append(f)
    return keys


def matrix(B,p,i,j):
    # Keep distinct Y letters at the two positions. X is shared.
    left,right = (linear_keys(B,p**d,p) for d in (i,j))
    m = len(left)
    mat = {}
    for a,f in enumerate(left):
        for c,g in enumerate(right):
            for (b,alpha),v in f.items():
                for (r,beta),u in g.items():
                    key = b,r,tuple(x+y for x,y in zip(alpha,beta))
                    row=mat.setdefault(key,[zero]*(m*m))
                    row[m*a+c]=add(row[m*a+c],mul(v,u,p))
    return [mat[k] for k in sorted(mat)]


def expected(p,i,j,t,m):
    u,v=2*i+2,2*j+2
    a=[1]+[u]*(t-1)+[p**i+1]*(m-t)
    b=[1]+[v]*(t-1)+[p**j+1]*(m-t)
    orders=[x+y for x in a for y in b]
    for c in range(1,t):
        orders[c]+=min(p**i-2*i-1,4*i+2)
        for r in range(c+1,t):
            orders[m*c+r]+=min(p**i-2*i-1,2*i+1)
    return sorted(orders)


def check(p,i,j,t,m):
    # U_0=wX_1, U_1=X_0, U_c=X_0+wX_c for 2 ≤ c ≤ t, else wX_c.
    B=[[0]+[int(c<=t) for c in range(1,m+1)],[1]+[0]*m]
    B.extend([[int(b==c) for c in range(m+1)] for b in range(2,m+1)])
    assert abs(test["det"](B))==1
    rows=matrix(B,p,i,j)
    actual=smith(rows,p)
    assert actual == expected(p,i,j,t,m), (p,i,j,actual)
    if t>=2:
        # Clear the unequal denominators q_i w^3 and q_j w^3 in the normalized difference.
        raw = min(val(sub(sub(r[1],r[0]),mul(scalar(p,2*(j-i)),sub(r[m],r[0]),p)),p)
                  for r in rows)
        gain=raw-(2*j+3)
        assert gain == min(p**i-2*i-1,2*i+1)
    else:
        gain=None
    mode = "odd" if i%2 and j%2 else "algebra only"
    print(f"{mode} p={p} d=({i},{j}) t={t} m={m} rows={len(rows)} extra={gain} Smith={actual}")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for case in [(5,1,2,1,2),(5,1,2,2,2),(7,1,2,2,2),(11,1,2,2,2),
                 (5,1,2,2,3),(5,1,2,3,3),(7,1,2,3,3),(5,2,3,2,2),
                 (5,1,3,2,2),(7,1,3,2,2),(5,1,3,3,3),(5,1,3,2,3)]:
        check(*case)
