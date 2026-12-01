# Two certified finite windows for the original prime sum

For the conductor-one character and the primitive odd character modulo four, the exact observable in the release satisfies

$$
  L.Gm(y)\le\sqrt y\qquad(4096\le y\le262144).
$$

The right endpoint is $4096^{3/2}$. The calculation includes every real point of the interval. It tests two particular cyclic levels on one window; the theorem in the manuscript requires arbitrarily late windows for every primitive character. [Pinned cyclic character construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105)

| Cyclic level | Prime-power coefficients before the ramp | Upper bound for $L.Gm(y)/\sqrt y$ on this interval |
|---|---|---:|
| Conductor 1 | $\Lambda(n)$ | 0.634655 |
| Conductor 4 | $\Lambda(n)(7+\chi_4(n))/7$ | 0.642576 |

The quoted numbers are conservative upper bounds obtained by interpolation. They are not estimates of the actual maxima. The executable certificate is sample_window.py in the supplementary replay pack. It uses integer and rational arithmetic throughout.

**Prime sums.** An Eratosthenes sieve produces the primes through 262144. Successive powers of each prime produce the 23,150 nonzero prime-power contributions exactly once. The samples are the two window endpoints together with the interior numbers $(k/2)^4$, giving 31 locations and 30 intervening intervals. The conductor-four character takes values $0,1,0,-1$ on residues $0,1,2,3$. Thus all coefficients multiplying each hinge are positive. At each successive sample the program updates the slope and intercept of the upper ramp. Both terms use the same upper logarithm, so the error before rounding the slope is a nonnegative multiple of $y/n-1$. Rounding the slope upward preserves its sign. [Ramp, centering and real family sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L10)

**Constants.** Reduce each logarithm to $e\log 2+\log r$ with $1\le r\le2$. For $z=(r-1)/(r+1)\le1/3$ integrate the geometric series for $2/(1-z^2)$. At 22 terms its omitted positive tail is at most $18/(8\cdot45\cdot3^{45})<10^{-18}$. Each retained term is rounded down in units of $10^{-18}$, then the sum is enlarged upwards by 23 units, and separate bounds for $e\log2$ are added. For $\gamma$ the rational upper harmonic sum at 32768 minus a lower bound for its logarithm bounds the limit from above. For $L(1,\chi_4)$ and $-L'(1,\chi_4)$ bracket the alternating sums of $1/n$ and $\log n/n$ on the odd integers by consecutive partial sums at 32768 terms. The logarithmic terms decrease in magnitude from $n=3$, and converge uniformly for real exponents in $[1,2]$ after the initial term. This justifies termwise differentiation at 1 from the right. The lower denominator is positive, so testing the four rational endpoint quotients encloses $L'/L$. No digits of a tabulated constant are needed.

**Whole-interval test.** On each pair of adjacent samples $a,b$ the certified endpoint upper values $U_a,U_b$ give $L.Gm(y)\le\max(U_a,U_b)+(b-a)^2/(8a)$ by the chord inequality in the sampling theorem. The program compares this cap with a rational lower bound for $\sqrt a$ from an integer square root at precision $10^{-6}$. It rounds the maximum positive ratio upwards to six decimal places to obtain the table. Both inequalities have ample slack. The certificate gives an example where a finite arithmetic test really does close, and fixes the analytic centering for the nonprincipal character used in that test.
