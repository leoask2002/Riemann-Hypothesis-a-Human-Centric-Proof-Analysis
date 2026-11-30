# Green–Tao and arithmetic progressions in the primes

Green and Tao proved that for every integer k ≥ 3 there are infinitely many nonconstant k-term arithmetic progressions of primes. Their Theorem 1.2 also covers every set A of primes with limsup |A ∩ [1,N]|/π(N) > 0. The cutoff here is 8 April 2004, the date of their first public preprint. The target locators below refer to the 2008 journal text. All 24 scored comparison papers, counting repeated uses, appeared in journals or conference proceedings before the cutoff. Dated preprints in the historical notes provide additional evidence. [First public version (2004)](https://arxiv.org/pdf/math/0404188v1) · [Green and Tao (2008), full paper](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p03.pdf)

**How the proof works.** Write E for a normalized average on the cyclic group of prime order N. On the dense side, Szemerédi’s theorem gives a positive lower bound for the k-term progression average of a bounded function of positive mean. On the prime side, the authors build a nonnegative majorant ν of mean 1 + o(1) which dominates a rescaled prime weight on a short interval. The bridge is Theorem 3.5. For each fixed k and δ > 0, if ν passes two explicit tests, 0 ≤ f ≤ ν and E f ≥ δ, then E over x,r of the product of f(x+jr), for 0 ≤ j < k, is at least c(k,δ) − o(1). The o(1) tends to zero as N grows. The lower bound survives removing r = 0. [Green and Tao, Propositions 2.3 and 9.1, Theorem 3.5 and its application in §9](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p03.pdf)

**Dependency map.** The dense theorem and its counting form (GT01–02) supply the positive main term. Removing small-prime biases, constructing the majorant and testing it (GT03–06) supply the arithmetic hypotheses. Uniformity, bounded witnesses, finite factors and energy increment (GT07–10) yield transference (GT11). The prime weight and the short support interval then deliver an integer progression (GT12). The units cover the main argument of §§2–10 and the relative-density extension in §11. The contour estimates in §10 and the appendix enter through the two sieve estimates in GT05–06.

### GT01 · Import the positive-density theorem

Proposition 2.1 supplies a k-term progression inside any sufficiently large integer interval occupied at fixed positive density. Its role is decisive. Once the later decomposition produces a dense bounded function, the progression theorem is already available.

- [Explicit] Szemerédi proved the input for every fixed k using a combinatorial argument. Green and Tao cite it in the statement of the density theorem. [Szemerédi (1975), pp. 199–245](https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27132.pdf)
- [Explicit] Furstenberg gave an independent proof of the same input by passing from a set of integers to a measure-preserving system and proving multiple recurrence. Green and Tao identify this as an available proof and later use its structural perspective. [Furstenberg (1977), pp. 204–256](https://doi.org/10.1007/BF02813304)

### GT02 · Convert existence into a count robust to error

Proposition 2.3 gives a positive lower bound c(k,δ) for the normalized progression count of a function taking values in [0,1] with mean at least δ. An existence result for one progression would provide no margin for the uniform error in the transfer.

- [Explicit] Varnavides obtained a positive proportion of the possible three-term progressions by applying a finite density theorem on many shorter arithmetic progressions and controlling multiplicities. Green and Tao name him at Proposition 2.3. [Varnavides (1959), pp. 358–360](https://doi.org/10.1112/jlms/s1-34.3.358)
- [Parallel] Erdős and Simonovits derived hypergraph supersaturation. An excess of fixed positive edge density over the extremal density forces a positive normalized number of forbidden configurations. It supplies the same kind of numerical margin in a different configuration space. [Erdős and Simonovits (1983), Theorem 1](https://users.renyi.hu/~p_erdos/1983-28.pdf)

### GT03 · Remove local divisibility obstructions

In §9 the authors multiply the small primes together to form W. They study n for which Wn + 1 is prime, with logarithmic weight multiplied by φ(W)/W. Every value of Wn + 1 avoids divisibility by primes dividing W. For a subset of the primes they choose a suitable reduced residue b and use Wn + b. This step is especially concrete at 2, since the unmodified prime weight is concentrated on odd integers.

- [Parallel] Maier counted primes by rows and columns of a matrix with a modulus built from small primes. Coprimality with that modulus controls the columns that can contribute. He exploited short-interval irregularities, while Green and Tao seek a host in which small-prime irregularities have been removed. [Maier (1985), pp. 221–225](https://doi.org/10.1307/mmj/1029003189)
- [Parallel] Shiu chose an auxiliary modulus to control which residue classes in a matrix can contain primes. This yielded arbitrarily long strings of consecutive primes in a prescribed reduced class. The common operation is the deliberate selection of local congruence constraints. [Shiu (2000), pp. 359–373](https://doi.org/10.1112/S0024610799007863)

### GT04 · Dominate a prime weight by an explicit nonnegative sieve weight

Definition 9.3 and Lemma 9.4 use a normalized square of Λ_R(m) = Σ over divisors d of m with d ≤ R of μ(d) log(R/d). At a prime m > R the sum equals log R. Squaring both preserves that known value and gives nonnegativity even on composites. With the stated normalization and short support interval, the weight dominates a constant multiple of the prime weight.

- [Direct] Graham estimated the quadratic mean of a truncated logarithmic Selberg divisor sum. This is the one-point second moment needed to understand the scale of a square such as Λ_R². Goldston and Yıldırım identify Graham’s result explicitly in their §5. [Graham (1978), pp. 83–94](https://www.sciencedirect.com/science/article/pii/0022314X78900100)
- [Explicit] Goldston and Yıldırım used the same truncated approximation to the von Mangoldt function and evaluated products of shifted copies, including repeated factors. Green and Tao identify this research program as the arithmetic source of their majorant and estimates. [Goldston and Yıldırım (2003), §1 and §5, especially (5.3)](https://math.colgate.edu/~integers/d5/d5.pdf)

### GT05 · Test whether distinct linear patterns have the expected weight

Definition 3.1 requires averages of products of ν along bounded-complexity affine-linear forms to equal 1 + o(1) when their nonzero linear parts are pairwise nonproportional. A parallelogram with vertices x, x+h, x+t, x+h+t is a simple example. Propositions 9.5 and 9.8 verify the test for the sieve weight using divisor sums, local Euler factors and estimates from §10.

- [Parallel] Goldston and Yıldırım computed joint correlations for up to three shifted divisor sums. Distinct translates in one variable have proportional linear parts, so their singular series records precisely a geometry outside the general-position test here. Their expansion into divisors and local factors supplies a concrete arithmetic precursor. [Goldston and Yıldırım (2003), Theorem 1.1](https://math.colgate.edu/~integers/d5/d5.pdf)
- [Parallel] Chung, Graham and Wilson characterized dense quasirandom graphs through equivalent tests including the expected counts of small fixed graphs. Graph edges replace affine forms, and subgraph densities replace averages of products of ν. [Chung, Graham and Wilson (1989), pp. 345–362](https://mathweb.ucsd.edu/~ronspubs/89_05_quasi_graphs.pdf)

### GT06 · Allow large correlations when shifts collide modulo small primes

The forms x+hⱼ have the same linear part, so GT05 cannot handle them. Definition 3.2 uses an upper bound expressed through pairwise shift differences and a function with bounded fixed moments. Propositions 9.6 and 9.10 exploit the primes dividing the differences. This is the distinct second pseudorandomness requirement in this proof.

- [Direct] Goldston and Yıldırım’s shift-correlation formula separates multiplicities of shifts and local factors contributed by the residue classes they occupy modulo each prime. It quantifies the arithmetic source of large correlations for the same divisor-sum approximation. [Goldston and Yıldırım (2003), §1, singular series and Theorem 1.1](https://math.colgate.edu/~integers/d5/d5.pdf)
- [Parallel] Gallagher proved an average estimate for prime-tuple singular series while studying moments of prime counts in short intervals. He also used sieve upper bounds. The averaging over exceptional local factors is the comparison here. The Poisson law for prime counts in his paper is conditional on a prime-tuple hypothesis. [Gallagher (1976), §§1–3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DCE557AC8750333E68426FCEEC11858C/S0025579300016442a.pdf/on_the_distribution_of_primes_in_short_intervals.pdf)

### GT07 · Bound a progression count by a uniformity norm

Proposition 5.3 bounds the multilinear progression average by a constant multiple of the smallest U^(k−1) norm of its inputs, plus o(1), under the stated pseudorandom majorization. Repeated applications of Cauchy–Schwarz produce cube configurations. The linear-forms estimates keep the accompanying weights under control.

- [Explicit] Gowers used higher uniformity to control the number of four-term progressions in a dense set. This case already needs cubic information beyond ordinary Fourier uniformity. Green and Tao describe their investigation of Gowers’s arguments in §2. [Gowers (1998), pp. 529–551](https://www.cs.umd.edu/users/gasarch/TOPICS/vdw/gowers-sz-4AP.pdf)
- [Explicit] Gowers extended the bounded-function argument to arbitrary fixed progression length and defined the successive higher uniformity conditions. This second paper treats the entire hierarchy required by the general value of k. [Gowers (2001), §§2–3 and 11](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sz-thm-gowers-proof.pdf)

### GT08 · Turn a failure of uniformity into a bounded witness

In §6 the dual function Df averages a product over the nonzero vertices of a (k−1)-dimensional cube based at x. Pairing it with f restores the missing vertex and gives the U^(k−1) norm raised to 2^(k−1). Lemma 6.1 controls this witness even for a majorized input. Proposition 6.2 then controls averages of ν−1 tested against continuous functions of finitely many such witnesses. These stronger conclusions are central to passing to a bounded model.

- [Parallel] Roth detected an obstruction to the expected number of three-term progressions through a large Fourier coefficient. The corresponding exponential is a bounded witness correlated with the balanced function. The higher-dimensional cube witness and the estimates on its products are further requirements in Green–Tao. [Roth (1953), pp. 104–109](https://doi.org/10.1112/jlms/s1-28.1.104)
- [Parallel] Frieze and Kannan extracted a rectangle when a matrix residual had large cut norm. Its bounded indicator certifies the failure of the approximation and suggests the next correction. The witness here lives on a pair of index sets. [Frieze and Kannan (1999), cut decomposition](https://www.math.cmu.edu/~af1p/Texfiles/matrix.pdf)

### GT09 · Project onto the structure detected by the witnesses

Section 7 discretizes level sets of dual functions and generates a finite σ-algebra from them. Proposition 7.3 ensures that the conditional expectation of ν is close to 1 outside an exceptional set of small ν-mass. Proposition 8.1 then uses E(f | B) as the bounded structured part off that set. This bound is essential because the original function can have large spikes.

- [Explicit] Furstenberg passed to factors of a measure-preserving system in proving multiple recurrence. Green and Tao explicitly invoke his structural argument before constructing their finite σ-algebra. [Furstenberg (1977), ergodic structure and recurrence argument](https://doi.org/10.1007/BF02813304)
- [Parallel] Host and Kra identified the structured part determining the limit of Conze–Lesigne averages of three translated bounded functions. This is a characteristic-factor comparison. Their convergence result concerns a measure-preserving system, while Green and Tao must also control a finite, unbounded majorant on the atoms of a partition. [Host and Kra (2001), pp. 493–509](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/convergence-of-conzelesigne-averages/7BD006AF35E7E6425EBF083936F7DA27)

### GT10 · Force the refinement to stop by an energy increment

Proposition 8.2 refines the factor when the residual is insufficiently uniform. Each unsuccessful stage increases the squared L² norm of the projected component off the exceptional set by a fixed amount. Its bounded energy permits only a bounded number of such stages. This gives Proposition 8.1 with a complexity bound independent of N.

- [Explicit] Szemerédi’s graph regularity argument refines a partition to increase a bounded quadratic index when many pairs are irregular. Green and Tao name this comparison directly in §8. [Szemerédi (1978), *Regular partitions of graphs*, pp. 399–401, author’s publication record](https://www.renyi.hu/~szemered/pub.html)
- [Direct] Frieze and Kannan subtract a cut matrix correlated with the current residual, decreasing its squared Frobenius norm until the cut norm is small. The energy runs in the opposite direction because the quantity tracked is the residual. [Frieze and Kannan (1999), construction of the cut decomposition](https://www.math.cmu.edu/~af1p/Texfiles/matrix.pdf)

### GT11 · Transfer a dense extremal theorem to a sparse host

Theorem 3.5 follows by expanding the progression count into terms involving the structured part and the uniform error. GT02 supplies a positive lower bound for the all-structured term. GT07 controls every term with a uniform input. Positive relative density in the sparse host therefore suffices. The new ingredient identified in the original abstract is this arbitrary-length transference principle.

- [Parallel] Kohayakawa, Łuczak and Rödl proved that sufficiently dense subsets of a suitable sparse random set of integers contain three-term progressions. Green and Tao point to this theorem in their introduction. The random host and the fixed length are material restrictions of the earlier theorem. [Kohayakawa, Łuczak and Rödl (1996), pp. 133–163](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/75/2/109002/arithmetic-progressions-of-length-three-in-subsets-of-a-random-set)
- [Parallel] The same authors proved a different relative extremal theorem for random graphs. Above the requisite edge probability, keeping more than a 2/3 + η fraction of the host edges forces a four-clique with high probability. Their sparse regularity argument transfers the dense Turán threshold to a random host. [Kohayakawa, Łuczak and Rödl (1997), main theorem](https://www.ime.usp.br/~yoshi/MSs/k4/k4.pdf)

### GT12 · Recover an actual progression of primes

In §9 the chosen f vanishes off a short interval and off the transformed primes within it. The normalized contribution from r = 0 is O((log N)^k/N). Every surviving cyclic progression in that interval lifts to the integers and the affine map n ↦ Wn+b preserves progressions. For the relative-density theorem §11 selects a class b where the prescribed prime subset has enough mass. The following two comparisons concern the endpoint and show what earlier proofs actually reached.

- [Parallel] Van der Corput’s application of Vinogradov’s exponential-sum method gave infinitely many three-term progressions of actual primes. It supplied the all-prime endpoint for a single nontrivial length by another route. [Van der Corput (1939), pp. 1–50](https://doi.org/10.1007/BF01597346)
- [Parallel] Heath-Brown obtained infinitely many four-term progressions with three primes and a fourth term having at most two prime factors. This isolates exactly the unresolved fourth primality condition at that length. [Heath-Brown (1981), pp. 396–414](https://doi.org/10.1112/jlms/s2-23.3.396)

## What the dates reveal

Three closer historical links sit alongside the journal-only scoreboard. Ben Green’s three-term theorem for dense subsets of the primes was already public on 25 February 2003. It uses reduced classes modulo a product of small primes, a smoothed bounded model, and a Varnavides lower bound. Its 2005 journal date would hide a direct predecessor of GT02, GT03 and GT11. [Green’s first version (2003)](https://arxiv.org/pdf/math/0302311v1) · [Green’s journal article (2005)](https://annals.math.princeton.edu/2005/161-3/p11)

At the higher-order end, the note following Green and Tao’s definition (6.3) credits Host and Kra and also cites Assani. The Host–Kra paper was received in 2002 and accepted in November 2003. Assani’s paper on pointwise convergence of punctured cube averages was publicly posted in May 2003. These references explain why the geometry of the witness in GT08 had genuine mathematical antecedents, while its boundedness against this sieve majorant and the resulting joint tests still required a new argument. [Host and Kra, publication history](https://annals.math.princeton.edu/2005/161-1/p08) · [Assani, Theorems 1–2 (2003)](https://arxiv.org/abs/math/0305403)

On the arithmetic side, Goldston and Yıldırım’s general k-correlation estimate was public in September 2002. Green and Tao also say in the first version that Granville drew their attention to this work and Goldston gave them a preprint. The printed paper credits Proposition 9.5 more specifically to a generalization of Proposition 2 of its reference [17]. The subsequent public record of that separate reference is insufficient on its own to date the authors’ private access. [Goldston and Yıldırım, first version, Theorem 1.1 (2002)](https://arxiv.org/pdf/math/0209102v1) · [Green and Tao, original acknowledgments (2004)](https://arxiv.org/pdf/math/0404188v1) · [Green and Tao, remarks after Proposition 9.5 (2008)](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p03.pdf)

**Historical conclusion.** All twelve units have two earlier uses or related results at the level indicated. The narrow comparison that matters for originality is whether an older argument already gives Theorem 3.5 with hypotheses strong enough for counting and weak enough for the prime majorant to satisfy them. None of the paired sources supplies that interface. Dense Szemerédi alone gives no information at density about 1/log N, sieve correlation estimates alone count a larger weighted set, and a result for three prime terms does not cover higher orders. The theorem comes from proving the missing implications between those facts.
