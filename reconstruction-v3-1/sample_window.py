"""Certify the exact zeta and conductor-four cyclic observables on one full window."""
import argparse
from fractions import Fraction
from functools import lru_cache
import json
import math
from pathlib import Path

SCALE = 10**18
TERMS = 22
START, END = 4096, 262144


def reduce_log(numerator, denominator):
    """Enclose 2*atanh(z) in fixed-point units for z in [0,1/3]."""
    assert 0 <= 3*numerator <= denominator
    if not numerator:
        return (0,0)
    total, a, b = 0, numerator, denominator
    aa, bb = a*a, b*b
    for j in range(TERMS):
        total += 2*SCALE*a // ((2*j+1)*b)
        a *= aa
        b *= bb
    assert 18*SCALE < 8*(2*TERMS+1)*3**(2*TERMS+1)
    return total, total+TERMS+1


LOG_TWO = reduce_log(1,3)


@lru_cache(maxsize=None)
def log_integer(n):
    e = n.bit_length()-1
    assert e >= 0
    p = 1 << e
    l,u = reduce_log(n-p,n+p)
    return l+e*LOG_TWO[0], u+e*LOG_TWO[1]


def log_rational(n):
    l,u = log_integer(n.numerator)
    ld,ud = log_integer(n.denominator)
    return Fraction(l-ud,SCALE), Fraction(u-ld,SCALE)


def constants(cutoff=32768):
    """Upper bound for gamma and both endpoints of L'(1,chi4)/L(1,chi4)."""
    ceildiv = lambda a,b: -((-a)//b)
    harmonic_upper = sum(ceildiv(SCALE,k) for k in range(1,cutoff+1))
    gamma_upper = Fraction(harmonic_upper-log_integer(cutoff)[0], SCALE)
    # Pair consecutive terms, enclosing beta and minus beta' by their alternating series.
    beta_l = beta_u = bn_l = bn_u = 0
    for k in range(cutoff):  # even count, next sign positive
        n = 2*k+1
        l,u = log_integer(n)
        if k%2==0:
            beta_l += SCALE//n
            beta_u += ceildiv(SCALE,n)
            bn_l += l//n
            bn_u += ceildiv(u,n)
        else:
            beta_l -= ceildiv(SCALE,n)
            beta_u -= SCALE//n
            bn_l -= ceildiv(u,n)
            bn_u -= l//n
    nxt = 2*cutoff+1
    beta_u += ceildiv(SCALE,nxt)
    bn_u += ceildiv(log_integer(nxt)[1],nxt)
    assert beta_l > 0
    ratios = [Fraction(-bn,d) for bn in (bn_l,bn_u) for d in (beta_l,beta_u)]
    return gamma_upper, min(ratios), max(ratios)


def von_mangoldt(limit):
    sieve = bytearray([1])*(limit+1)
    sieve[:2] = bytes(2)
    for p in range(2,math.isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p:limit+1:p] = bytes(1+(limit-p*p)//p)
    terms = []
    for p in range(2,limit+1):
        if sieve[p]:
            l,u = log_integer(p)
            n = p
            while n <= limit:
                terms.append((n,u))
                n *= p
    return sorted(terms)


def certificate():
    powers = von_mangoldt(END)
    gamma_u, logder_l, logder_u = constants()
    grid = sorted({Fraction(START),Fraction(END)} |
                  {Fraction(k**4,16) for k in range(1,64) if 16*START <= k**4 <= 16*END})
    state = {1:[0,0],4:[0,0]}
    uppers = {1:[],4:[]}
    i = 0
    for y in grid:
        while i < len(powers) and powers[i][0] <= y:
            n,u = powers[i]
            # Counterterm below uses the same upper approximation to log(p), so
            # the error has the sign of (y/n-1), nonnegative for admitted n.
            chi = (0,1,0,-1)[n%4]
            for q,coef in [(1,1),(4,7+chi)]:
                state[q][0] += -((-coef*u)//n)
                state[q][1] += coef*u
            i += 1
        log_y_l,_ = log_rational(y)
        center = y*(1+gamma_u-log_y_l)
        for q,den in [(1,1),(4,7)]:
            slope, intercept = state[q]
            top = (y*slope-intercept)/(den*SCALE) + center
            if q==4:
                top += y*logder_u/7
            uppers[q].append(top)
    margins = {}
    for q in [1,4]:
        upper_ratios = []
        for j,(a,b) in enumerate(zip(grid,grid[1:])):
            cap = max(uppers[q][j:j+2]) + (b-a)**2/(8*a)
            # A rational lower bound for sqrt(a).
            root = Fraction(math.isqrt((a.numerator*10**12)//a.denominator),10**6)
            assert root**2 <= a and cap <= root,(q,a,cap,root)
            upper_ratios.append(cap/root)
        r = max(upper_ratios)
        margins[q] = {"largest_upper_ratio_per_million":-((-r.numerator*10**6)//r.denominator),
                      "intervals":len(upper_ratios)}
    return {"interval":[START,END],"grid_points":len(grid),"prime_powers":len(powers),
            "scale":SCALE,"log_series_terms":TERMS,"alternating_terms":32768,
            "certified_upper_bound":"G_m(y) <= sqrt(y) throughout the displayed closed interval",
            "conductor_checks":margins,"derivative_quotient_enclosure":[str(logder_l),str(logder_u)]}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    data=json.dumps(certificate(),indent=2)+"\n"
    if a.output:
        a.output.write_text(data,encoding="utf-8")
    print(data)
