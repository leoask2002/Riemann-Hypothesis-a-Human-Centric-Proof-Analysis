"""Exact, finite checks for the historical comparison. Python 3.9+, standard library."""
from math import comb, prod, gcd
from itertools import combinations, product

data = ((5, 2, 1), (7, 4, 1), (11, 2, 2), (13, 10, 1))
q = (12, -8, -1, 1)
radius = 4

def jet(c, x, a=0):
    return sum(comb(j, a) * c[j] * x**(j-a) for j in range(a, len(c)))

def admits(c, tests):
    return all(jet(c, r, a) % p**(z-a) == 0
               for p, r, z in tests for a in range(z))

def cost(c):
    return sum(abs(v) * radius**j for j, v in enumerate(c))

def agreement(x, tests):
    return prod(p**z for p, r, z in tests if (x-r) % p == 0)

def index(tests):
    return prod(p**(z*(z+1)//2) for p, r, z in tests)

def search(left, j=3, suffix=()):
    if j < 0:
        if any(suffix) and admits(suffix, data):
            yield suffix
        return
    weight = radius**j
    bound = left // weight
    for v in range(-bound, bound+1):
        yield from search(left - weight*abs(v), j-1, (v,) + suffix)

def check():
    assert __debug__, 'Run without -O'
    simple = [(p, r, 1) for p, r, z in data]
    assert index(simple) == 5005 and index(data) == 605605
    assert cost(q) == 124 and admits(q, data)
    assert set(search(124)) == {q, tuple(-a for a in q)}
    print('All nonzero admissible polynomials of degree at most 3 and cost at most 124 are Q and -Q.')
    print('x   Q(x)  simple  weighted  forced')
    for x in range(-radius, radius+1):
        v, u, w = jet(q,x), agreement(x,simple), agreement(x,data)
        assert v == (x-2)**2 * (x+3) and v % w == 0 and abs(v) <= cost(q)
        assert (w > cost(q)) == (v == 0)
        print(f'{x:2} {v:5} {u:7} {w:9}  {w > cost(q)}')
    assert agreement(2, simple) == 55 and agreement(2, data) == 605
    assert agreement(-3, data) == 455 and agreement(4, data) == 7
    # Strict inequality matters. A constant 5 satisfies the condition but never vanishes.
    assert admits((5,), [(5,0,1)]) and agreement(0, [(5,0,1)]) == cost((5,)) == jet((5,),0)
    # Multiple independent vectors. Raise to the power n-s+1 to avoid rounding.
    n, s, M = 6, 2, 3
    primes, word = (2,3,5,7,11), (1,0,0,1,1)
    agree = prod(p for p,r in zip(primes,word) if (1-r)%p == 0)
    assert agree == 154
    forced = []
    for m in range(1,n+1):
        V = M**(n*(n-1)//2) * prod(primes)**(m*(m+1)//2)
        forced.append(agree**(m*(n-s+1)) > n**(n-s+1)*V)
    assert forced == [False, True, True, False, False, False]
    print('Orders forcing both independent polynomials to vanish at the given argument:', [i+1 for i,b in enumerate(forced) if b])
    # Signed cancellation on the unchanged kernel in flexible-geometry.md.
    for h in range(1,21):
        a, b = (1,1,1,1), tuple(i*5**h for i in range(4))
        D = gcd(*(abs(a[i]*b[j] - a[j]*b[i]) for i,j in combinations(range(4),2)))
        gram = sum(t*t for t in a) * sum(t*t for t in b) - sum(i*j for i,j in zip(a,b))**2
        assert D == 5**h and gram == 20*D**2
        for v in ((1,-2,1,0),(0,1,-2,1)):
            assert all(sum(i*j for i,j in zip(row,v)) == 0 for row in (a,b))
    print('Signed kernel cancellation verified for 20 scales.')
    # Two pointwise successes do not ensure a common choice for a two-point window.
    costs = ((0,2),(2,0))
    assert all(min(col) == 0 for col in zip(*costs)) and min(map(max,costs)) == 2
    # A density of 1/N at cost N^2 contributes mean N.
    assert all(sum([n*n]+[0]*(n-1)) == n*n for n in range(2,100))
    print('Quantifier and exceptional-cost counterexamples verified.')

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Checks require assertions. Run without -O.')
    check()
