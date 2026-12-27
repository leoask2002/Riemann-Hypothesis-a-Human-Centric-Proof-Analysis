"""Exact finite Gauss-sum identities and a separate complex theta check."""
from itertools import permutations
from math import pi, sqrt
import cmath


def convolution(left, right):
    n = len(left)
    result = [0] * n
    for i,a in enumerate(left):
        if a:
            for j,b in enumerate(right):
                result[(i+j) % n] += a*b
    return result


def eighth(coefficients):
    power = coefficients
    for _ in range(3):
        power = convolution(power,power)
    return power


def cross(x,y):
    return x[0]*y[1]-x[1]*y[0]


def heisenberg_triangles(p):
    lines = [(0,1)] + [(1,j) for j in range(p)]
    count = 0
    verified = set()
    for v1,v3,v2 in permutations(lines,3):
        # Kernel of (v1,v3,v2) is the line of signed two-by-two minors.
        a1, a3, a2 = cross(v3,v2), cross(v2,v1), cross(v1,v3)
        assert all((a1*v1[i]+a3*v3[i]+a2*v2[i]) % p==0 for i in range(2))
        q = (a1*a3*cross(v1,v3)*pow(2,-1,p)) % p
        assert q
        if q not in verified:
            counts = [0]*p
            for t in range(p):
                counts[q*t*t % p] += 1
            result = eighth(counts)
            result[0] -= p**4
            # The only relation below degree p is a multiple of 1+X+...+X^(p-1).
            assert len(set(result))==1
            verified.add(q)
        count += 1
    return count


def dyadic_gauss():
    total = 0
    for n in (2,4,8,16,32):
        modulus = 2*n
        for a in range(1,modulus,2):
            counts=[0]*modulus
            for x in range(n):
                counts[a*x*x % modulus]+=1
            result=eighth(counts)
            result[0] -= n**4
            assert result[:n]==result[n:]
            total+=1
    return total


def cm_check():
    omega = (1+1j*sqrt(7))/2
    rot = omega/omega.conjugate()
    area = omega.imag
    def theta2(z):
        return sum(cmath.exp(pi*1j*((j+.5)**2*omega+2*(j+.5)*z)) for j in range(-12,13))
    def f(z):
        return cmath.exp(pi*z*z/(2*area))*theta2(z)/theta2(0)
    def translated(z):
        return f(z+rot)*cmath.exp(-pi*(z*rot.conjugate()+.5*abs(rot)**2)/area)
    group_sum=sum(cmath.exp(2j*pi*((4*j*j)%7)/7) for j in range(7))/sqrt(7)
    cayley=1-1/rot
    factor=abs(cayley)/cayley*group_sum
    assert abs(factor-omega/sqrt(2))<2e-14
    errors=[]
    for a in range(-2,3):
        for b in range(-2,3):
            z=(a+1j*b)/7
            errors.append(abs(f(z/rot)-factor*(f(z)-translated(z))/sqrt(2)))
    assert max(errors)<1e-13
    print(f"Complex theta trace: 25 points, maximum absolute residual {max(errors):.3g}.")
    assert abs(translated(0)-omega)<1e-13


if __name__ == '__main__':
    print('Distinct ordered isotropic-line triples:',sum(heisenberg_triangles(p) for p in (3,5,7,11)))
    print('Cyclic quadratic Gauss sums at two:',dyadic_gauss())
    cm_check()
