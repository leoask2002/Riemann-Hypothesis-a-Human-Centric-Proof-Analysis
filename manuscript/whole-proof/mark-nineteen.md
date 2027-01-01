# G13 · Which prime divides both trace differences?

The [two earlier applications](mark-nineteen-uses.csv) use a fixed integer to screen candidate primes. Both are constituent matches. Neither gives the rank-three estimate, and the histories overlap with authors and code in [the earlier survey](host-history.md). Independence remains unverified.

The release [chooses its integer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L30-L45) before any coefficient prime or local representation set. The [application at inverse Frobenius](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L130-L172) uses it first to rule out a zero trace difference, then to bound the **sum** of valuations of a family, with multiplicity. The [next step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGSumLog.lean#L37-L73) handles an exceptional prime by switching to another integer.

## Two auxiliary primes in Sage

In [Eric Larson’s revision of 13 August 2014](https://github.com/sagemath/sage/blob/fdbb13305246209ffe9e6adf78968091c4b3e5ed/src/sage/schemes/elliptic_curves/gal_reps_number_field.py#L25-L28), the [semistable reducibility test](https://github.com/sagemath/sage/blob/fdbb13305246209ffe9e6adf78968091c4b3e5ed/src/sage/schemes/elliptic_curves/gal_reps_number_field.py#L622-L678) selects two principal places of degree one with distinct residue characteristics, unramified and of good reduction. For each partition of the embeddings into complementary sets, let $u_x,v_x$ be the products of the corresponding conjugates of the first generator $x$. With $t_x$ the trace of the twelfth power of Frobenius, [the test](https://github.com/sagemath/sage/blob/fdbb13305246209ffe9e6adf78968091c4b3e5ed/src/sage/schemes/elliptic_curves/gal_reps_number_field.py#L680-L715) forms
$$
 g_x=u_x^{12}+v_x^{12}-t_x, \qquad g_y=u_y^{12}+v_y^{12}-t_y.
$$
When either is nonzero, the prime factors of the absolute ideal norm $N((g_x,g_y))$ enter the candidate list. When both vanish the code [seeks a new divisibility condition](https://github.com/sagemath/sage/blob/fdbb13305246209ffe9e6adf78968091c4b3e5ed/src/sage/schemes/elliptic_curves/gal_reps_number_field.py#L717-L773). The [isogeny bound](https://github.com/sagemath/sage/blob/fdbb13305246209ffe9e6adf78968091c4b3e5ed/src/sage/schemes/elliptic_curves/gal_reps_number_field.py#L255-L287) combines the predictions with other candidates before the Borel test. This is a different branch from the later Sage implementation of Billerey’s criterion.

**Arithmetic check.** Take [the example curve](https://github.com/sagemath/sage/blob/fdbb13305246209ffe9e6adf78968091c4b3e5ed/src/sage/schemes/elliptic_curves/gal_reps_number_field.py#L635-L640) $y^2+y=x^3-x^2-10x-20$ over $\mathbb Q$ and choose 2 and 3 as the two places. Each reduction has four affine points and the point at infinity. The traces are $-2,-1$. Writing $s_0=2$, $s_1=t$, $s_k=t s_{k-1}-q s_{k-2}$ at residue size $q$ gives $s_{12}=-128,-1358$, respectively, in agreement with [the power formula](https://github.com/sagemath/sage/blob/fdbb13305246209ffe9e6adf78968091c4b3e5ed/src/sage/schemes/elliptic_curves/gal_reps_number_field.py#L599-L619). Thus $1+q^{12}-s_{12}$ gives 4225 and 532800, whose gcd is 25. This reproduces the inclusion of 5 in this branch. The two tested differences are divisible by 25. This alone cannot certify a congruence of representations modulo 25, and the code retains only prime factors.

## Keeping the auxiliary prime as an exception

[Billerey, Chen, Dieulefait and Freitas](https://github.com/NicolasBillerey/xrrdp/blob/4ae1dea320c4f7a89f802aa87196a87ffcfa6d6c/README.md#L1-L7) identify a 2019 paper and its post-publication revision. The [code for Theorem 2](https://github.com/NicolasBillerey/xrrdp/blob/4ae1dea320c4f7a89f802aa87196a87ffcfa6d6c/README.md#L43-L47) is pinned to **14 October 2024**. Its letter $q$ plays the role of the auxiliary prime, and its exponent $p$ plays the role of the coefficient prime.

For a fixed Hilbert eigenform $f$ and auxiliary $q$, [BoundFormF](https://github.com/NicolasBillerey/xrrdp/blob/4ae1dea320c4f7a89f802aa87196a87ffcfa6d6c/1313p/13-curveF/13-curveF_elimination.m#L23-L60) ranges over unordered nonzero residue pairs $(x,y)$, meaning that the pair $(0,0)$ is omitted. For each place $Q$ above $q$ the difference $d_Q$ is the Frey trace minus the Hecke eigenvalue at good reduction. The other branch uses $(NQ+1)^2-a_Q(f)^2$. The code forms
$$
 B_{xy}=\gcd_{Q\mid q}|N(d_Q)|, \qquad B=\prod_{x,y}B_{xy}.
$$
A zero factor returns an inconclusive result. Otherwise the test removes 2, 3, 7 and 13 from the prime factors of $B$ and allows $q$ itself. [BoundF](https://github.com/NicolasBillerey/xrrdp/blob/4ae1dea320c4f7a89f802aa87196a87ffcfa6d6c/1313p/13-curveF/13-curveF_elimination.m#L63-L105) intersects the surviving sets, skipping inconclusive calls and applying the exclusions again. For eligible $p$ each successful call therefore imposes $p=q$ or $p\mid B$. For two successful calls at distinct $q_1,q_2$ the eligible primes divide $\gcd(q_1B_1,q_2B_2)$. This gives exactly the support version of [the two-exception calculation](g13.md#two-exceptional-primes). The script [uses five auxiliary primes on fifteen forms](https://github.com/NicolasBillerey/xrrdp/blob/4ae1dea320c4f7a89f802aa87196a87ffcfa6d6c/1313p/13-curveF/13-curveF_elimination.m#L200-L217) and then tests remaining coefficients more closely.

## A common prime ideal is stronger

The [refined calculation](https://github.com/NicolasBillerey/xrrdp/blob/4ae1dea320c4f7a89f802aa87196a87ffcfa6d6c/1313p/13-curveF/13-curveF_elimination.m#L112-L153) takes the ideal generated by the differences before factoring. [For form 13 and exponent 5](https://github.com/NicolasBillerey/xrrdp/blob/4ae1dea320c4f7a89f802aa87196a87ffcfa6d6c/1313p/13-curveF/13-curveF_elimination.m#L267-L290), it intersects the candidate prime ideals above 5 using 11 and 31 and asserts that one survives, with residue field of order 5. The same prime ideal is then used at 19. These are assertions in the code. The checks here use integer arithmetic only, with no Sage or Magma replay.

For nonzero algebraic integer differences in one number field, the two operations have the following valuations, writing $f_\lambda$ for residue degree.
$$
 v_p N((d_Q)_Q)=
 \sum_{\lambda\mid p} f_\lambda\min_Q v_\lambda(d_Q)
 \le
 \min_Q\sum_{\lambda\mid p} f_\lambda v_\lambda(d_Q)
 = v_p\gcd_Q |N(d_Q)|.
$$
For example $3+\sqrt2$ and $3-\sqrt2$ both have norm 7. Their ideal contains their sum 6 and product 7, hence is the unit ideal. The gcd retains 7 even though no prime ideal works for both. This illustrates the distinction between common and separately chosen local data. The [G13 uniform bound](g13.md#an-exact-minimum) requires a valuation sum for each common choice. Neither prime screen performs that operation.
