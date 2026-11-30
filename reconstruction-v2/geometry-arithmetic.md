Each heading tests the operation at the proof interface described on the frozen card. A derived operation can have upstream dependencies elsewhere in the ledger. An open row states which mathematical input still lacks a historical derivation.

## G11 · At most one bounded integer can approach a fixed ℓ-adic center this closely

**Derived at the stated interface.** Let a=⌊logℓ Z⌋ for Z≥1. If two distinct integers in [1,Z] are within the strict ball of radius ℓ⁻ᵃ about the same center, their difference is divisible by ℓ^(a+1)>Z, impossible. The union over R centers has at most R integers. Outside it every distance is at least ℓ⁻ᵃ, so substitution in ABound yields the FirstBound used by partA. Empty intervals and repeated centers only reduce the count.

[UpperTheory.V.Win.exc · 484240](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Exc.lean#L7) → [UpperTheory.V.Win.partA · 484259](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/PartA.lean#L24). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Böhm–Decker–Fieker–Pfister (2012), Lemma 4.2, bounded modular cross-differences. ABound and its centers are the input. Replacing < by ≤ in the ball would lose the extra power of ℓ.

The frozen comparison records 2+ whole-operation use(s). No citation to Böhm–Decker–Fieker–Pfister, rational reconstruction for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://arxiv.org/abs/1207.1651) · [Second comparison](https://arxiv.org/abs/math/0405392) · <mention url="[workspace reference]">Frozen card</mention>

## G13 · Pay for all coefficient primes with one nonzero integer

**Historical derivation open.** Choose the finite orbit of characters with given kernel H. Complex automorphisms preserve the kernel and permute the orbit. hC yields N≠0, a size bound and local divisibility before ℓ is quantified. Therefore Σℓ∈P vℓ(N)logℓ ≤ log|N| for every finite P, by factorization. The count consumer needs valuations controlling the cohomology lengths on this very orbit.

[UpperTheory.V.Z.J.propGK_of_numberU3U_of_oneCharU · 500262](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110) → [UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy · 500574](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Salberger (published 2023), proof of Theorem 2.2, determinant factor estimate following (1.15). The determinant precedent already aggregates valuations of one integer. The orbit-specific nonzero integer with size and local length bounds still needs the Kato, rigidity and automorphic hypotheses in CountI; separate nonzero integers for each ℓ are insufficient.

The frozen comparison records 1 whole-operation use(s). No citation to Salberger, global determinant method for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://research.chalmers.se/publication/535246/file/535246_Fulltext.pdf) · [Second comparison](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9B3E68012A2D52921315F6AA9AE59CD3/S0010437X02000453a.pdf/adjoint_lvalues_and_primes_of_congruence_for_hilbert_modular_forms.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G15 · Transport a window, its rank scale and its cutoff together

**Derived at the stated interface.** With c≥1 and ν=2+8ε put κ=c^(1/ν)≥1, M≥max(1,y,Y₁,κ³,κ⁴⁰⁰), and X≥max(X₀,Mᴶ). Choose the pair at X^(1/J) first and receive W for that pair. Set Z=κW. For Z≤x≤Z^(3/2) put z=x/κ. Because W≥κ³, (κW)^(3/2)≤W². Thus W≤z≤W². Because z≥κ⁴⁰⁰, x⁴⁰⁰≤z⁴⁰¹. Since x≥z the exponential allowance increases, and x^ν=cz^ν aligns the frame order. These facts establish the monotone VVle transport for the same E.

[UpperTheory.Top.winPairs · 514704](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L5) → [UpperTheory.T3.supplyOfAdmOf · 552922](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Bourgain–Demeter (2015), §4, Proposition 4.1, simultaneous rescaling of cap and physical scale. This is the local rescaling deduction from VWin and PairEx. Their production is separately recorded.

The frozen comparison records 2+ whole-operation use(s). No citation to Bombieri–Pila, determinant argument on short arcs for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p09-p.pdf) · [Second comparison](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G16 · Build a dense progression-free set by encoding a sphere

**Derived at the stated interface.** For digits 0≤vᵢ<d use base B=4Ld. A forbidden relation j(b₂−b₁)=i(b₃−b₁) with 0<|i|,|j|≤L has digit coefficients of size <B. Reduction mod B and division, iterated, force the corresponding vector relation. On a common sphere, writing λ=i/j gives λ(λ−1)‖v₃−v₁‖²=0, contradicting distinctness. Pigeonhole among at most S(d−1)²+1 squared radii gives ≥dˢ/(S(d−1)²+1) encoded vectors. The range choice and translation of this density into frame data use the finite bounds in the source.

[Formalism.FrobeniusOrbits.ThickExists.noRel_image · 715358](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean#L85) → [Formalism.FrobeniusOrbits.hostThickExists · 715360](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean#L181). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Behrend (1946), pp. 331–332, sphere and positional encoding. Elkin (2008 preprint), §3, reconstruction of Behrend’s argument. Credit is recorded for the sphere idea. The coefficient-dependent base follows from the displayed estimate; the existence of an arithmetic host on this frame is G17.

The frozen comparison records 2+ whole-operation use(s). Item 19 explicitly names Behrend for the selection of the tower. Elkin is an additional historical comparison. [Primary comparison](https://pubmed.ncbi.nlm.nih.gov/16578230/) · [Second comparison](https://www.cs.bgu.ac.il/~elkinm/progfree_math.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G18 · Use the local field attached to a place

**Derived at the stated interface.** At a finite place P of a number field, completion is a finite extension of ℚₚ. Its valuation ring is compact from its inverse system of finite residue quotients. This gives local compactness, the discrete valuation gives a nontrivial nonarchimedean topology, and the completion is complete. Its valuation agrees on the original field. recTExists uses this same completion as the input local field to local Langlands.

[GlobalTheory.LocalData.isLocalField · 289846](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsContinuousPadic.lean#L194) → [UpperTheory.Zero.LLC.recTExists · 546375](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean#L20). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Tate (1950 dissertation), Fourier analysis in number fields, Chapter II, local theory. The local-field assertion is obtained here; the existence and normalization of the local correspondence is a separate imported theorem.

The frozen comparison records 2+ whole-operation use(s). No citation to Tate's thesis, local theory for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://sites.math.rutgers.edu/~alexk/2023S572/Tate1950.pdf) · [Second comparison](https://arxiv.org/pdf/1409.6824) · <mention url="[workspace reference]">Frozen card</mention>

## G19 · Transfer a form through a theta kernel and identify its period

**Historical derivation open.** For a fixed Weil representation and Schwartz vector, evaluate the theta sum over rational vectors inside the adele space. Integrate over the prescribed rational quotient with its measure. A seesaw argument can exchange the two periods if both are integrable and their kernels and normalizations agree. The recorded graph edge goes from the theta sum to the definition of theta, prior to the period comparison.

[GlobalTheory.WeilM.thetaSum · 46433](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/HilbertNinetyQuotientHomEqIff.lean#L107) → [GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.theta · 15253](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L286). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Harris–Kudla (preprint 2001), On a conjecture of Jacquet, (0.1), §5, (5.17). Harris–Kudla's triple product and its quaternion algebra fix the local sign conditions. The two release models also require the common test-vector matching and scalar from G20–G22. Substituting a coincident kernel name would presuppose the identity.

The frozen comparison records 2+ whole-operation use(s). In item 12 Alpöge explicitly names the seesaw and Rallis for identifying the period of the iterated lift. This credits the mathematical route. The separate Harris–Kudla and Gan–Ichino comparisons are the audit’s. [Primary comparison](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf) · [Second comparison](https://arxiv.org/pdf/1409.6824) · <mention url="[workspace reference]">Frozen card</mention>

## Detailed derivations

G11 to G12. The finite exceptional set leads to a whole interval and a proof of the required scale change. <mention url="[workspace reference]"></mention>

G13 to G14. The exceptional coefficient primes and their complement enter the same weighted budget. <mention url="[workspace reference]"></mention>

G16 and G34. The host-density calculation carries the sphere size through removal of zero and verifies the bound on the native finite set. <mention url="[workspace reference]"></mention>

G15 to G17. The shared-window derivation specializes the uniform arithmetic bound at the member supplied by geometry. <mention url="[workspace reference]"></mention>
