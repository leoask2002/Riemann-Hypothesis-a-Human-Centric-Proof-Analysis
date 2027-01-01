"""Check scalar-twenty-one.md by a rational grid and separate logarithmic controls."""
from fractions import Fraction as F
from itertools import product
from math import log, log1p, isclose


def segments(A, beta, width, delta, spread, K, w):
    """Yield (base width, initial cost) then (width increment, price, label)."""
    if A <= beta:
        yield width + beta*delta, (A-beta)*delta
        choices = []
    else:
        yield width, 0
        d = min(spread, delta)
        choices = [(d, A*(1-w)+beta*w, (A-beta)*w, "early"),
                   (delta-d, beta, A-beta, "late")]
    choices.append((K, 1-w, w, "slack"))
    # Stable sort enforces the precedence of the first level increment.
    yield from sorted(((amount*size, F(cost, size), name)
                       for amount, size, cost, name in choices if amount*size),
                      key=lambda e: e[1])


def optimum(A, beta, width, delta, spread, K, w, H, multiplier=4):
    """Maximum of multiplier*v*log(1+H/v) minus the incremental cost.
    The constant height term and the fixed additive charges are separate.
    """
    def slope(v):
        if not v:
            return float("inf")
        return multiplier*(log1p(H/v)-H/(H+v))

    parts = segments(A, beta, width, delta, spread, K, w)
    v, c = map(float, next(parts))
    for length, price, _ in parts:
        length, price = float(length), float(price)
        if slope(v) <= price:
            break
        if slope(v+length) < price:
            lo, hi = v, v+length
            for _ in range(65):
                mid = (lo+hi)/2
                if slope(mid) < price:
                    hi = mid
                else:
                    lo = mid
            c += price*((lo+hi)/2-v)
            v = (lo+hi)/2
            break
        c += price*length
        v += length
    return v, c, (multiplier*v*log1p(H/v) if v else 0)-c


def rational_grid():
    # Independent linear support tests for every feasible assignment.
    # Instead of logs use slope r >= 0. Enumeration loops over all words,
    # every level, and both sources of slack, without selecting a maximizer.
    tested = cases = 0
    orders = set()
    prices = [F(0), F(1, 9), F(1, 2), F(1), F(3), F(19)]
    for ranks in [(1,), (1, 1), (3, 1), (1, 2, 1)]:
        total = sum(ranks)
        w = F(min(ranks), total)
        for A, beta, delta, spread, h, u in product(
                [0, 1, 3], [0, 1, 2], [0, 2], [0, 1, 3], [0, 1], [0, 1]):
            width = 1
            curve = segments(A, beta, width, delta, spread, h+u, w)
            v, cost = next(curve)
            pieces = list(curve)
            orders.add(tuple(t[-1] for t in pieces))
            support = [(r*v-cost)+sum(n*max(0, r-p) for n, p, _ in pieces)
                       for r in prices]
            best = [None]*len(prices)
            words = list(product(range(delta+1), range(h+1), range(u+1)))
            for data in product(words, repeat=len(ranks)):
                t, e, b = zip(*data)
                if max(t)-min(t)>spread:
                    continue
                # Direct lower and upper deviations from the two slope bounds.
                low = sum(a*((A-beta)*x+y+z) for a,(x,y,z) in zip(ranks, data))
                high = max(A*x+y+z for x,y,z in data)
                size = (width+high)*total-low
                for j,r in enumerate(prices):
                    value = r.numerator*size-r.denominator*low
                    if best[j] is None or value>best[j]:
                        best[j] = value
                tested += 1
            for v, s, r in zip(best, support, prices):
                assert F(v, total*r.denominator)==s, (ranks,A,beta,delta,spread,h,u)
            cases += 1
    assert {("early","late","slack"),("early","slack","late")} <= orders
    print("Rational supports",cases*len(prices),"over",tested,"assignments")


def compare():
    # Grid the unreduced two-parameter formula instead of the sorted curve.
    n = 80
    count = 0
    for A,beta,w,H,base in product([0,1,4],[0,1,3],[F(1,7),F(1,2),F(1)],[1,12],[0,2]):
        _,_,score = optimum(A,beta,base,2,1,2,w,H)
        b = float(w)
        answer = -float("inf")
        for i in range(n+1):
            x = 2*i/n if A>beta else 2
            for j in range(n+1):
                z = 2*j/n
                y = max(0,x-1) if A>beta else 2
                cost = (A-beta)*(b*x+(1-b)*y)+b*z
                v = base+A*x+z-cost
                direct = (4*v*log1p(H/v) if v else 0)-cost
                answer = max(answer,direct)
        assert answer-1e-10 <= score <= answer+0.03, (score,answer)
        count += 1
    print("Nonlinear grids",count)


def interior():
    # Two words, m=f=nT=x=k=1, v_host=pi, a=aT=b'=0, b=H=2, B0=cE=1.
    v,c,score = optimum(0,0,1,0,0,2,F(1,2),2)
    assert 1<v<2 and isclose(c,v-1)
    assert isclose(4*(log1p(2/v)-2/(2+v)),1)
    gaps=[]
    for z in (0, 2*(v-1), 2):
        width = 1+z/2
        ga = 2+log(2)+4*width*log1p(2/width)-z/2
        ee = (1-z, 1)
        top = [ga-e for e in ee]
        low = [h-1 for h in top]
        s = sum(low)/2
        assert all(abs(e)<=1 for e in ee) and all(i<=j for i,j in zip(low,top))
        assert isclose(max(top)-s, width)
        assert isclose(s, log(2)+4*width*log1p(2/width))
        assert isclose(s-(s-2),2)
        gaps.append(ga)
    assert max(gaps[0],gaps[2]) < gaps[1]
    assert isclose(gaps[1],2+log(2)+score)
    print("Interior z, gaps at zero, optimum, full",2*(v-1),*gaps)


def log_interval(a, n=25):
    # Enclose log a by the atanh series at (a-1)/(a+1), with a rational tail.
    t = F(a-1,a+1)
    value = sum(2*t**(2*i+1)/(2*i+1) for i in range(n))
    return value, value+2*t**(2*n+1)/((2*n+1)*(1-t*t))


def prime_tests():
    l2,l3,l5 = (log_interval(a,50) for a in (2,3,5))
    assert 4*(l3[0]-F(2,3))>1 and 4*(l2[1]-F(1,2))<1
    r = [F(6,5)*((F(1,2)-F(1,30))*a+(F(1,3)-F(1,30))*b+
                 (F(1,5)-F(1,30))*c) for a,b,c in zip(l2,l3,l5)]
    assert F("1.105550427")<r[0]<r[1]<F("1.105550428")
    coeff=lambda n:n-n//2-n//3-n//5+n//30
    ones={1,2,3,4,5,7,8,9,11,13,14,17,19,23,29}
    assert all(coeff(n)==coeff(n+30)==int(n in ones) for n in range(30))
    count=0
    for d,sig,theta,lam in product([F(i,8) for i in range(9)],
            [F(i,16) for i in range(17)],[F(1,8),F(1,2),F(3,4)],[0,1,2,10]):
        for z in [0,(1-d)/2,1-d]:
            heavy=sig>theta
            weight=2*int(heavy)+4*sig
            charge=1 if heavy else d+lam*sig*z
            assert 4*charge <= 4*d + max(2/(1+2*theta),lam)*weight
            count+=1
    print("Prime charge comparisons",count,"and all 30 factorial residues")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    rational_grid()
    compare()
    interior()
    prime_tests()
