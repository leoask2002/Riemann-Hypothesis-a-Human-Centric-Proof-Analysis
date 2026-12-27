# The noncritical odd-prime sum as one real class-group quotient

The earlier reconstruction gives a test modulo p for whether a weight contributes. The required sum counts the whole group, including the difference between elementary divisors of order p and p to a very large power. Here is an exact test at every depth. For primes beyond the weight cutoff it measures all weights using one quotient per prime and depth. This leaves an explicit class-number estimate to prove. [Earlier residual test](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-1/arithmetic.md) · [Original finite-prime and weight sums, lines 10–43](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L10-L43)

## Statement

Let E be a finite abelian extension of the rationals, p an odd prime unramified in E, h a positive integer with p−1 not dividing h, and a≥1 an integer. Set R=ℤ/pᵃℤ, K=E(μ), where μ is the group of roots of unity of order dividing pᵃ, and K⁺ its maximal real subfield. Write Δ=Gal(K/E). Its cyclotomic character identifies Δ with R×. Let δ correspond to a generator u of R×. Write M=Cl(K⁺)/pᵃCl(K⁺), with its action induced by δ. A choice of basis of the order-pᵃ coefficient module identifies its additive group with R. All group orders below are independent of these choices.

Write Z(E,p,h) for the strict kernel on H¹ with coefficients A=(ℚₚ/ℤₚ)(−h), unramified away from p at finite primes and zero at every place above p. Its noncritical summand N(E,p,h) is the eigenspace of complex conjugation with eigenvalue (−1)ʰ. The two signs are direct summands since 2 is a unit. For a real E use its trivial complex conjugation action on the cohomology of E. Then

$$
 |N(E,p,h)[p^a]|=\left| M/(\delta-u^{-h})M\right|.                 \tag{1}
$$

For an integer H≥2 and p>H, put

$$
 P(T)=\prod_{h=1}^{H-1}(T-u^{-h})\ \in R[T].
$$

The following equality concerns simultaneous truncated lengths, with natural logarithms and a single class group:

$$
 \sum_{h=1}^{H-1}\log |N(E,p,h)[p^a]|=\log|M/P(\delta)M|.        \tag{2}
$$

In particular if the right side agrees at a and a+1, the value already equals the sum of the full lengths at this E,p,H. The class groups in the two computations belong to different levels and their quotients need only be compared by order.

## Proof of the finite-depth descent

Each completion of E at p is unramified over ℚₚ. The p-power cyclotomic extension of ℚₚ is totally ramified, so the local and global cyclotomic images over E are both ℤₚ×. A tame unit whose hth power differs from one modulo p acts on A with no nonzero fixed element. Thus A has zero invariants globally and at every place over p. The exact sequence for multiplication by pᵃ identifies Z(E,p,h)[pᵃ] with the strict kernel for A[pᵃ] itself: the global lift is unique, and local zero in divisible coefficients is equivalent to local zero at this finite level. The global finite-coefficient group uses the Galois group unramified outside p, which is legitimate because the coefficients are unramified there. [Pinned strict local conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L50-L78)

The full finite cyclotomic group Δ can have order divisible by p. Its subgroup of order p−1 acts without invariants on A[pᵃ], and its higher cohomology vanishes by averaging. The group extension spectral sequence for this normal subgroup therefore gives Hⁱ(Δ,A[pᵃ])=0 for every i, including i=1,2. The same holds locally because the whole group Δ is the decomposition group at each place over p. Inflation–restriction now identifies both global and local H¹ over E with the Δ-invariants over K. Restriction at finite primes away from p uses the groups already unramified there. This proves descent of the strict kernel even when a>1. At this point the absolute Galois group of K acts trivially on the finite coefficients.

Over K the kernel consists of additive characters of the ideal class group which vanish on the primes over p. The ordinary class group suffices at odd p. All primes over p are fixed by Δ, because each is totally ramified over E. If φ is Δ-equivariant, its value on any such prime class is fixed by u^(−h), so that value is zero already. Hence the ordinary class group may be used without quotienting by these primes. The equivariance condition is φ(δx)=u^(−h)φ(x). This yields a description of the full group before projection to the noncritical part. [Class field theory and the Artin map](https://math.mit.edu/classes/18.785/2017fa/LectureNotes28.pdf) · [Earlier mod-p class-group comparison, Theorems 2.5 and 3.1](https://math.mit.edu/~poonen/papers/Kheuristic.pdf#page=5)

Complex conjugation acts on such a character by sending φ(x) to (−1)ʰφ(cx), with c the conjugation on K. Requiring eigenvalue (−1)ʰ therefore means φ(cx)=φ(x). At an odd prime the norm and ideal-extension maps identify the plus part of the p-class group of K with the p-class group of K⁺. One composite is multiplication by two and the other is 1+c. These maps commute with Δ. The condition on δ now gives precisely the R-dual Hom(M/(δ−u^(−h))M,R). A finite module killed by pᵃ and its R-dual have the same order, by checking each cyclic factor. This proves (1).

For p>H the residues u^(−h) are pairwise distinct modulo p. The principal ideals generated by T−u^(−h) in R[T] are pairwise comaximal. The Chinese remainder isomorphism, tensored with M using T=δ, gives the direct sum of the individual quotients, with their product polynomial in the single quotient on the right of (2). This does not assume semisimplicity of the principal-unit group. Lastly each side of (1) on the strict-group side grows monotonically with a. If any element has order greater than pᵃ, a multiple of it has exact order p^(a+1). A plateau of the sum for consecutive depths is therefore decisive for **every** included weight. At a single depth positive rank allows arbitrarily long cyclic factors.

## Which estimate would close this part

On an eligible page at scale x, take H=⌊x⁴⁰¹⌋ and the existing prime cutoff P₀=exp(x^ε/8), meaning exp((x^ε)/8). For fixed ψ,ε>0 and sufficiently large x one has P₀>H and P₀>f, where f is the conductor bound with log(2f) ≪ x^(ε/5)log²(2x). Every exterior prime p>P₀ therefore satisfies the hypotheses. For any finite set of such primes the sum of their full noncritical costs equals the supremum over a single common integer a≥1 of the sum of the right sides of (2). This follows by monotonicity and finiteness of the set of weights and primes. A uniform bound on those explicit quotients at every a and finite prime set, with the required remaining budget and common window, is necessary and sufficient for this exterior contribution. The small-prime deep layers and geometric estimates retain their separate obligations. Bounding the full class numbers by Minkowski at conductor fpᵃ introduces degree growing with pᵃ and gives no uniform estimate in a. Dropping the product polynomial would discard the restriction to the actual weights. [Earlier residual-depth budget and cutoff](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-3/moving-classes.md)

At E=ℚ and depth one, varying h over the even integers 2,4,…,p−3 tests all nontrivial even characters of Cl(ℚ(μₚ)). Its trivial p-component is zero by norm to ℚ and degree p−1. Thus blanket vanishing for those weights at every prime includes Vandiver's conjecture. A bound on the orders in (2) allows nonzero terms. The old depth-one comparison already identified this issue. The additional results here are finite-depth descent to ordinary real class groups, the simultaneous polynomial quotient, and the rigorous plateau test. These have mathematical derivations and a finite algebra replay. An independent proof review remains outstanding. [Kurihara, 1992, Corollary 1.5](https://www.numdam.org/item/CM_1992__81_2_223_0.pdf) · [Vandiver's conjecture and Soulé's work](https://mathweb.tifr.res.in/~eghate/vandiver.pdf)
