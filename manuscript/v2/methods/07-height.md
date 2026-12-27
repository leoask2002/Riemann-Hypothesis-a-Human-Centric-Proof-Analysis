# Theta averages, sections, divisibility and height

The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors.

## G23 · Compute a theta average from an Eisenstein special value, with its normalization

[Input 700172](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/LatticeBasics/HypothesesS.lean#L11) · [Consumer 702927](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/Reductions/FiniteClosure/TheoremKOfMod.lean#L26) · [SiegelWeilStd, line 8](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/SiegelWeilStandard/SiegelWeilStd.lean#L8) · [EveryCharacterOfLiteratureOfVWin, line 561](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L561) · **derived from stated inputs**

**Role in the argument.** Rational Darboux intertwiner on Schwartz. l is c times evaluation, c nonzero. the same c calibrates the lattice theta distribution. Both splittings coincide by invariant evaluation and rank-one generation. Base.IsGood is everywhere unramified, so the actual hyperbolic compact is hyperspecial, and its Iwasawa height yields precisely the historical flat family. Theorem 7.1 gives normalized probability average times 1 or 2.

**1.** [Du–Yang, matching principle and applications, Theorems 1.1–1.3 and §§2–5](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) ([2012-08-03](https://arxiv.org/abs/1208.0670)). Du and Yang use the Siegel–Weil formula, with matching local data, to identify weighted quaternionic representation numbers across genera.

**2.** [Gan–Qiu–Takeda, second-term and inner-product formulas, Theorems 1.2(ii), 1.3 and 8.1](https://arxiv.org/pdf/1207.4709) (2012-07). Gan, Qiu and Takeda compare coefficients in the regularized Siegel–Weil formula and use them to compute global theta inner products.

**Scope.** The Siegel–Weil and Rallis formulas already evaluate normalized theta integrals via Eisenstein values or Laurent coefficients. The model-change scalar, measures and boundary multiplier have to be tracked anew.

## G24 · Continue an Eisenstein family past its half-plane of convergence

[Input 700169](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/LatticeBasics/HypothesesE.lean#L43) · [Consumer 544069](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/ThkBaseEisCont.lean#L17) · [SiegelMultOf, line 101](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/RepresentationTheoryGL/EisensteinSeries/SiegelEisensteinHalfPlane/SchwartzBruhatMajorants/SiegelMultOf.lean#L101) · [EveryCharacterOfLiteratureOfVWin, line 561](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L561) · **derived from stated inputs**

**Role in the argument.** The flat family's inducing module agrees with the pinned determinant character. Pass to a common compact at infinity and finitely many compact-open levels at finite places. Each summand is a standard flat section times an entire scalar. A rational hyperbolic flag and exterior powers bound the absolute determinant and its inverse on a j-block by Cⱼ ht₂(g)^(2j). Every exponential weight in a fixed Bernstein–Lapid stage is therefore dominated by an integer power of ht₂. A Lean growth test is continuous on the resulting stage. After clearing a common polar order, composition with this test is holomorphic. the right-half-plane series supplies the required initial family. This proves meromorphic continuation and weak holomorphy under the specified tests. Identifying a particular special value is the separate G23 comparison.

**1.** [Bernstein–Lapid, main theorem, §2 and §§7–8](https://arxiv.org/abs/1911.02342) (2019-11). Bernstein and Lapid obtain meromorphic continuation from automorphy, controlled constant terms and functional equations for Eisenstein series.

**2.** [Harris–Kudla, Eisenstein series and special value, §5, Proposition 5.3 and (5.17)](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf) ([2001-11-21](https://arxiv.org/abs/math/0111238v1)). Harris and Kudla evaluate continued Eisenstein series in a triple-product integral representation, allowing a central value outside the original convergent-sum argument.

**Scope.** Meromorphic continuation past the half-plane of absolute convergence is already established and used for Eisenstein series. An additional identity identifies the coefficient consumed here.

## G25 · Choose a common grid and ensure that its tests separate the required data

[Input 559048](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L44) · [Consumer 559049](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L69) · [SiegelEisensteinSecondTermHypotheses, line 57](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L57) · [MemberBundlesLargeUnramifiedExponents, line 43](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MemberBundlesLargeUnramifiedExponents.lean#L43) · **derived from stated inputs**

**Role in the argument.** Take C=max(CF₀,CF₁). The two comparisons apply to every larger threshold, placing evaluation and the compatible extensions on GridA(C). Finite test selection and the weak separation argument hold conditional on the indicated grid data. Identifying the arithmetic grid and proving the required quantitative covolume bound on it are J18, a separate open step.

**1.** [Armana–Wei, main Sturm bounds, Theorems 0.2 and 0.4](https://armana.perso.math.cnrs.fr/armana-wei-sturmtypeboundsoverfunctionfields.pdf) ([2020-03-02](https://arxiv.org/abs/2003.00815)). Armana and Wei obtain Sturm-type bounds for function-field modular forms. Finitely many coefficient tests distinguish a form under the theorem's hypotheses.

**2.** [Schembri, §4, Theorem 4.4](https://link.springer.com/article/10.1007/s40993-018-0150-x) (2019). A common finite Frobenius set compares the representations of an abelian surface and a Bianchi form after ramification, determinant and residual checks. It does not give the volume of the RH grid.

**Scope.** Sturm-type bounds provide earlier fixed finite tests separating every form in a prescribed space. The fitted row functionals and the simultaneous volume controls belong to this implementation.

## G26 · Compare a self-intersection with a height via a Chow form

[Input 553980](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/ChowFormHeightComparison.lean#L11) · [Consumer 559312](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean#L16) · [WeilHeightInequality, line 12](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/WeilHeightInequality.lean#L12) · **derived from stated inputs**

**Role in the argument.** For the stated integral model and full lattice, pull a Fubini–Study bundle back to the model of the image. Generically generating ratios give degree one on function fields. Bost–Gillet–Soulé's finite content and archimedean sphere formula yields the normalized Chow height. Projecting each of D+1 sphere blocks changes the integral by the difference of harmonic sums that occurs in the Chow correction. The constant metric shift contributes (D+1)d′t. The comparison supplies the requested bound with the factor [K:ℚ]. Full calculation and hypotheses are in the G26/G27 supplement. Model existence, generic generation, positivity and the metric data are inputs. they are used again in the grid and volume joins.

**1.** [Bost–Gillet–Soulé, §§3–4](https://www.ams.org/journals/jams/1994-07-04/S0894-0347-1994-1260106-X/S0894-0347-1994-1260106-X.pdf) (1994-10). Bost, Gillet and Soulé compare heights defined by arithmetic intersection with projective and Chow data, including the effect of changing metrics.

**2.** [D’Andrea–Krick–Sombra, mixed heights and resultants, Lemma 2.14, Theorem 4.11](https://www.numdam.org/item/ASENS_2013_4_46_4_549_0/) (2013). D'Andrea, Krick and Sombra use resultants and mixed heights to bound degrees and heights in an arithmetic Nullstellensatz.

**Scope.** Arithmetic intersection theory already compares projective heights with self-intersections through Chow data. Verifying the specific shifted model and dimension-dependent bound is another matter.

## G27 · Count small lattice elements by small sections

[Input 554289](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/SmallSectionsInjectiveOfSelfIntersectionBound.lean#L20) · [Consumer 554288](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/SmallSectionsInjective.lean#L13) · [SmallSectionsInjectiveOfSelfIntersectionBound, line 37](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/SmallSectionsInjectiveOfSelfIntersectionBound.lean#L37) · [SmallSectionsInjectiveOfSelfIntersectionBound, line 54](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/SmallSectionsInjectiveOfSelfIntersectionBound.lean#L54) · [TopCovolSlim2Use, line 21](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean#L21) · **derived from stated inputs**

**Role in the argument.** Systems of parameters specialize any violating valuation to a horizontal trait. Semistable reduction supplies an adapted integral eigenframe and a primitive theta generator. Subcanonical bundle and Fourier–Jacobi comparison with the exact rational isotropic tests identifies the bounded cuspidal space at each embedding. The Gram extremum then controls the same model section.

**1.** [Chinburg, Guignard & Soulé (2021 version), On the slopes of the lattice of sections of Hermitian line bundles, §3](https://www.ihes.fr/~soule/documents/98-SuccessiveMinRevision4-27-21.pdf) (2021). Studying integral cusp forms by viewing them as sections of powers of a metrized bundle gives successive minima and information about how many independent small elements there are.

**2.** [Yuan–Zhang, arithmetic effective bounds, Theorem 1.3, PDF p. 7](https://arxiv.org/abs/1401.5772) (2014-01). Yuan and Zhang bound the number of small sections of Hermitian line bundles using arithmetic linear series and intersection invariants.

**Scope.** The historical section counts do not identify the integral automorphic injection. It is a separate local deduction on a specified model. The uniform supply on the moving grid still requires J18.

## G29 · Force a divisor in a minor by reducing the two products

[Input 906884](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132) · [Consumer 906885](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L157) · **derived from stated inputs**

**Role in the argument.** In A/(w), from w²=p we get p=0. Every nonzero-index entry of u,u′ vanishes and M₀ₐ^(pᵉ)=N′₀ₐ. Writing Uₐ=ΣuᵦMᵦₐ and Vₐ=Σu′ᵦN′ᵦₐ gives V𝑐U₀^(pᵉ)=V₀U𝑐^(pᵉ) in the quotient, by commutativity. Hence w divides their difference. kW_ord uses precisely the divisibility of this minor. This gives one local factor. Repeating the calculation does not prove compatibility of denominators and places along the chain.

**1.** [Heath-Brown, p-adic determinant construction, evaluation determinant, PDF pp. 18–20](https://arxiv.org/abs/math/0405392) ([2002-03](https://annals.math.princeton.edu/articles/category/2002/155/155-2)). Heath-Brown combines reduction of evaluation rows modulo a prime with higher p-adic congruences to force divisibility of determinants for rational points.

**2.** [Salberger, global determinant theorem, §1, Lemma 1.4 and use on PDF pp. 11–12](https://research.chalmers.se/publication/535246/file/535246_Fulltext.pdf) ([2023](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/plms.12508)). Salberger bounds local valuations of an evaluation determinant at small primes and assembles the bounds globally.

**Scope.** Determinant methods force divisibility of minors by showing local rows coincide to sufficient order. The precise congruence in the target and its gain over repeated lifts are further assertions.

## G30 · Convert divisibility and metric size into a slope inequality

[Input 759684](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/SlopeInequality.lean#L111) · [Consumer 759669](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/OrthSum.lean#L84) · [SlopeLeMuMaxOf, line 7](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/SlopeLeMuMaxOf.lean#L7) · **derived from stated inputs**

**Role in the argument.** An integral injective map sends a rank-r nonzero lattice L isomorphically to its image N⊆M. A norm bound C on L extends to its real span by integer dilation, rational homogeneity and continuity. The r-fold determinant norm is at most Cʳ, so covol(N)≤Cʳ covol(L). Thus μ(L)≤μ(N)+log C≤μmax(M)+log C. Nonzero L and injectivity force C>0. The numerical bound on the operator along the particular chain belongs to G31. The general lattice inequality follows without that estimate.

**1.** [Bost, evaluation maps and slope inequalities, algebraicity criterion, Theorem 6.1 and its proof](https://www.imo.universite-paris-saclay.fr/~jean-benoit.bost/Accueil_files/ICM06BostDef.pdf) ([2007-05-15](https://ems.press/books/standalone/21/408)). Bost applies slope inequalities to evaluation maps with controlled local norms to prove algebraicity criteria for formal leaves.

**2.** [Chen, Proposition 2.11 and (15)](https://webusers.imj-prg.fr/~huayi.chen/Recherche/effunifI.pdf#page=9) (2012). An evaluation ideal records the finite-place charges. Metric control at infinity gives a height and minimal-slope comparison used to bound the number of contributing large prime ideals. This follows Bost’s method.

**Scope.** Bost’s slope method uses integral evaluation maps and bounded local and archimedean norms to derive an arithmetic slope inequality. The numerical operator cost here depends on the chosen family.

## G31 · Repeat lifts to buy multiplicity, balancing two opposing costs

[Input 936646](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17) · [Consumer 904346](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97) · [PChain, line 613](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L613) · [LipschitzWeightAndMinimum, line 507](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507) · **open on original inputs**

**Role in the argument.** One local congruence, admissible ranks, four normalized errors, density loss and surplus-character contribution yield exponent 1/2+9ε. The uniform gain and height cost on one chain with all required period data remain open.

**1.** [Cantor and Straus, pp. 98–99, with the 1983 correction](https://doi.org/10.4064/aa-42-1-97-100) (1982). Repeated vanishing at conjugates gives a repeated prime-power contribution to the determinant. The column bound also charges the chosen order in the lower bound for Mahler measure. Consult the correction [published in 1983](https://doi.org/10.4064/aa-42-3-327).

**2.** [Voutier, §3, equation (1), Acta Arith. 74, 81–95](https://arxiv.org/pdf/1211.3110#page=12) ([1996](https://arxiv.org/abs/1211.3110)). An explicit lower bound for heights uses the same determinant tradition, with discriminant and factorial refinements. Multiplicity gains local divisibility and costs column size in the same calculation. No transfer to the changing theta spaces follows.

**Scope.** The two determinant examples belong to one tradition. They preserve multiplicity gain and cost together, without a differentiated theta chain. A stricter requirement for two independent comparable transfers remains unmet here.
