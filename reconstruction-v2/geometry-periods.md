Each heading tests the operation at the proof interface described on the frozen card. A derived operation can have upstream dependencies elsewhere in the ledger. An open row states which mathematical input still lacks a historical derivation.

## G20 · Match test functions in a common quotient, place by place

**Historical derivation open.** Given two onto maps from Schwartz spaces to one local representation Πᵥ, matching means equality of their images. Kill the two augmentation subspaces, use simultaneous equivariance, and match spherical vectors off T. At each finite place onto ensures an opposite representative exists. At the exceptional archimedean place and in passing to the global tensor, further approximation and convergence enter.

[GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsFinMaps · 15274](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L458) → [GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsMatched · 15278](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L493). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Du–Yang (2012 preprint), §§2–3, especially Proposition 3.1 at a finite prime. The explicit finite-place quaternionic matching in Du–Yang establishes the mechanism. It does not furnish the two release maps, their kernels and the required archimedean matching for all admissible signatures.

The frozen comparison records 2+ whole-operation use(s). No citation to Du–Yang, §§2–5 for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) · [Second comparison](https://annals.math.princeton.edu/2014/180-3/p04) · <mention url="[workspace reference]">Frozen card</mention>

## G23 · Compute a theta average from an Eisenstein special value, with its normalization

**Historical derivation open.** The Lean interface fixes the Hermitian/skew-Hermitian pair, min(r,s)=0, Hecke character restriction, frame, height, Haar measure and fundamental domain. A K-finite Schwartz vector produces an Eisenstein value at (m−n)/2 equal to the normalized theta average times 1 if n<m and 2 otherwise. The consumer requires that scalar on these measures.

[GlobalTheory.ThK.Dbl.SiegelWeilStd · 700172](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/LatticeBasics/HypothesesS.lean#L11) → [PositivityTheory.ThKR.theoremK_head2 · 702927](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/Reductions/FiniteClosure/TheoremKOfMod.lean#L26). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Yamana (2011), §§1.1–1.3 and Theorems 2.1–2.2; Yamana (2013), Theorem 2 and §3. Gan–Qiu–Takeda (2012), second-term identity. Yamana's standard definite unitary model gives E=2I for m≤n including m=n, E=I for m>n, with quotient probability measure. The remaining gate is transport of the two Weil splittings, rational Darboux coordinates, and distinguished functional to the release’s arbitrary IsDbl model on the same theta kernel. See the G23/G24 supplement.

The frozen comparison records 2+ whole-operation use(s). Discovery item 12 explicitly mentions Rallis. The comparable normalized theta-integral formulas below supply evidence of historical use. [Primary comparison](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) · [Second comparison](https://arxiv.org/pdf/1207.4709) · <mention url="[workspace reference]">Frozen card</mention>

## G24 · Continue an Eisenstein family past its half-plane of convergence

**Derived at the stated interface.** The flat family's inducing module agrees with the pinned determinant character. Pass to a common compact at infinity and finitely many compact-open levels at finite places. Each summand is a standard flat section times an entire scalar. A rational hyperbolic flag and exterior powers bound the absolute determinant and its inverse on a j-block by Cⱼ ht₂(g)^(2j). Every exponential weight in a fixed Bernstein–Lapid stage is therefore dominated by an integer power of ht₂. A Lean growth test is continuous on the resulting stage. After clearing a common polar order, composition with this test is holomorphic; the right-half-plane series supplies the required initial family.

[GlobalTheory.ThK.Dbl.IsGrowForm · 700169](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/LatticeBasics/HypothesesE.lean#L43) → [GlobalTheory.ThK.Dbl.eisContinues_of_k · 544069](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/ThkBaseEisCont.lean#L17). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Bernstein–Lapid (2019 preprint; journal version), §2.3(1), (2.1), §§3.1 and 7.1. This proves meromorphic continuation and weak holomorphy under the specified tests. Identifying a particular special value is the separate G23 comparison.

The frozen comparison records 2+ whole-operation use(s). No citation to Bernstein–Lapid, main theorem for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://arxiv.org/abs/1911.02342) · [Second comparison](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G25 · Choose a common grid and ensure that its tests separate the required data

**Historical derivation open.** Take C=max(CF₀,CF₁). Its two inequalities put evaluation, open parameters and the compatible extensions on GridA(C). Rate and row functionals are then supplied to linked_bundles_l3, and hypotheses_nonempty constructs the same bundle. The maximum works because both estimates hold for every larger threshold.

[UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound · 559048](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L44) → [UpperTheory.Lit.every_character_of_theta_integrals_local_matching · 559049](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L69). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Armana–Wei (2022), Theorem 0.4 and Corollary 0.6, finite coefficient tests. A Sturm bound distinguishes forms in a specified function-field modular space. Testing it here leaves separation by this row's functionals, the unramified exponents, and the covolume and open-extension compatibility unproved.

The frozen comparison records 1 whole-operation use(s). No citation to Armana–Wei, main Sturm bounds for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://armana.perso.math.cnrs.fr/armana-wei-sturmtypeboundsoverfunctionfields.pdf) · [Second comparison](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G26 · Compare a self-intersection with a height via a Chow form

**Derived at the stated interface.** For the stated integral model and full lattice, pull a Fubini–Study bundle back to the model of the image. Generically generating ratios give degree one on function fields. Bost–Gillet–Soulé's finite content and archimedean sphere formula yields the normalized Chow height. Projecting each of D+1 sphere blocks changes the integral by the difference of harmonic sums that occurs in the Chow correction. The constant metric shift contributes (D+1)d′t. The comparison supplies the requested bound with the factor [K:ℚ].

[ChowFormHeightComparison₂.chow_form_height_comparison · 553980](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/ChowFormHeightComparison.lean#L11) → [SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt · 559312](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean#L16). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Bost–Gillet–Soulé (1994), Theorem 4.3.2(i), (4.3.5), (4.3.12), Proposition 3.2.1. Full calculation and hypotheses are in the G26/G27 supplement. Model existence, generic generation, positivity and the metric data are inputs; they are used again in the grid and volume joins.

The frozen comparison records 2+ whole-operation use(s). The note names Bost for a slope inequality in item 13. I found no citation there to the Bost–Gillet–Soulé height comparison used as the earlier work for this entry. [Primary comparison](https://www.ams.org/journals/jams/1994-07-04/S0894-0347-1994-1260106-X/S0894-0347-1994-1260106-X.pdf) · [Second comparison](https://www.numdam.org/item/ASENS_2013_4_46_4_549_0/) · <mention url="[workspace reference]">Frozen card</mention>

## G27 · Count small lattice elements by small sections

**Historical derivation open.** No base point at the generic point supplies a nonvanishing section and hence a denominator for ratios on a chart. Generic generation and the model identify sections and show the map on integral lattice elements is injective. The metric estimates put the image of each small element into small sections of (L shifted by t)^(8i) for i≥1. An injection gives the required inequality of extended cardinalities.

[PositivityTheory.Xj7N.Inj.small_sections_injective_of_self_intersection_bound · 554289](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/SmallSectionsInjectiveOfSelfIntersectionBound.lean#L20) → [PositivityTheory.Xj7N.small_sections_injective · 554288](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/SmallSectionsInjective.lean#L13). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Chinburg–Guignard–Soulé (2021 version), §3, especially §3.3, Petersson norms and integral cusp forms. Counting small sections presupposes this integral injection and its norm bound for the chosen weight and component. The historical cusp-form calculation does not yield that compatibility on the given model.

The frozen comparison records 2+ whole-operation use(s). No citation to Chinburg, Guignard & Soulé (2021 version), On the slopes of the lattice of sections of Hermitian line bundles, §3 for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://www.ihes.fr/~soule/documents/98-SuccessiveMinRevision4-27-21.pdf) · [Second comparison](https://arxiv.org/abs/1401.5772) · <mention url="[workspace reference]">Frozen card</mention>

## G29 · Force a divisor in a minor by reducing the two products

**Derived at the stated interface.** In A/(w), from w²=p we get p=0. Every nonzero-index entry of u,u′ vanishes and M₀ₐ^(pᵉ)=N′₀ₐ. Writing Uₐ=ΣuᵦMᵦₐ and Vₐ=Σu′ᵦN′ᵦₐ gives V𝑐U₀^(pᵉ)=V₀U𝑐^(pᵉ) in the quotient, by commutativity. Hence w divides their difference. kW_ord uses precisely the divisibility of this minor.

[Formalism.MainNotions.ColumnSystems.Pf.key_minor_dvd · 906884](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132) → [Formalism.MainNotions.ColumnSystems.Pf.kW_ord · 906885](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L157). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Heath-Brown (2002/2004 version), The density of rational points on curves and surfaces, determinant construction. Salberger, proof of Theorem 2.2. This gives one local factor. Repeating the calculation does not prove compatibility of denominators and places along the chain.

The frozen comparison records 2+ whole-operation use(s). No citation to Heath-Brown, p-adic determinant construction for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://arxiv.org/abs/math/0405392) · [Second comparison](https://research.chalmers.se/publication/535246/file/535246_Fulltext.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## Detailed derivations

G20 to G21. The choice of a decaying representative preserves the tested functionals on the coinvariant class. <mention url="[workspace reference]"></mention>

G20 to G22. The local matching relation, its two kernels and the equivariant scalar require separate checks. <mention url="[workspace reference]"></mention>

G23 and G24. The specialization tests distinguish the normalized theta integral from the meromorphic Eisenstein family. <mention url="[workspace reference]"></mention>

G26 and G27. The two calculations trace the Chow-height normalization and the injection into small sections. <mention url="[workspace reference]"></mention>
