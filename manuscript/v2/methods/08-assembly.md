# Main terms, summation, admissibility and transfer

The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors.

## G32 · Identify the main term under two descriptions before bounding excess

[Input 519413](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L122) · [Consumer 519414](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L200) · [ChTop, line 11](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L11) · **derived from stated inputs**

**Role in the argument.** Fix the equivalences Top≃TT and Fin f≃Φ, and the equalities in IdentU. They give f=|Φ|, identify each logarithmic weight and test value, and transport the finite sums. Interchange t,j,ρ, then take real parts, obtaining D.Main(u)=Σt,j Re MAIN. The analogous ASK expansion uses Λ(n) and the positive part cut off at N≥a/w. Subtract on the same translation u to get the exact gap in ch_top. The identity follows from explicitly listed identification hypotheses. The geometric estimate on this gap is separately tested in G31. historical matching of coefficients is not a bound.

**1.** [Du–Yang, Theorems 1.1–1.3](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) ([2012-08-03](https://arxiv.org/abs/1208.0670)). Du and Yang identify theta Fourier coefficients from quaternion lattices with degrees of geometric Hecke correspondences.

**2.** [Rouse and Thompson, Theorems 1, 2 and 4](https://arxiv.org/pdf/2206.00412#page=3) (2022). For positive quaternary forms the theta coefficient counts representations. Siegel identifies the Eisenstein coefficient by local densities for that same integer and form. Subtraction isolates the cusp coefficient for a norm estimate.

**Scope.** Matching an arithmetic main term through a geometric identity before subtracting is familiar from comparisons of Fourier coefficients and correspondences. The target's signed bound on the resulting excess is extra.

## G33 · Fourier-invert a Frobenius class indicator and separate bad primes

[Input 935992](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L274) · [Consumer 935993](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L311) · [StronglyIrreducible, line 332](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L332) · **derived from stated inputs**

**Role in the argument.** For finite abelian A and inertia I, a primitive character value at pʲ is the mean over jfₚ+I by the inertia rule. Character orthogonality gives |A| when g equals the summation class and zero otherwise. Dividing by |Φ|=|A|/2 and |I| yields 2/|I| on that coset. Trivial inertia gives a mass of two at one point. Insert this termwise only for prime powers. Λ vanishes elsewhere. The resulting real weighted sum is consumed by ch_balance. The group calculation requires the Artin local-value identification for the host. That identification is a separately named source hypothesis.

**1.** [Lagarias–Odlyzko, reduction to Hecke L-functions, §4 and Lemma 4.1](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf) ([1977](https://www-users.cse.umn.edu/~odlyzko/doc/zeta.html)). Lagarias and Odlyzko turn class-restricted prime-ideal counts into character-weighted sums and then Hecke L-functions.

**2.** [Rubinstein–Sarnak, explicit-formula construction, §2, prime-counting error and character zeros](https://www.math.uwaterloo.ca/~mrubinst/publications/Chebyshev.pdf) ([1994](https://doi.org/10.1080/10586458.1994.10504289)). Rubinstein and Sarnak expand residue-class prime-count differences in Dirichlet characters in studying prime number races.

**Scope.** Character orthogonality converts class-restricted prime counts into character sums, with exceptional or ramified primes handled separately. The factor 2 here comes from the target normalization.

## G34 · Average over a subgroup, keep its annihilator and bound extra survivors

[Input 519426](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283) · [Consumer 519427](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343) · [SigALe, line 38](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/SigALe.lean#L38) · [CoreGm, line 61](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L61) · **derived from stated inputs**

**Role in the argument.** Averaging over the subgroup cancels each character that is nontrivial there. On the surplus in its annihilator, PrimRead identifies GPsi with that host’s primitive gχ. Apply EAtH.bdG at this same x. The annihilator has size 4o from the quotient decomposition. at most 4o terms each cost x^(1/2+ε). Thus the correction is at most 4o x^(1/2+ε). Take 1+4o≤x^ε for fixed level o. G02 and G17 carry the upstream estimate for the selected host. The projection, character count and readback at the G34 boundary close without an additional assumption.

**1.** [Thorner & Zaman (2017), An explicit bound for the least prime ideal, §9B, Lemmas 9.2–9.3 and following estimates](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf) (2017). Orthogonality on a ray class quotient expresses a smoothed prime count for one coset using characters trivial on its defining subgroup. Estimates on the surviving character sums control the error.

**2.** [Weil, equations (3)–(6)](https://doi.org/10.1090/S0002-9904-1949-09219-4) (1949). Scaling all variables of a finite-field diagonal equation kills tuples whose product character is nontrivial. Jacobi sums and Gauss sums bound the surviving discrepancy.

**Scope.** Subgroup orthogonality followed by individual treatment of the remaining character sums already appears for cosets of ray class groups. This proof has a smaller distinguished level inside the annihilator and a particular budget for the surplus.

## G35 · Normalize a bracket and account for every ε loss

[Input 935564](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507) · [Consumer 519427](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343) · [LipschitzWeightAndMinimum, line 551](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L551) · [LipschitzWeightAndMinimum, line 580](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L580) · **derived from stated inputs**

**Role in the argument.** For Q=|TT|mb divide the four terms by Q, applying the frame and density bounds. Their total is ≤10 x^(1/2+13ε/8). After multiplying by x^(Cε) and using inverse density ≤x^ε, the coefficient is at most 26 at exponent 1/2+(C+21/8)ε. Demand x^(3ε/8)≥26 and absorb. The 4o extra survivors cost one more ε for 1+4o≤x^ε. C=eD+eL+3=5 yields 1/2+9ε. This is the scalar implication from explicit size, density, comparison and survivor inputs. The proofs producing them, including the per-index geometric bound, are tested separately.

**1.** [Bourgain–Demeter, induction on scales, §§5–6 and Theorem 6.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p09-p.pdf) (2015). Bourgain and Demeter organize scale-dependent estimates in an ε-loss induction to recover sharp leading decoupling exponents.

**2.** [Michel–Venkatesh, amplification and local estimates, §5.18](https://arxiv.org/abs/0903.3591) (2009-03). Michel and Venkatesh balance savings from amplification against the sizes of local test vectors and conductor parameters in subconvex estimates.

**Scope.** Amplification and scale induction already track multiple losses against a target exponent and optimize parameters. This historical result is for the accounting operation. The particular 9ε loss follows from the four inequalities in this proof.

## G49 · Package one coherent system of spaces, lattices, periods and local valuations

[Input 761091](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L76) · [Consumer 554318](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/VolumeEstimateHypotheses.lean#L10) · **derived from stated inputs**

**Role in the argument.** On an admitted host with its original frame and permitted retwists, the finite oscillator for the same character, rational pull, descended kernels, integral row and column maps and embedded period agree. Existence of the required moving hosts and uniform cost bounds remain with G17, G31, J16, J18 and J20.

**1.** [Bloch & Kato (1990), L-functions and Tamagawa numbers of motives, §5, Definition 5.5 and subsequent Tamagawa number construction](https://math.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf) (1990). A motivic pair fixes compatible rational and local data, integral lattices and comparison maps so that its global period and its p-adic arithmetic factors pertain to the same object.

**2.** [Flach, equivariant Tamagawa comparison, §§2, 5 and the dyadic result](https://authors.library.caltech.edu/records/jhnm6-zqs39) (2011). For Tate motives over abelian extensions a real regulator and integral local complexes compare the same leading special-value element. The absolutely abelian case includes a dyadic comparison. See also [the exposition](https://math.stanford.edu/~conrad/BSDseminar/refs/equivariant.pdf) for the choices in §§2 and 5.

**Scope.** Bloch–Kato’s motivic-pair formalism fixes comparable real and p-adic realizations and compatible integral lattices to define a global Tamagawa number. It is a substantial predecessor for packaging coherent data at all places, although the target uses different periods and constraints.

## G50 · Enforce permissible ranks, parities and signatures before a lift

[Input 760896](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/Params.lean#L6) · [Consumer 554318](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/VolumeEstimateHypotheses.lean#L10) · [AdmChi, line 11](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CoprimeRanks/AdmChi.lean#L11) · **derived from stated inputs**

**Role in the argument.** Ranks extends the given frame with k,m even, t odd, m≥2, m+3≤k, k+m−1+5≤t, 3m<t, m≤2ord≤k and m²≤k+m(t+1). The rank construction chooses even integers inside the scale bounds and t with the prescribed frame identity. Transport H₀ across R.toFrame=φ before applying the host-admission theorem. This preserves the original frame and the rank value. This verdict concerns the integer and parity schedule. Existence of the geometric objects at those ranks belongs to G17/G31. an admissible dual-pair range by itself gives no chain.

**1.** [Xiong, the second-term range, Theorems 5.4 and 6.7](https://arxiv.org/abs/1205.6025) (2012-05). Xiong's weak second-term identity restricts the dimensions of a split unitary dual pair. The rank inequalities decide which regularized identity gives a norm formula.

**2.** [Sun–Zhu, first-occurrence conservation, Theorem 1.10](https://arxiv.org/abs/1204.2969) (2012-04). the conservation relations of Sun and Zhu link the first permissible ranks in two Witt towers through a fixed sum of occurrence indices.

**Scope.** Rank and parity restrictions determining which theta identities or lifts exist are already part of work on unitary dual pairs and Witt towers. The frame's exact rank schedule is specific here.

## G51 · Use base change to transfer automorphic information between fields

[Input 531298](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/BcBackOffT.lean#L26) · [Consumer 531299](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/BcBackOffT.lean#L28) · [VwinOfRow, line 4](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L4) · **derived from stated inputs**

**Role in the argument.** Transfer on the very same group, including split and spherical places, archimedean and central data, and the unnormalized Speh submodule exponent (a−1)e_j.

**1.** [Arthur–Clozel, cyclic base change, Chapter 3, Theorems 4.2 and 5.1](https://press.princeton.edu/books/paperback/9780691085180/simple-algebras-base-change-and-the-advanced-theory-of-the-trace) (1989-06-21). Arthur and Clozel use the trace formula to establish cyclic base change on general linear groups, transporting automorphic representations across a cyclic extension.

**2.** [Labesse, Théorème 5.1](https://webusers.imj-prg.fr/~michael.harris/CBCM.pdf) ([2011](https://academic.hep.com.cn/fed/CN/chapter/9781571462275/chapter06)). Labesse proves CM base change for cohomological unitary-group representations, connecting their local components to general linear groups after extension.

**Scope.** Cyclic and CM base change already transfer automorphic representations between number fields and compare their local factors. Turning this into a uniform arithmetic estimate is extra.
