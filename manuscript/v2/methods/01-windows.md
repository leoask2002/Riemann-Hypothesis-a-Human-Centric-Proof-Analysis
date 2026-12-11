# Windows, smoothing and character families

The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors.

## A01 · Whole good windows at arbitrarily late scales

[Input 519471](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean#L11) · [Consumer 552455](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/Imports.lean#L8) · [WindowInequalityOfArtinInputs, line 17](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L17) · **derived from stated inputs**

**Role in the argument.** Assume a fixed finite family, 0<θ<1, λ=1+δ>1 and a single C. For each lower threshold choose Y beyond it with G(y)≤Cy^θ for every Y≤y≤Y^λ. For any η>0 use R(y)=|C|y^θ. Its weighted integral is |C|δ log Y, eventually ≤Y^η. Thus each η has arbitrarily late integral windows. Tied data may produce different hosts at different y. The fixed family identity in A07 is what makes this one hypothesis about G. The consumer formB uses C=1 and δ=λ−1.

**1.** [Kaczorowski & Pintz, Oscillatory properties I (1986), Theorem 1, (2.2)–(2.3), Corollary 1](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf) (1986). Under their Mellin-continuation and real-axis hypotheses, Kaczorowski and Pintz force a sign change with oscillation of size x^(Θ−ε) in every sufficiently late [Y^(1−ε), Y]. A positive excursion contradicts a sufficiently small uniform upper bound. Their hypothesis at the real boundary needs its own treatment here.

**2.** [Kaczorowski and Pintz, (1.7)–(1.8) and Corollary 2](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1987.Kaczorowski_2.pdf#page=3) (1987). For irreducible algebraic integers counted by norm, they obtain oscillation in each late power interval, assuming the indicated Hilbert class field zeta function has no real zero in [1/2,1) and has a simple zero to the right of the critical line. This is a second problem in the same tradition.

**Scope.** A signed oscillation in each sufficiently late power interval contradicts an everywhere-small upper bound there. Kaczorowski–Pintz establish this implication under their own Mellin and real-axis assumptions. The construction that supplies favorable windows for the same arithmetic sum is separate.

## A02 · Choose the loss after seeing the alleged zero

[Input 933521](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L68) · [Consumer 933522](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L83) · [ZeroFreeAllOfTopG, line 30](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean#L30) · **derived from stated inputs**

**Role in the argument.** Fix a proposed zero s with β=Re s>½. Set m=min(β−½,½)>0 and θ=½+m/2. For K=e_D+e_L+7 and a construction ceiling ε₁>0 set ε=min(ε₁/2,m/(2(|K|+1))). Then 0<ε<ε₁ and Kε≤m/2. Obtain the ε-family only now. At y≥max(1,x₁), exponent monotonicity upgrades its y^(½+Kε) estimate to y^θ. ½<θ<min(1,β). The contradiction uses θ<β.

**1.** [Kaczorowski & Pintz, Oscillatory properties I (1986), Theorem 1 and proof (3.29)–(3.33)](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf) (1986). An arbitrarily small exponent loss in their oscillation theorem allows a threshold strictly below the singularity exponent. The minimum in the project additionally respects the geometric construction’s admissibility ceiling.

**2.** [Bombieri & Lagarias, Complements to Li’s criterion (1999), Theorem 1(c) and its converse](https://websites.umich.edu/~lagarias/doc/bombieri.pdf) (1999). For any fixed exponential allowance ε, a multiset point in the forbidden half-plane can generate exponential growth exceeding that allowance when ε is chosen small enough. The test sequence consists of Li-type coefficients.

**Scope.** Choosing the allowable loss after fixing a hypothetical singularity appears in earlier oscillation proofs. The geometric admissibility ceiling and the numeric loss in this proof must still be checked.

## A03 · Smooth a prime-power cutoff and transform the ramp

[Input 519497](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L65) · [Consumer 519498](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L116) · **derived from stated inputs**

**Role in the argument.** Let Pχ(y)=ΣΛ(n)χ(n)(y/n−1)₊. The n-th Mellin integral on y≥n is n^(−s)[1/(s−1)−1/s]. For q=Re s>1 absolute summation costs ΣΛ(n)n^(−q)/[q(q−1)], finite. Expanding the absolutely convergent Euler product yields M Pχ(s)=−(L′/L)(s,χ)/[s(s−1)]. Integrals after centering feed A04 and the pole calculation.

**1.** [Languasco & Zaccagnini, A Cesàro average for an additive problem, §1, main theorem](https://arxiv.org/abs/1806.04930) (2018-06). Cesàro weights on counts of representations as sums of two prime powers lead to an explicit expansion over ζ zeros. The additive counting problem and the order of smoothing change.

**2.** [Bombieri & Lagarias, Complements to Li’s criterion (1999), §3, especially (3.5)](https://websites.umich.edu/~lagarias/doc/bombieri.pdf) (1999). A cut-off Mellin test in the Guinand–Weil formula produces a weighted von Mangoldt sum and explicit archimedean terms for Li coefficients. Its weight differs from this ramp.

**Scope.** Smoothing a prime or prime-power sum and transforming its weight to expose zeros has comparable arithmetic uses. The particular linear ramp and its exact rational multiplier depend on this choice of weight.

## A04 · Center the sum to cancel the unwanted pole at one

[Input 519492](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiModOne.lean#L115) · [Consumer 519508](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L137) · [mellinGchiOfNeOne, line 116](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L116) · **derived from stated inputs**

**Role in the argument.** For nonprincipal χ write D=L′/L, analytic at 1 by boundary nonvanishing. Add yD(1), contributing D(1)/(s−1) to the transform. Its residue cancels −D(1). For modulus one write h=s−1 and ζ=h⁻¹+γ+O(h), so −(ζ′/ζ)/[s(s−1)]=h⁻²−(1+γ)h⁻¹+O(1). Subtract y log y and add (1+γ)y. The continuations now have removable singularities at one. Zeros elsewhere keep their residues.

**1.** [Mahatab & Mukhopadhyay, Measure-theoretic aspects of oscillations of error terms, §2, Theorem 1](https://arxiv.org/abs/1512.03144) (2015-12). Their error-term transform separates residues producing main terms from the summatory function before studying the singularities of the remainder. It applies to several arithmetic error distributions.

**2.** [Kuo & Murty, On a conjecture of Birch and Swinnerton-Dyer (2005), introduction and §4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4850E213441EB81915C2D2C5587C74D4/S0008414X00018733a.pdf/on-a-conjecture-of-birch-and-swinnerton-dyer.pdf) (2005). For an elliptic curve Kuo and Murty isolate an explicit logarithmic main term and constant, then use analytic continuation and Landau oscillation on the remaining error, conditionally on their stated Birch–Swinnerton-Dyer hypothesis.

**Scope.** Removing the residue terms from an arithmetic sum before studying its remaining transform is already a number-theoretic method. Each observable requires its own centering constants.

## A05 · Read a zero and its multiplicity as a simple pole

[Input 519464](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LogDerivLocal.lean#L9) · [Consumer 519505](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L22) · [poleData, line 137](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L137) · **derived from stated inputs**

**Role in the argument.** Away from s=0,1 suppose L(s) has a zero of order m at ρ. Factor L=(s−ρ)^m h with h(ρ)≠0. Hence D=m/(s−ρ)+h′/h and the transform residue is −m/[ρ(ρ−1)]. A regular nonzero value gives m=0. Finiteness of the family and isolated zeros of nonidentically-zero holomorphic functions give a locally finite pole set in Re s>0, including after removal at one.

**1.** [Thorner & Zaman, Least prime ideal in Chebotarev (2017), §2B, Lemmas 2.1–2.2](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf) (2017). For Hecke L-functions a logarithmic derivative counts zeros with their multiplicities and the differentiated formula equates prime-ideal sums to inverse powers of distances from zeros.

**2.** [Riemann, On the number of primes (1859), completed ξ and zero-count contour](https://web.williams.edu/Mathematics/sjmiller/public_html/1/addcomments/RiemannPaper_1859_EZeta.pdf) (1859). Riemann integrates d log ξ around a contour to count roots and relates their positions to prime counting. A zero of order m contributes m to the argument-principle count.

**Scope.** The logarithmic derivative turns a zero of order m into a pole of residue m in previous zero-counting and explicit-formula arguments. The extra multiplier changes that residue in this application.

## A06 · Keep shared zeros visible in a positive character combination

[Input 519510](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L248) · [Consumer 519483](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13) · [poleData, line 335](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L335) · **derived from stated inputs**

**Role in the argument.** For real y, conjugating Gχ(y) gives Gχ⁻¹(y). Its real part is their half-sum. The continued family transform is Σᵢ(aᵢ/2)(Φχᵢ+Φχᵢ⁻¹). Multiplicities are nonnegative, and a zero at one index gives one positive integer in the sum. The residue is a common nonzero factor −1/[ρ(ρ−1)] times a positive real S. For real ρ in the open strip its residue is positive. The real-axis branch in A14 uses that sign.

**1.** [McCurley, Explicit zero-free regions for Dirichlet L-functions (1984), Theorem 1](https://doi.org/10.1016/0022-314X%2884%2990089-1) (1984). McCurley’s family product retains the zeros of its holomorphic factors in the interior strip. When logarithmically differentiated, integer multiplicities add. The project allows positive real weights without needing a globally single-valued product to those powers.

**2.** [Balog and Ono, §3 before Lemma 3.2, (3.2)](https://uva.theopenscholar.com/files/ken-ono/files/062.pdf#page=9) (2001). For a cyclic subgroup, the Dedekind zeta product counts all the constituent zero orders when bounding a sum over zeros of Hecke functions. Holomorphy in the strip rules out cancellation of orders.

**Scope.** In a product of L-functions the log derivative adds zero multiplicities without cancellation at a shared interior zero. Using positive real weights extends the same arithmetic observation.

## A07 · Keep one target inside a family and return to it

[Input 932730](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105) · [Consumer 932732](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L121) · [LevelFamily, line 41](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L41) · **derived from stated inputs**

**Role in the argument.** Fix the primitive target ψ of modulus N and let H=⟨ψ⟩ in the finite character group of level N. K is the finite SET image of H under primitive induction. duplicate images are removed. For χ=ψ, its conductor is N, its change of level is the identity and its primitive representative is ψ itself. Thus exponent one supplies ψ∈K. Inversion commutes with primitive induction because induction commutes with inversion and the two conductors divide one another. The trivial element maps to the unique conductor-one character. Write o=|H|. Level.ofSub has psK=none, which makes the weights a₁=1 and aχ=1/(3o+1)>0 for χ≠1. All these depend only on ψ. For every y, separate the conductor-one term of the finite sum. On 1≤n≤⌊y⌋ the ramp (y/n−1)₊ equals y/n−1. The zero index contributes zero. For ψ′∈K nonprincipal the two definitions have identical logarithmic-derivative corrections. For a primitive principal ψ′ its level is one, so ψ′(n)=1 at every integer and the principal corrections agree. This proves both the real identity G_F(y)=G_Λ(y) and ZeroFree(F,θ)↔∀ψ′∈K, ZeroFreeAbove(ψ′,θ). It is an equality of the observable at all arguments, including its weights, before any window is selected. Assume the arithmetic producer gives a window for this level. At each y its bound on G_Λ(y) transfers to this same G_F(y). If L(ρ,ψ)=0 with θ<Re ρ<1, the index ⟨ψ,ψ∈K⟩ gives mψ(ρ)≥1. The half-sum of χ and χ⁻¹ in A06 yields Sρ=½Σaχ(mχ(ρ)+mχ⁻¹(ρ))≥aψ/2>0. The nonzero residue −Sρ/[ρ(ρ−1)] and its positive real sign for real ρ feed respectively both branches of A14. The output on K therefore applies to the named ψ. The nonprincipal weights alone need no lower bound uniform over varying target ψ. A07 establishes identity and noncancellation for each fixed target. G01/G17 and the arithmetic bounds must supply the host and window to which that identity is applied.

**1.** [Iwaniec and Kowalski, Theorems 11.8, 11.11, 11.13 and Lemmas 11.21–22, pp. 287–288](https://people.math.ethz.ch/~kowalske/ik-ant-exp-sums.pdf#page=21) (2004). Trace lifts of additive characters express point counts for the Artin–Schreier curve as a family of Kloosterman sums. Bounds on all extension degrees and positive multiplicity bound the reciprocal roots of the original character.

**2.** [Kowalski, §4.2, Proposition 4.14, Lemma 4.15 and Theorem 4.17, pp. 50–52](https://people.math.ethz.ch/~kowalski/exponential-sums-elementary.pdf#page=52) (2021). Norm lifts of multiplicative characters count the points of yᵈ=g(x). Bounds on even extension degrees control the power sums of squared roots, recovering the bound for the original polynomial sum.

**Scope.** The two root bounds concern families of finite-field sums. The target identity and the number-field interval bound have their own inputs.
