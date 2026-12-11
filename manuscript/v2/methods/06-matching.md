# A common host, local comparisons and matching

The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors.

## G15 · Transport a window, its rank scale and its cutoff together

[Input 514704](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L5) · [Consumer 552922](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13) · [WinPairs, line 7](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L7) · [WinPairs, line 74](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L74) · **derived from stated inputs**

**Role in the argument.** With c≥1 and ν=2+8ε put κ=c^(1/ν)≥1, M≥max(1,y,Y₁,κ³,κ⁴⁰⁰), and X≥max(X₀,Mᴶ). Choose the pair at X^(1/J) first and receive W for that pair. Set Z=κW. For Z≤x≤Z^(3/2) put z=x/κ. Because W≥κ³, (κW)^(3/2)≤W². Thus W≤z≤W². Because z≥κ⁴⁰⁰, x⁴⁰⁰≤z⁴⁰¹. Since x≥z the exponential allowance increases, and x^ν=cz^ν aligns the frame order. These facts establish the monotone VVle transport for the same E. This is the local rescaling deduction from VWin and PairEx. Their production is separately recorded.

**1.** [Bourgain–Demeter, parabolic rescaling, §4, Proposition 4.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p09-p.pdf) (2015). Bourgain and Demeter use parabolic rescaling to turn estimates on a restricted frequency cap into estimates at a new spatial scale, tracking changes in admissible scales.

