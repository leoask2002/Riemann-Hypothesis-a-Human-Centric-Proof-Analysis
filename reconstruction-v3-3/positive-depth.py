"""Bound the 19-primary saturation of circular units by split-prime reductions."""
from math import gcd, isqrt


def logs(g, m):
    table = {}
    t = 1
    while t not in table:
        table[t] = len(table)
        t = t * g % m
    return table


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


P = 19
N = 7 * 43 * P**2
l7, l43, l361 = (logs(g, m) for g, m in [(3, 7), (3, 43), (2, 361)])
assert [len(t) for t in (l7, l43, l361)] == [6, 42, 342]
tags = [None] * N
for a in range(1, N):
    if gcd(a, N) == 1:
        x = (l7[a % 7] + l43[a % 43] - 2 * l361[a % 361]) % 3
        tags[a] = (x, l361[a % 361] % 19)


def split_rows(q):
    for u in range(2, q):
        z = pow(u, (q - 1) // N, q)
        if all(pow(z, N // f, q) != 1 for f in [7, 43, 19]):
            break
    z361 = pow(z, 301, q)
    log = logs(z361, q)
    assert len(log) == 361
    l = lambda a: log[pow(a, (q - 1) // 361, q)]
    full = [[1] * 19 for x in range(3)]
    t = 1
    for tag in tags[1:]:
        t = t*z % q
        if tag is not None:
            x, y = tag
            full[x][y] = full[x][y] * (1-t) % q
    sub = [1]*19
    for a, k in l361.items():
        sub[k % 19] = sub[k % 19] * (1 - pow(z361,a,q)) % q
    full = [[l(a) for a in row] for row in full]
    sub = [l(a) for a in sub]
    for i in range(3):
        for j in range(19):
            yield [(full[(i+x)%3][(j+y)%19] - full[(i+x+1)%3][(j+y)%19]) % 361
                   for x in range(2) for y in range(19)] + [
                       (sub[(j+y)%19] - sub[(j+y+1)%19]) % 361 for y in range(18)]


def pivots(A, modulus):
    A = [list(row) for row in A]
    r = 0
    while r < min(len(A),len(A[0])):
        pair = next(((i,j) for i in range(r,len(A)) for j in range(r,len(A[0]))
                     if A[i][j] % P),None)
        if pair is None:
            break
        i,j = pair
        A[r],A[i] = A[i],A[r]
        for line in A:
            line[r],line[j] = line[j],line[r]
        s = pow(A[r][r], -1, modulus)
        A[r] = [s*a % modulus for a in A[r]]
        for i in range(r+1,len(A)):
            mult = A[i][r]
            if mult:
                for j in range(r,len(A[i])):
                    A[i][j] = (A[i][j]-mult*A[r][j]) % modulus
        r += 1
    return r,[line[r:] for line in A[r:]]


def run():
    rows = []
    tried = 0
    for k in range(2,401,2):
        q = 1+k*N
        if not prime(q):
            continue
        rows.extend(split_rows(q))
        r0, rest = pivots(rows,361)
        r1 = 0 if r0 == 56 else pivots([[a//19 for a in rr] for rr in rest],19)[0]
        print(q,r0,r1,flush=True)
        tried+=1
        if r0+r1==56 or tried==10:
            break


if __name__ == "__main__":
    run()
