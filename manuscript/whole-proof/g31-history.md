# G31 · What does extra multiplicity buy?

**Supplemental comparisons only.** Two earlier applications put a gain and its cost on the same auxiliary polynomial. One has an explicit reciprocal versus linear balance. The other trades factorial normalization against an exponential bound. They supply **zero new whole G31 matches and zero independently established whole-use pairs**. The three releases below document one interpolation example. The 18 checks are conditions on one polynomial. All ledger counts and historical grades remain unchanged.

## The target and its consumer

At RH revision `40e56ba`, [`SizeData₂`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L20) bundles slope, height and loss hypotheses. [`ChainTied` and `ChainTied.core_of`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L124) require those hypotheses on the same data as the local and global comparisons. The actual [`Kmap` and `col`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L55-L71) include determinant factors, inverse stabilizer orders and a composition through $m$ varying spaces.

The scalar [`proposition_size_bound`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507-L542) feeds [the final estimate in `ChCore`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L440-L442). After division by $n_Tmb$ and removal of the common power of $x$, its error allowance has the form $A/m+Bm+Am/k+Ck$ in `manuscript/v2/notes/multiplicity-and-two.md` §3. A comparison with the first two terms leaves a second parameter, the signed height and period costs and transfer to the prime sum to explain.

## A six-point interpolation problem

[The source credits](https://github.com/sagemath/sage/blob/f76401fc1aecfe54c5a8942a455a49e878c333d4/src/sage/coding/guruswami_sudan/interpolation.py#L1-L13) Johan S. R. Nielsen with the original implementation and David Lucas with the Sage port. The copyright year is 2015. The earliest version verified here is [SageMath 7.2, 15 May 2016, lines 249–283](https://github.com/sagemath/sage/blob/f76401fc1aecfe54c5a8942a455a49e878c333d4/src/sage/coding/guruswami_sudan/interpolation.py#L249-L283). The same parameters, points and polynomial appear in [8.0, 21 July 2017](https://github.com/sagemath/sage/blob/74b03027bc770db3b9a60d181682c08bd41a1f55/src/sage/coding/guruswami_sudan/interpolation.py#L250-L284) and [8.9, 29 September 2019](https://github.com/sagemath/sage/blob/f0ae571d17e685258c1de89c2a29953f4d8fb302/src/sage/coding/guruswami_sudan/interpolation.py#L250-L284). The pinned source is executable mathematical text. Line ranges identify the exact application in place of printed pages.

The example constructs a nonzero $Q$ over $\mathbf F_{11}$ with double zeros at $(0,5),(1,1),(2,4),(3,6),(4,3),(5,3)$. Its $y$-degree is at most four and its total degree is less than six. See the [monomial selection](https://github.com/sagemath/sage/blob/f0ae571d17e685258c1de89c2a29953f4d8fb302/src/sage/coding/guruswami_sudan/interpolation.py#L87-L91), [local coefficient conditions and degree cutoff](https://github.com/sagemath/sage/blob/f0ae571d17e685258c1de89c2a29953f4d8fb302/src/sage/coding/guruswami_sudan/interpolation.py#L126-L161) and [combination of these inputs](https://github.com/sagemath/sage/blob/f0ae571d17e685258c1de89c2a29953f4d8fb302/src/sage/coding/guruswami_sudan/interpolation.py#L219-L222). The source takes a kernel vector and checks the value and both first partials at every point.

**Our reconstruction of the balance.** With $n$ points, order $s$, $y$-degree limit $\ell$, positive integer weight $w$ and cutoff $sh$, there are $ns(s+1)/2$ vanishing constraints and $\sum_{j=0}^{\ell}\max(0,sh-wj)$ allowed coefficients. Dropping the maximum gives a lower bound on the coefficient count. Strict surplus follows if
$$
\frac{n(s+1)}{2(\ell+1)}+\frac{w\ell}{2s}<h.
$$
The $1/s$ term decreases while the linear term increases. For positive real $s$ the sum is minimized at $\sqrt{w\ell(\ell+1)/n}$. The gain has a concrete meaning. Restricting $Q$ to a graph $y=f(x)$ of degree at most $w$ preserves at least $s$ zeros counted with multiplicity at each incidence, since both local coordinates vanish there. At $h$ distinct abscissas this forces the restricted polynomial of degree $<sh$ to vanish identically.

With $n=6,\ \ell=4,\ w=1,\ h=3$, the middle row is the historical example. The adjacent rows are our tests.

| Order | Allowed coefficients | Conditions | Normalized cost | Strict surplus |
|---:|---:|---:|---:|:---|
| 1 | 6 | 6 | $16/5$ | No |
| 2 | 20 | 18 | $14/5$ | Yes |
| 3 | 35 | 36 | $46/15$ | No |

Failure of the sufficient test leaves the rank question open. At order one the unclipped sum is five, so using it as an exact count would give an error. This is a separate application from the Cantor–Straus/Voutier determinant argument. The Guruswami–Sudan lineage overlaps the family already considered in `manuscript/v2/notes/flexible-geometry.md` §2. Independence remains unverified.

## An analytic application with an arithmetic obstruction

[Jesse Bingham’s signed source header](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L1-L23) and the [30 January 2012 HOL Light addition](https://github.com/jrh13/hol-light/commit/305e7a305387926c2e5f4f4e7fe68cda6a456e55) identify the author and version. Bingham credits PlanetMath and mentions his 2011 journal account. The claim here rests on the pinned proof script alone.

[Equation 4](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L815-L817) takes hypothetical algebraicity of $e$ to an integer list $c$ with $n=\mathrm{length}(c)-1>0$, $c_0>0$, and [an identity for every auxiliary polynomial](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L645-L657). [Equation 5](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L893-L901) chooses
$$
g(x)=\frac{x^{p-1}\prod_{i=1}^n(x-i)^p}{(p-1)!}.
$$
For prime $p>\max(n,c_0)$ the sum of derivatives at zero equals [$(−1)^{np}(n!)^p+pK_0$](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L1912-L1917) with integral $K_0$. It is [nonzero modulo $p$](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L2097-L2103). At [each positive node](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L2452-L2460) the sum is an integer divisible by $p$. Consequently [the weighted sum is a nonzero integer](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L2699-L2707). The same normalization in [`RHS_4_BOUND_PRE`](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L1144-L1151) bounds the other side by
$$
\left(\sum_{i=1}^{n}i\right)\max_i|c_i|\,e^n\,\frac{n^{p-1}(n^n)^p}{(p-1)!}.
$$
At fixed $n$ the successive ratio is $n^{n+1}/p$, hence [eventually the bound is below one](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L1291-L1296). [`HAMMS_LEMMA`](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L2843-L2851) and [`TRANSCENDENTAL_E`](https://github.com/jrh13/hol-light/blob/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml#L2889-L2892) consume both estimates. High multiplicity permits the factorial division while preserving a residue obstruction. The argument gives neither a varying theta chain nor the joint two-parameter optimization. Its documented source route differs from the interpolation example, with no independent full G31 derivation established.

## Reproduction and limits

Run `python3 g31-history.py` in this directory. It checks the three exact counts and costs and all 18 vanishing conditions on the supplied polynomial. Add `--check-pins` to verify SHA-256 digests of the four cited source files. Both modes were checked. Source inspection and this finite certificate do not constitute a Sage or HOL Light replay.
