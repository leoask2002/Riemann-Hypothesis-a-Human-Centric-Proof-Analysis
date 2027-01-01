# G13 and G14 · From two valuation sums to one exterior bound

## Where does the integer enter?

At [corGK](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGSumLog.lean#L37-L73) the empty set needs no integer. Otherwise one character gives positive weight. Take the two nonzero integers for the two distinct marks. At the first mark use the second integer, elsewhere the first. The unused valuation is nonnegative. The two invocations of [corG_sum_log](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGSumLog.lean#L6-L35) give two logarithmic charges. A single fixed mark can miss its own prime. Without additional input there is no bound there from the other valuations of its integer.

[Five dated comparisons](exterior-eighteen-uses.csv) locate the operations precisely. All five are constituents. For the first three the test is the passage from separate divisibilities to a product.

* [Isabelle's CRT uniqueness proof](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/HOL/Number_Theory/Cong.thy#L724-L768) applies the inference to the difference of two residues. Taking one residue zero and the other the absolute integer gives the required divisibility on supplying the individual prime powers. A test with moduli four and six and difference twelve fails without coprimality.
* [The root multiplicity proof](https://github.com/leanprover-community/mathlib3/blob/65a1391a0106c9204fe45bc73a039f056558cb83/src/data/polynomial/ring_division.lean#L942-L976) uses the powers of distinct linear factors, after embedding into the fraction field. [The orbit proof](https://github.com/leanprover-community/mathlib3/blob/65a1391a0106c9204fe45bc73a039f056558cb83/src/field_theory/fixed.lean#L176-L216) works with first powers and uses the result on either vanishing factor. These examples share the same library.
* [Mathlib PR 38986](https://github.com/leanprover-community/mathlib4/pull/38986) gives a different use of the logarithmic calculation. For the [least common multiple](https://github.com/leanprover-community/mathlib4/blob/83a2fbd1abe873fb766637b65a1a3312a952ab52/Mathlib/NumberTheory/Chebyshev.lean#L220-L230) of the first $n$ natural numbers, every positive prime power through $n$ contributes once to the sum of logs. [The identity](https://github.com/leanprover-community/mathlib4/blob/83a2fbd1abe873fb766637b65a1a3312a952ab52/Mathlib/NumberTheory/Chebyshev.lean#L280-L283) feeds [a Chebyshev lower bound](https://github.com/leanprover-community/mathlib4/blob/83a2fbd1abe873fb766637b65a1a3312a952ab52/Mathlib/NumberTheory/Chebyshev.lean#L436-L440). RH uses an upper bound for a restricted set of primes of an arbitrary nonzero integer.

None of these constructs the common integer or proves the [one-character inequalities](g13-b.md).

## G14 · The cost of keeping a common exponent

**Result.** Keep the [four count inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L73) and their original order of choice in [sumOut](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L49-L79). Put $A=C_I$, $K=\max(C_Z,C_{II},C_{III})$. In [SumOut](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/LayerLe.lean#L33-L37) one may take
$$
 C=\left\lceil\max\left(A+\tfrac13,\ K+1,\ \tfrac{4K+1}3\right)\right\rceil
$$
in place of $A+3K+4$, with the same two prime thresholds and no additional multiplicative constant. For example $A=1,K=3$ gives 5 in place of 14. The [consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L16-L18) still needs the interior estimate. None of the four count inputs follows from this calculation.

Let $u=t-1$, $a$ be the host exponent, $m$ the modulus of the character, $L=\mathrm{lcm}(2^{a+2},m)$, $N=Lqd$, $M=Nt$ with $t\ge2$. The [host](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L148-L164), [prime pair](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L26) and [size condition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L179-L193) give $L\ge16$, $q,d>2t+1$, $M>64t^3$. By CRT the quotient of the units by the host subgroup has order $n\le4\varphi(L)$, since only one square class at each auxiliary prime needs to be distinguished from its complement. The quadratic character at $q$ interchanges the two parities. Thus the size of each parity list over a splitting field is
$$
 n/2\le 2\varphi(L)\le L<N/(4t^2).
$$
The same upper bound holds without all roots by extending the coefficient field.

Use [the signed reduction](g14-signed.md#exact-exterior-reduction), or the [one-sided reduction and finiteness argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L119-L166) with splitting coefficients. At primes outside the fixed set $P$ the [complement of Case I](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L208-L215) requires $p-1\mid 2h$. Put
$$
 \Xi=\{(p,h):p\text{ odd prime outside }P,\ 1\le h\le u,\ (p-1)/2\mid h\},
 \qquad S_j=\sum_{\Xi}(ph)^j .
$$
Keep the [logarithm already in VLe](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L116-L121). In [the filtered sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L167-L231) the Case I charge is at most $uM^A$. For the other filter first sum the bounds at the actual $p,h$. Extending the finite filter to all of $\Xi$ only increases the bound. The common numerical majorant is
$$
 B=uM^A+(n/2)N^K S_K .
$$

The Case I term is less than $M^{A+1/3}/4$. Write $p=2v+1$. Then $2\le v\le u$ since $3\in P$, and there are at most $u/v$ weights.

1. $S_0\le t^2$, giving a second term at most $N/4$.
2. $p\le5v/2$ gives $S_1\le5t^3/2$, hence a second term at most $5M^2/(8t)$.
3. For $K\ge2$, we have
$$
 S_K\le(2t^2)^{K-2}S_2,\qquad
 S_2\le u^3\sum_{v=2}^{u}(4v+4+1/v)\le(5/2)t^5 .
$$
Indeed the last sum is at most $2t^2+5t/2-13\le5t^2/2$, including $t=2$. Thus the second term is at most
$$
 \tfrac58 M^{K+1}(2t)^{K-2}\le\tfrac58 M^{(4K+1)/3}.
$$
The sum of the two coefficients is at most $7/8$. This proves the assertion before rounding the exponent up.

## What is sharp?

The displayed real exponent is optimal for **the majorant $B$** as the host varies for fixed character. These lower examples concern the size of a sum of caps. They do not realize arithmetic lengths.

* Fix $a=2$. For all large $t$ take primes $q,d$ with the prescribed residues in $(3t,4t)$, so $M\asymp_\chi t^3$. Use the prime number theorem in the fixed progressions modulo 8 and 16. This meets every fixed threshold and the coprimality test. The first term attains the power $A+1/3$. For $\gg t/\log t$ primes $p\equiv1\bmod4$ between $t$ and $2t-1$, take $h=(p-1)/2$. The weights are even and the primes avoid $P$ eventually. This gives at least a positive constant times $M^{(4K+1)/3}/\log M$ from the other term. The stronger window inequalities for the auxiliary pair are absent at this call.
* Fix an odd $p\notin P$, take $t=(p+1)/2$, then fix eligible $q,d$ above every threshold. Increase $a$. The dyadic quotient by $\{\pm1\}$ and the two independent square classes give $n\ge 2^{a+2}$ by CRT. Thus $n\gg_{\chi,q,d}N$ and the single pair gives the power $K+1$.

If $(4K+1)/3$ is strictly largest, the logarithmic saving holds uniformly for $B$. For $j\ge1$, using $p/v\le5/2$ and $h\le t$, each prime contributes at most $(5/2)(2t)^{j-1}t^{j+1}$ to $S_j$. Hence $S_j\ll_j t^{2j+1}/\log(3t)$ by the prime-counting upper bound. For $K\ge3$, $t^{K-2}/\log(3t)$ increases for $t\ge2$. Evaluate at $M^{1/3}$ and absorb the first term by the strict exponent gap.

**Cost of pooling.** In the [case-separated expression](g14-signed.md#exact-exterior-reduction) put $D=C_{II}$, and let $K'$ be the largest of $D$, $C_{III}$ when the odd part $r$ of the character order exceeds one, and $C_Z$ if retained. Then the best power allowing constants depending on the character and exponents is
$$
 \max\{A+1/3,\ D+1,\ (4K'+1)/3\}.
$$
The II term has between $7n/16$ and $n/2$ characters since $2^{a+2}r\mid n$. Indeed the projection to the character image is surjective and $r$ is odd. Apply the preceding bounds to II. The other two terms have bounded multiplicities for fixed character. For $j\ge1$ they cost $O_{\chi,j}(M^j t^{j+1})$, and at $j=0$ even $O_\chi(t^2)$ is covered by $M^{D+1}$. The same lower families apply, using even weights for the active odd-order terms. With $A=D=0$, $r>1$, $C_{III}=1$ and Z deleted by its separate argument, pooling raises the power from $5/3$ to $2$. This example compares numerical expressions only.

## Earlier split and recombination

In the [2016 Sage snapshot](https://github.com/sagemath/sage/blob/536fca51aa7d960e5765565aa09dc356e7400506/src/sage/rings/bernmm/bern_rat.cpp#L1-L11), David Harvey computes the denominator of $B_k$ by [testing $f+1$ and $k/f+1$ for each divisor pair](https://github.com/sagemath/sage/blob/536fca51aa7d960e5765565aa09dc356e7400506/src/sage/rings/bernmm/bern_rat.cpp#L33-L56), with a guard at squares. For $k=2h$ these are precisely the primes $p$ with $p-1\mid2h$. He [excludes them from the CRT product](https://github.com/sagemath/sage/blob/536fca51aa7d960e5765565aa09dc356e7400506/src/sage/rings/bernmm/bern_rat.cpp#L184-L199). The [single-prime routine](https://github.com/sagemath/sage/blob/536fca51aa7d960e5765565aa09dc356e7400506/src/sage/rings/bernmm/bern_modp.cpp#L754-L771) would reject them. [The final calculation](https://github.com/sagemath/sage/blob/536fca51aa7d960e5765565aa09dc356e7400506/src/sage/rings/bernmm/bern_rat.cpp#L287-L352) uses the denominator to size the product and to turn the reconstructed residue into a signed numerator. This goes beyond the [earlier FLINT comparison](g08-g14-history.md), which uses a zeta estimate for reconstruction. There is no exclusion of $P$, no parity list or uniform local bound here. The mixed provenance of the later Bernoulli formalization stays recorded separately.

[Exact tests](exterior-eighteen.py) cover the divisor enumeration, rational reconstruction, prime weights, caps and small quotient orders. They verify finite implications, without testing the analytic inputs or historical independence.