**2.** [Bombieri–Pila, determinant argument on short arcs, §2, Lemma 2 and Main Lemma, proof of Theorem 1, pp. 3, 5–7](https://people.maths.ox.ac.uk/pila/Ovals.pdf) ([1989-10-01](https://www.maths.ox.ac.uk/node?1669_name=9a&destination=node&page=639)). Bombieri and Pila subdivide and rescale curve arcs so a local determinant estimate applies, choosing the scale from both the derivative and integer-grid bounds.

**Scope.** Earlier determinant estimates and decoupling proofs explicitly rescale several restrictions together before reusing an estimate. The specific simultaneous rank and conductor thresholds here do not recur.

## G16 · Build a dense progression-free set by encoding a sphere

[Input 715358](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean#L85) · [Consumer 715360](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean#L181) · [ThickExists, line 34](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean#L34) · [hostOfFieldOf, line 173](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L173) · **derived from stated inputs**

**Role in the argument.** For digits 0≤vᵢ<d use base B=4Ld. A forbidden relation j(b₂−b₁)=i(b₃−b₁) with 0<|i|,|j|≤L has digit coefficients of size <B. Reduction mod B and division, iterated, force the corresponding vector relation. On a common sphere, writing λ=i/j gives λ(λ−1)‖v₃−v₁‖²=0, contradicting distinctness. Pigeonhole among at most S(d−1)²+1 squared radii gives ≥dˢ/(S(d−1)²+1) encoded vectors. The range choice and translation of this density into frame data use the finite bounds in the source. Credit is recorded for the sphere idea. The coefficient-dependent base follows from the displayed estimate. the existence of an arithmetic host on this frame is G17.

**1.** [Behrend, original construction, pp. 331–332, conditions (i)–(ii)](https://pubmed.ncbi.nlm.nih.gov/16578230/) ([1946-12](https://pmc.ncbi.nlm.nih.gov/articles/PMC1078964/)). Behrend embeds lattice points on one sphere into the integers to build a dense set with no three-term arithmetic progression.

**2.** [Elkin, improved progression-free construction, §§3–4](https://www.cs.bgu.ac.il/~elkinm/progfree_math.pdf) ([2008-01-28](https://arxiv.org/abs/0801.4310v1)). Elkin improves the construction's density by taking a thin annulus and bounding then removing the resulting progressions.

**Additional bounded-ratio use.** [Alon and Shapira (2003), Lemmas 4.1–4.2 and (1), §7.1](https://www.cs.princeton.edu/courses/archive/spring04/cos598B/bib/AlonS-EasilyTestSat.pdf). A single integer slope set excludes all nonconstant weighted triples with positive integral coefficients summing to at most h. applied to unintended triangles. Take h=2L, m=ceil(n/(4L)), translate by −1, bound the loss and use support to lift a modular relation to an integer one. Later deletion of zero uses the host density margin.

**Scope.** The two three-term constructions are indirect at the bounded-ratio scope. The worked comparison adds Alon and Shapira for a family of weighted triples. A separate quantitative substitution and deletion of zero use the host margin.

## G17 · Use one arithmetic host to satisfy both estimates

[Input 552922](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13) · [Consumer 514617](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostOfField.lean#L17) · [supplyOfAdmOf, line 110](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L110) · [WindowInequalityOfArtinInputs, line 20](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L20) · **open on original inputs**

**Role in the argument.** Fix the family and exponent. Specialize the uniform arithmetic assertion to the geometric index selected at each scale and transport its native finite set. The simultaneous supply of eligible hosts and the uniform arithmetic estimates for them remain open.

**1.** [Elkies, Howe, Kresch, Poonen, Wetherell and Zieve, Theorem 1.3, Lemmas 4.1–4.2 and Proposition 4.3](https://arxiv.org/pdf/math/0208060#page=11) (2002). A double cover chosen for each sufficiently large genus has enough rational points and large rational Jacobian torsion rank simultaneously. The torsion estimate has the opposite direction to the desired cost upper bound.

**2.** [Cascudo, Cramer and Xing, Theorems 5.16 and 5.18, Lemma 5.17, pp. 21–22](https://arxiv.org/pdf/1207.2936#page=21) (2012). For every large extension degree one function field supplies the places, genus, class number and torsion estimate needed to solve Riemann–Roch conditions for multiplication. A subsequence alone would not give the required range.

**Scope.** Both examples select one field with two estimates at a prescribed size. Neither supplies the project’s simultaneous estimate on its number fields. The analytic interface permits a different compatible host at each scale.

## G18 · Use the local field attached to a place

[Input 289846](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsContinuousPadic.lean#L194) · [Consumer 546375](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean#L20) · **derived from stated inputs**

**Role in the argument.** At a finite place P of a number field, completion is a finite extension of ℚₚ. Its valuation ring is compact from its inverse system of finite residue quotients. This gives local compactness, the discrete valuation gives a nontrivial nonarchimedean topology, and the completion is complete. Its valuation agrees on the original field. recTExists uses this same completion as the input local field to local Langlands. The local-field assertion is obtained here. the existence and normalization of the local correspondence is a separate imported theorem.

**1.** [Tate's thesis, local theory, Chapter II, Local Theory](https://sites.math.rutgers.edu/~alexk/2023S572/Tate1950.pdf) ([1967](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/Introduction_to_Langlands_program.pdf)). Tate constructs local zeta integrals and Fourier transforms with respect to Haar measures on completions, then assembles them adelically.

**2.** [Gan–Ichino, local Gross–Prasad theorem, §1, Propositions 1.1–1.2 and §5](https://arxiv.org/pdf/1409.6824) (2014-09). Gan and Ichino work with local unitary theta correspondence over nonarchimedean local fields to prove a Fourier–Jacobi branching result.

**Scope.** Tate’s global-to-local construction actually uses completions of number fields as local fields for harmonic analysis. This is a reusable foundation for local calculations.

## G19 · Transfer a form through a theta kernel and identify its period

[Input 46433](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/HilbertNinetyQuotientHomEqIff.lean#L107) · [Consumer 15253](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L286) · [WeilTensorModels, line 288](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L288) · **derived from stated inputs**

**Role in the argument.** At every fixed datum the large integral converges and the supported small integral has rapid quotient-height decay. Both maps are globally nonzero on the actual tests. Strict Jacquet exponents give square integrability, the unique global head gives factorization, and the stable auxiliary multiplicity inequality gives a single realization in the original discrete spectrum. The two periods therefore agree up to one nonzero scalar on every matched pair.

**1.** [Harris–Kudla, On a conjecture of Jacquet, Lemma 5.2, seesaw identity, PDF p. 13](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf) ([2001-11-21](https://arxiv.org/abs/math/0111238v1)). Harris and Kudla use a seesaw and the Siegel–Weil formula to relate the trilinear period on a quaternion algebra to the central triple-product L-value.

**2.** [Gan–Ichino, proof by local theta correspondence, §5.6, PDF p. 19](https://arxiv.org/pdf/1409.6824) (2014-09). Gan and Ichino use local seesaw identities to transfer the Bessel case of Gross–Prasad to the Fourier–Jacobi case for unitary groups.

**Scope.** Theta seesaw comparisons of two periods have earlier automorphic applications. Chaining the comparisons requires further compatibility.

## G20 · Match test functions in a common quotient, place by place

[Input 15274](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L458) · [Consumer 15278](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L493) · [WeilTensorModels, line 474](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L474) · **derived from stated inputs**

**Role in the argument.** Construct a common normalized GL induction at split finite places using the exact pinned zeta integrals when ramified. normalize spherical integrals when unramified. At inert places the target is hyperbolic and the two unimodular source spaces are complementary, so Yamana 1.4 gives the required quotient map and a nonzero common vacuum. At infinity Paul–Trapa 4.1 gives the same ordered Levi and the same two inducing weights after the specified determinant twists.

**1.** [Du–Yang, §§2–5](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) ([2012-08-03](https://arxiv.org/abs/1208.0670)). Du and Yang match local Schwartz functions for distinct quaternion algebras by mapping both to the same induced representation. Their global theta coefficients compare representation numbers and degrees of Hecke correspondences.

**2.** [W. Zhang, smooth transfer theorem, Theorem 2.6, also Theorem 3.14](https://annals.math.princeton.edu/2014/180-3/p04) (2014-11-01). Zhang matches orbital integrals on different spaces to compare relative trace formulas for the unitary Gan–Gross–Prasad problem, proving smooth transfer in its setting.

**Scope.** Du–Yang match local Schwartz data by mapping both choices to a common induced representation. the global matching then has arithmetic consequences. The target’s archimedean approximation is extra.

## G21 · Regularize a representative while preserving the information tested downstream

[Input 425235](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/BlkGLMem.lean#L103) · [Consumer 468538](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/ThetaIntegralsAgree.lean#L36) · [ConjUInvMemGfC, line 242](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/ConjUInvMemGfC.lean#L242) · [TwistedSquareThetaIntegralsEq, line 28](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedSquareThetaIntegralsEq.lean#L28) · **derived from stated inputs**

**Role in the argument.** Full-rank tests at the split place surject on the small-source coinvariant. In a source Witt polarization the untransformed component of each expanding row is nonzero on the rational support. Adelic reduction, conjugated Heisenberg lattice/Schwartz bounds and lattice summation give |Θ| ≤ C_R H(h)^N T^(-R) on the reduced domain, proving ModInt for the same representative.

**1.** [Casselman and Shalika, Corollary 1.8, Proposition 2.1, Lemma 2.2](https://www.numdam.org/article/CM_1980__41_2_207_0.pdf#page=9) (1980). Vanishing on the complementary cells allows an averaged representative supported on the open Bruhat cell modulo the parabolic. The Whittaker integral converges there and varies holomorphically at fixed level.

**2.** [Brubaker, Buciumas, Bump and Friedberg, §2, (17), Proposition 2.1 and Theorem 2.2](https://arxiv.org/pdf/1704.00701#page=11) (2017). The same open-cell extension defines a functional on the twisted quotient. Intertwining operators descend and their scalar gives a Hecke action. The reuse within one tradition is explicit.

**Scope.** Open-cell support and coinvariants preserve specified tests in these examples. The kernel and domain assertions of the actual theta setting must be checked on their own.

## G22 · Turn the graph of matched pairs into a single nonzero scalar

[Input 555221](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaKernelMatchOnOppositeParabolic.lean#L79) · [Consumer 555222](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaKernelMatchOnOppositeParabolic.lean#L189) · [ThetaKernelMatchOnOppositeParabolic, line 94](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaKernelMatchOnOppositeParabolic.lean#L94) · [ThetaKernelMatchOnOppositeParabolic, line 150](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaKernelMatchOnOppositeParabolic.lean#L150) · [EqSmulOfStableGraph, line 36](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/EqSmulOfStableGraph.lean#L36) · **derived from stated inputs**

**Role in the argument.** Given both matched systems, historical real and finite Howe theorems imply the two actual global quotient kernels equal the finite-tensor kernels. PolMatch is onto on both sides. The graph is an automorphism, and Dixmier gives one nonzero scalar. So and constant approximants yield Match.

**1.** [Gurevich and Hadani, §3.1, p. 906](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/gurevichhadani2.pdf#page=13) ([2008](https://arxiv.org/abs/0808.1664)). The intertwiner between transverse Heisenberg models and a composite through a third model differ by one Gauss-sum multiplier. Both maps are invertible, a stronger hypothesis than is given on the RH route.

**2.** [Sun and Zhu, Lemmas 3.7 and 4.1, proof of Theorem 2.3(a)](https://arxiv.org/pdf/0903.1409#page=12) (2009). Smoothing maps defined by two nonzero distribution vectors have the same kernel. Passing to the common quotient gives two identifications with an irreducible space. They differ by one scalar, giving multiplicity one.

**Scope.** The common quotient supplies a scalar after kernel tests. The exact test maps and recovery of representatives remain specific to the application.
