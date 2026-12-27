# Cohomology, exceptional intervals and prime costs

The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors.

## G08 · Bound a locally trivial global cohomology group by duality

[Input 673387](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNineTerm/PoitouTateNormalisedHolds.lean#L13) · [Consumer 673388](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNineTerm/PoitouTateNormalisedHolds.lean#L18) · [PoitouTateDualityOfNormalised, line 223](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/PoitouTateDualityOfNormalised.lean#L223) · **open on original inputs**

**Role in the argument.** For finite ℓ-primary modules, prescribed continuous action and local data, form the normalized nine-term sequence. Kernels of localization are paired with dual kernels. Finiteness and the product of local factors can then bound a global kernel after the local terms and chosen twist are identified. At ℓ=2 the real places require the specified treatment or totally complex base. The exact sequence and duality have historical inputs. A duality pairing alone leaves the sizes of the dual and local kernels uncontrolled. The remaining inference is the particular negative-twist inequality uniformly over the fields of the arithmetic window.

**1.** [Geisser–Schmidt, Theorems A–B](https://arxiv.org/abs/1709.06913) (2017-09). Geisser and Schmidt prove Poitou–Tate exact sequences for arithmetic schemes, pairing global groups with local conditions and dual coefficients.

**2.** [Mazur–Rubin, §§1–2 and dual Selmer group](https://www.numdam.org/item/10.5802/jtnb.933.pdf) ([2013-12-14](https://arxiv.org/abs/1312.4052)). Mazur and Rubin use global duality for Selmer structures and Kolyvagin systems to bound the dual Selmer group in higher core rank.

**Scope.** Selmer bounds obtained by Poitou–Tate duality and local conditions provide a comparable arithmetic application. The particular negative twist and uniformity across fields remain specific.

## G09 · Control every layer by passing to a cyclotomic tower

[Input 508304](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PublishedTheorems/FerreroWashington.lean#L7) · [Consumer 479514](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/FerreroWashingtonIndex/FerreroWashington.lean#L104) · [ABoundOfIsTower, line 7](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AdditiveValuationNorms/ABoundOfIsTower.lean#L7) · **derived from stated inputs**

**Role in the argument.** In the cyclotomic ℤℓ-tower over the abelian field K take X=lim Cl(Kₙ)[ℓ∞] under norm. The structure theorem and μ=0 make X finitely generated over ℤℓ. Beyond a finite layer, a prime over ℓ is totally ramified, so the next layer is disjoint from the Hilbert ℓ-class field. Reciprocity makes its class norm onto. Projection from X is then onto every sufficiently late class group. Thus dim over 𝔽ℓ of Cl(Kₙ)/ℓ is at most dim X/ℓX. Enlarge r for the finitely many earlier layers. Cardinality is at most ℓʳ. The specified roots, including i at 2, put K(μ_{ℓⁿ}) in the cyclotomic tower. The uniform exponent is a rank bound. The full class number may grow. This derivation supplies the tower-rank ingredient only. the conversion to ABound requires additional cohomology.

**1.** [Ferrero–Washington, main theorem, main vanishing theorem, Annals of Mathematics 109, pp. 377–395](https://annals.math.princeton.edu/1979/190-2/p05) ([1979-03](https://annals.math.princeton.edu/1979/109-2)). Ferrero and Washington prove vanishing of the cyclotomic μ-invariant for abelian number fields, the named tower input.

**2.** [Kida, introduction and §4](https://www.jstage.jst.go.jp/article/tmj1949/31/1/31_1_91/_pdf/-char/en) (1979). Kida studies inverse limits under norm and computes the λ-invariant and onset of stable class-number growth in cyclotomic ℤ₂-extensions of imaginary quadratic fields.

**Scope.** Cyclotomic Iwasawa theory already controls class-group behavior across a tower. The precise assertion used here is a rank bound, which permits growth in the full class number.

## G10 · Split the obstruction by parity and treat 2 separately

[Input 482687](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/LayerLe.lean#L22) · [Consumer 482631](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean#L86) · [LengthEqAddEigen, line 127](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L127) · [AdmissibleOfPageN, line 110](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/AdmissibleOfPageN.lean#L110) · **derived from stated inputs**

**Role in the argument.** Over odd primes the projectors (1±c)/2 separate the conjugation signs. The dyadic contribution requires a separate integral bound. The recombination uses the two-adic base estimate, the bound for exceptional centers, small-twist control and the critical-sign odd budget. The opposite odd budget is an input from G14.

**1.** [Yu, Main Theorem, §2, (2)](https://koreascience.or.kr/article/JAKO201510534325800.pdf#page=2) (2015). For a biquadratic extension, the sign projectors split the regular module after inverting two. The integral formula under finiteness of Tate–Shafarevich groups accounts separately for the powers of two. Describing the integral twist by sign projectors is our interpretation.

**2.** [Qiu, Theorem 4.1 and (4.1)–(4.2)](https://arxiv.org/pdf/1003.4393#page=18) ([2010](https://arxiv.org/abs/1003.4393)). Restriction and corestriction separate the odd-primary parts of a curve and its quadratic twist. Local and global norm indices account for the dyadic correction on the same Heegner field. This refines the earlier quadratic work of Yu.

**Scope.** A decomposition after inverting two leaves a separate integral problem at two. Neither order formula bounds the required moving obstruction.

## G11 · At most one bounded integer can approach a fixed ℓ-adic center this closely

[Input 484240](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Exc.lean#L7) · [Consumer 484259](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/PartA.lean#L24) · [SecondBound, line 19](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/SecondBound.lean#L19) · **derived from stated inputs**

**Role in the argument.** Let a=⌊logℓ Z⌋ for Z≥1. If two distinct integers in [1,Z] are within the strict ball of radius ℓ⁻ᵃ about the same center, their difference is divisible by ℓ^(a+1)>Z, impossible. The union over R centers has at most R integers. Outside it every distance is at least ℓ⁻ᵃ, so substitution in ABound yields the FirstBound used by partA. Empty intervals and repeated centers only reduce the count. ABound and its centers are the input. Replacing < by ≤ in the ball would lose the extra power of ℓ.

**1.** [Böhm–Decker–Fieker–Pfister, rational reconstruction, Lemmas 4.2–4.3](https://arxiv.org/abs/1207.1651) (2012-07). rational reconstruction identifies a bounded fraction from modular information using divisibility of a bounded cross-difference, including a version tolerant of bad primes.

**2.** [Heath-Brown, determinant method for rational points, evaluation determinant, PDF pp. 18–20](https://arxiv.org/abs/math/0405392) ([2002-03](https://annals.math.princeton.edu/articles/category/2002/155/155-2)). Heath-Brown's determinant method forces an integer determinant to vanish by comparing its p-adic divisibility with its archimedean size.

**Scope.** Rational reconstruction proves uniqueness by making a bounded integer difference divisible by a modulus larger than its absolute value. This is the same local-to-global uniqueness test with a different parametrization.

## G12 · Choose an entire good interval after excluding exceptional twists

[Input 484240](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Exc.lean#L7) · [Consumer 484259](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/PartA.lean#L24) · [Window1, line 23](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Window1.lean#L23) · **derived from stated inputs**

**Role in the argument.** A uniform bound on the number of exceptions leaves a whole late interval on which each exceptional h with h≤x^Ct already satisfies h≤x^η. The forbidden middle range is avoided at every scale. Transport both endpoints to the required window.

**1.** [R. Zhang, proof of Lemma 2.3 after (7), pp. 4–5](https://arxiv.org/pdf/1309.2373#page=4) (2013). A degree-n polynomial can spoil at most n of n+1 disjoint pairs of annuli around reflected centers. One entire annulus is clear at both centers. Passing to reciprocal scales is our change of variable.

**2.** [Barker and Prange, Proposition 6.5, Lemma 6.6, Corollary 6.7](https://prange.perso.math.cnrs.fr/papers/quantconc.pdf#page=56) ([2021](https://doi.org/10.1007/s00220-021-04122-x)). Summing velocity and pressure powers over disjoint annuli forces one annulus below a regularity threshold. Local estimates then hold on an interior annulus over a time interval. The journal publication supplies the date.

**Scope.** These selections use a finite root count or an energy bound. The target must supply its own budget for exceptional twists and its own interval width.

## G13 · Pay for all coefficient primes with one nonzero integer

[Input 500262](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110) · [Consumer 500574](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49) · [FPropGKU, line 131](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L131) · [SumOut, line 167](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L167) · **open on original inputs**

**Role in the argument.** Choose the finite orbit of characters with given kernel H. Complex automorphisms preserve the kernel and permute the orbit. hC yields N≠0, a size bound and local divisibility before ℓ is quantified. Therefore Σℓ∈P vℓ(N)logℓ ≤ log|N| for every finite P, by factorization. The count consumer needs valuations controlling the cohomology lengths on this very orbit. The determinant precedent already aggregates valuations of one integer. The orbit-specific nonzero integer with size and local length bounds still needs the Kato, rigidity and automorphic hypotheses in CountI. separate nonzero integers for each ℓ are insufficient.

**1.** [Salberger, global determinant method, §1, Lemma 1.4 and use on PDF pp. 11–12](https://research.chalmers.se/publication/535246/file/535246_Fulltext.pdf) ([2023](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/plms.12508)). Salberger's global determinant method combines divisibility from multiple primes into a single determinant and bounds its size in counting rational points.

**2.** [Gallagher, larger sieve, Theorem 1, pp. 77–78](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf) (1971). Charge prime powers dividing nonzero differences of survivors against their logarithmic sizes. Combining the charges gives the log of a single positive product over unordered pairs. This restatement supplies no comparison between trace valuations and the required cohomology length.

**Scope.** Global determinant methods already charge local divisibility at many primes against one fixed nonzero integer. The connection from that integer to this cohomology length is additional.

## G14 · Separate the exceptional coefficient primes and sum the complementary cases

[Input 482731](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L50) · [Consumer 482677](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L16) · [SumOut, line 73](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L73) · [SumOut, line 167](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L167) · **open on original inputs**

**Role in the argument.** The coefficient-prime partition and its sum close with uniform constants. The joint orbit budget and the interior layer-to-obstruction estimates remain open.

**1.** [Kellner, Corollary 7.3, p. 434](https://doi.org/10.1090/S0025-5718-06-01887-4) (2007). For ζ(1−2e) the exceptional primes satisfy p−1 dividing 2e. Their powers account for the denominator. The other nonunit factors account together for the numerator. Summing both logarithmic costs over a weight range is a deduction from the paper’s per-weight formula.

**2.** [Voight, Lemma 1.1, Propositions 1.3 and 2.2, (7)–(14)](https://jvoight.github.io/articles/higherrel-062618.pdf#page=4) (2008). For higher relative class numbers of absolutely abelian CM fields, higher roots of unity and a special-value numerator account for exceptional and ordinary primes together. Voight fixes the weight in the asymptotic. Summation over varying weights is our deduction.

**Scope.** The precedent is the prime accounting in each special-value formula. Its use over a range is our consequence. Neither formula bounds the actual noncritical cohomology.
