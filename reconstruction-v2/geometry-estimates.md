Each heading tests the operation at the proof interface described on the frozen card. A derived operation can have upstream dependencies elsewhere in the ledger. An open row states which mathematical input still lacks a historical derivation.

## G30 · Convert divisibility and metric size into a slope inequality

**Derived at the stated interface.** An integral injective map sends a rank-r nonzero lattice L isomorphically to its image N⊆M. A norm bound C on L extends to its real span by integer dilation, rational homogeneity and continuity. The r-fold determinant norm is at most Cʳ, so covol(N)≤Cʳ covol(L). Thus μ(L)≤μ(N)+log C≤μmax(M)+log C. Nonzero L and injectivity force C>0.

[Formalism.F.slopeInequality_of · 759684](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/SlopeInequality.lean#L111) → [Formalism.F.degree_le_rank_mul_maxSlope_of_injective · 759669](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/OrthSum.lean#L84). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Bost (2006 ICM), Algebraization, transcendence and D-group schemes, evaluation-map slope argument, §§2–4. The numerical bound on the operator along the particular chain belongs to G31. The general lattice inequality follows without that estimate.

The frozen comparison records 1 whole-operation use(s). Discovery item 13 explicitly identifies a Bost slope inequality. This is author-documented attribution to the slope method, not to every analogous determinant comparison. [Primary comparison](https://www.imo.universite-paris-saclay.fr/~jean-benoit.bost/Accueil_files/ICM06BostDef.pdf) · [Second comparison](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · <mention url="[workspace reference]">Frozen card</mention>

[Bost, 2001, Propositions 4.5–4.6, slope inequalities for filtered evaluation maps](https://numdam.org/item/10.1007/s10240-001-8191-3.pdf)

## G32 · Identify the main term under two descriptions before bounding excess

**Derived at the stated interface.** Fix the equivalences Top≃TT and Fin f≃Φ, and the equalities in IdentU. They give f=|Φ|, identify each logarithmic weight and test value, and transport the finite sums. Interchange t,j,ρ, then take real parts, obtaining D.Main(u)=Σt,j Re MAIN. The analogous ASK expansion uses Λ(n) and the positive part cut off at N≥a/w. Subtract on the same translation u to get the exact gap in ch_top.

[Deduction.CharacterBalance.askExp · 519413](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L122) → [Deduction.ch_balance · 519414](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L200). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Du–Yang (2012), Theorems 1.1–1.3, comparison of arithmetic and geometric coefficients. The identity follows from explicitly listed identification hypotheses. The geometric estimate on this gap is separately tested in G31; historical matching of coefficients is not a bound.

The frozen comparison records 1 whole-operation use(s). No citation to Du–Yang, Theorems 1.1–1.3 for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) · [Second comparison](https://annals.math.princeton.edu/2014/180-3/p04) · <mention url="[workspace reference]">Frozen card</mention>

## G33 · Fourier-invert a Frobenius class indicator and separate bad primes

**Derived at the stated interface.** For finite abelian A and inertia I, a primitive character value at pʲ is the mean over jfₚ+I by the inertia rule. Character orthogonality gives |A| when g equals the summation class and zero otherwise. Dividing by |Φ|=|A|/2 and |I| yields 2/|I| on that coset. Trivial inertia gives a mass of two at one point. Insert this termwise only for prime powers; Λ vanishes elsewhere. The resulting real weighted sum is consumed by ch_balance.

[Formalism.LFunctionChainParameters.characterSumData.ortho_coset · 935992](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L274) → [Formalism.LFunctionChainParameters.characterSumData.orthogonality_ramified · 935993](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L311). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Lagarias–Odlyzko (1977), §3, equation (3.6) and treatment of ramified primes. The group calculation requires the Artin local-value identification for the host. That identification is a separately named source hypothesis.

The frozen comparison records 2+ whole-operation use(s). No citation to Lagarias–Odlyzko, reduction to Hecke L-functions for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf) · [Second comparison](https://www.math.uwaterloo.ca/~mrubinst/publications/Chebyshev.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G34 · Average over a subgroup, keep its annihilator and bound extra survivors

**Derived at the stated interface.** Averaging over the subgroup cancels each character that is nontrivial there. On the surplus in its annihilator, PrimRead identifies GPsi with that host’s primitive gχ. Apply EAtH.bdG at this same x. The annihilator has size 4o from the quotient decomposition; at most 4o terms each cost x^(1/2+ε). Thus the correction is at most 4o x^(1/2+ε). Take 1+4o≤x^ε for fixed level o.

[Deduction.CharacterBalanceMoves.core · 519426](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283) → [Deduction.ch_core · 519427](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Thorner–Zaman (2017), §9B, Lemmas 9.2–9.3 and the following estimates. G02 and G17 carry the upstream estimate for the selected host. The projection, character count and readback at the G34 boundary close without an additional assumption.

The frozen comparison records 1 whole-operation use(s). No citation to Thorner & Zaman (2017), An explicit bound for the least prime ideal, §9B, Lemmas 9.2–9.3 and following estimates for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf) · [Second comparison](https://www.terpconnect.umd.edu/~abarg/ECC/macwilliams1963.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G35 · Normalize a bracket and account for every ε loss

**Derived at the stated interface.** For Q=|TT|mb divide the four terms by Q, applying the frame and density bounds. Their total is ≤10 x^(1/2+13ε/8). After multiplying by x^(Cε) and using inverse density ≤x^ε, the coefficient is at most 26 at exponent 1/2+(C+21/8)ε. Demand x^(3ε/8)≥26 and absorb. The 4o extra survivors cost one more ε for 1+4o≤x^ε. C=eD+eL+3=5 yields 1/2+9ε.

[Formalism.LFunctionChainParameters.ThickSetMeanBounds.proposition_size_bound · 935564](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507) → [Deduction.ch_core · 519427](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Bourgain–Demeter (2015), §4 and scale induction; historical comparison for loss bookkeeping. Exact powers are calculated in the G31 writeup. This is the scalar implication from explicit size, density, comparison and survivor inputs. The proofs producing them, including the per-index geometric bound, are tested separately.

The frozen comparison records 2+ whole-operation use(s). No citation to Bourgain–Demeter, induction on scales for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p09-p.pdf) · [Second comparison](https://arxiv.org/abs/0903.3591) · <mention url="[workspace reference]">Frozen card</mention>

## G49 · Package one coherent system of spaces, lattices, periods and local valuations

**Historical derivation open.** A single dependent record D7 carries ranks R, host over those ranks, spaces over that host, positive volumes and row data. Specializing small-sections inequalities at D uses those projections, so a lattice and a period from different hosts cannot be interchanged. Existence of this compatible object enters the bundle and design supplier.

[Formalism.BasicNotions.D7 · 761091](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L76) → [SelfIntersectionVolumeEstimates.SmallSectionsInject · 554318](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/VolumeEstimateHypotheses.lean#L10). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Bloch–Kato (1990), §5, Definition 5.5 and subsequent Tamagawa construction. The motivic-pair construction unifies real and local realizations but does not construct the release's admissible data with matching valuations, weights and periods. Forming a tuple of individually available objects would leave its compatibility fields unproved.

The frozen comparison records 1 whole-operation use(s). No citation to Bloch & Kato (1990), L-functions and Tamagawa numbers of motives, §5, Definition 5.5 and subsequent Tamagawa number construction for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://math.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf) · [Second comparison](https://www.math.kyoto-u.ac.jp/~ikeda/gp_revised.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G50 · Enforce permissible ranks, parities and signatures before a lift

**Derived at the stated interface.** Ranks extends the given frame with k,m even, t odd, m≥2, m+3≤k, k+m−1+5≤t, 3m<t, m≤2ord≤k and m²≤k+m(t+1). The rank construction chooses even integers inside the scale bounds and t with the prescribed frame identity. Transport H₀ across R.toFrame=φ before applying the host-admission theorem. This preserves the original frame and the rank value.

[Formalism.BasicNotions.Ranks · 760896](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/Params.lean#L6) → [SelfIntersectionVolumeEstimates.SmallSectionsInject · 554318](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/VolumeEstimateHypotheses.lean#L10). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Xiong (2012 preprint), Introduction, weak second-term identity in the range r+1≤n≤2r−1. The exact frame arithmetic is in the G31 writeup. This verdict concerns the integer and parity schedule. Existence of the geometric objects at those ranks belongs to G17/G31; an admissible dual-pair range by itself gives no chain.

The frozen comparison records 2+ whole-operation use(s). No citation to Xiong, the second-term range for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://arxiv.org/abs/1205.6025) · [Second comparison](https://arxiv.org/abs/1204.2969) · <mention url="[workspace reference]">Frozen card</mention>

## G51 · Use base change to transfer automorphic information between fields

**Historical derivation open.** weakAll uses split rigidity, trace-formula norm and unit data. Strengthening it to desc appends Speh, component uniqueness, one-factor and multiplicity inputs before descending away from T. vwin_of_row also calls baseChangeN. The same row and off-T local identities must persist through this use.

[UpperTheory.Gal.Desc.weakAll · 531298](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/BcBackOffT.lean#L26) → [UpperTheory.Gal.Desc.desc · 531299](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/BcBackOffT.lean#L28). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Labesse, §5, Théorème 5.1 and packet separation following it. Arthur–Clozel (1989), Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula, cyclic base change. Cyclic GL transfer and the CM trace comparison yield established precedents. Their group, inner form, local exceptional sets and packet hypotheses have not been translated for every row in the specialized descent. Weak agreement away from finitely many places does not fix an exceptional local component.

The frozen comparison records 2+ whole-operation use(s). No citation to Arthur–Clozel, cyclic base change for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://press.princeton.edu/books/paperback/9780691085180/simple-algebras-base-change-and-the-advanced-theory-of-the-trace) · [Second comparison](https://webusers.imj-prg.fr/~michael.harris/CBCM.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## Detailed derivations

G30 and G35 to G31. The chain calculation tracks the gain, rank limits and the four normalized errors to the exponent in the final estimate. <mention url="[workspace reference]"></mention>

G34. The quotient gives exactly 4o survivor characters before the retained set is subtracted. The weighted bound is inherited on that same host. <mention url="[workspace reference]"></mention>

G32 and G34 to G17. The family and witness trace explains why the pointwise arithmetic input and geometric estimate concern the same character sum. <mention url="[workspace reference]"></mention>
