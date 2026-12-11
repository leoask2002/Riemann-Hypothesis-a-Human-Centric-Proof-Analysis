# Changing fields, auxiliary primes and Galois data

The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors.

## G01 · Keep ψ while the cyclotomic host changes

[Input 514702](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/TwistForm.lean#L14) · [Consumer 552922](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13) · [FieldChi, line 24](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/FieldChi.lean#L24) · [TopWin, line 93](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L93) · **derived from stated inputs**

**Role in the argument.** Pull the fixed primitive character back through the level quotient and identify the four kernel conditions under the chosen cyclotomic host.

**1.** [Ohshita, Definitions 4.7–4.10 and Proposition 5.3(2)](https://arxiv.org/pdf/1103.3384#page=24) (2011). A named character on a real cyclotomic tower is kept in circular-unit derivative relations as auxiliary factors vary. For a cubic character of conductor 13 and p=7, adjoining two auxiliary cyclotomic factors yields four fixing restrictions. The parameters are our specialization.

**2.** [Kurihara, §§1.1–1.2 and Lemmas 4.3–4.4](https://ems.press/content/book-chapter-files/27328#page=14) (2003). A specified character acts by scalars in an auxiliary extension in a Stickelberger calculation. Taking the third power of the Teichmüller character at 11 and fields at 23, 67 and 89 gives four tests. This is our specialization. Ohshita credits Kurihara’s methods.

**Scope.** The precedents preserve a named character through four restrictions in other fields. The actual dyadic factor, two quadratic conditions and later analytic use are project-specific.

## G02 · Select auxiliary primes with several simultaneous requirements

[Input 551907](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/MeanSquareBounds/pairEx.lean#L112) · [Consumer 552922](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13) · [WinPairs, line 27](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L27) · **derived from stated inputs**

**Role in the argument.** Fix M, ε and A before choosing the primes. Take the maximum of the analytic pair threshold, auxiliary growth threshold and exp(1+log(8M)). For each eligible Y insert Yᴬ and Y^(ε/5)(log Y)² in pair_exists. Nested congruence-conditioned second moments, zero-density exclusions and two Perron cutoffs supply the twist estimates for the same q,d satisfying the progression tests. The further simultaneous design condition belongs to G17.

**1.** [Taylor–Wiles, auxiliary sets Q, Proposition 2 and the sets Qₙ, PDF pp. 10–11](https://virtualmath1.stanford.edu/~rltaylor/hecke.pdf) ([1995](https://annals.math.princeton.edu/1995/141-3/p02)). Taylor and Wiles choose sets of auxiliary primes with prescribed congruence and residual Frobenius behavior to patch Hecke algebras.

**2.** [Maynard, proof of the main proposition, Proposition 4.1 and its proof, §§4–6](https://arxiv.org/abs/1311.4600) (2013-11). Maynard imposes admissible shifts and one common congruence class before applying a multidimensional sieve to find many primes in one tuple.

**Scope.** Taylor–Wiles choose auxiliary primes meeting several local conditions simultaneously. The analytic estimates and common cohomological window here add other requirements.

## G03 · Supply prime norms and controlling estimates over short intervals

[Input 552897](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/Primes.lean#L5) · [Consumer 514616](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostOfField.lean#L8) · [hostOfFieldOf, line 173](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L173) · **derived from stated inputs**

**Role in the argument.** Use the identity class of the ray class field of ℚ(√−d) modulo M. With B=4dM², Chebotarev's parameter is ≤B, degree over the base is ≪B, and a possible exceptional zero has 1−β≫B⁻³. Subtract estimates at X and X(1+h), remove degree-two and ramified ideals, then select a generator equal to 1 modulo M. Writing 2α=a+b√−d gives 4p=a²+db², M∣b and 2M∣a−2−b, with ≫hX/(B⁴log X) primes. Linnik supplies the separate small progression prime. The supplement checks the absolute thresholds and the two Lean calls. The mathematical transfer closes for both prime estimates. G02's weighted twist requirements and G17's common design are audited separately.

**1.** [Thorner, main theorem, Theorem 1.1](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/variant-of-the-bombierivinogradov-theorem-in-short-intervals-and-some-questions-of-serre/C3FA83E31282228AF1A68E82832D4A4C) ([2014-05-21](https://arxiv.org/abs/1405.5486)). Thorner proves a short-interval Bombieri–Vinogradov theorem for Chebotarev sets, combining splitting conditions and interval length.

**2.** [Balog and Ono, Theorems 2–3](https://uva.theopenscholar.com/files/ken-ono/files/062.pdf#page=3) (2001). Short-interval supply for a conjugacy class in a fixed Galois extension gives nonvanishing Fourier coefficients. Constants may depend on the field. This application concerns prime supply, distinct from the zero accounting in A06.

**Scope.** Short-interval Chebotarev estimates already count prime norms under splitting conditions with a limited interval length. The range and uniformity in the actual field parameters require separate estimates.

## G04 · Realize many local specifications in one automorphic representation

[Input 531305](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/Strong.lean#L127) · [Consumer 531299](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/BcBackOffT.lean#L28) · [Development, line 20](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean#L20) · **derived from stated inputs**

**Role in the argument.** One pure definite unitary group, quasi-split at the finite places, carries the required simultaneous descent. The determinant of the restricted extended parameter gives the stable spherical image condition also in even rank.

**1.** [Labesse, §§5–6](https://webusers.imj-prg.fr/~michael.harris/CBCM.pdf) ([2011](https://academic.hep.com.cn/fed/CN/chapter/9781571462275/chapter06)). Labesse obtains CM base change and descent in the discrete spectrum under his stated hypotheses using a stabilized trace formula.

**2.** [Mok, main classification theorems, Theorems 2.5.1, 2.5.2 and 2.5.4](https://arxiv.org/abs/1206.0882) (2012-06). Mok classifies tempered local packets and the discrete spectrum of quasi-split unitary groups, organizing local components via a common parameter.

**Scope.** The local-to-global realization method already appears in unitary-group base change and packet classification. The inner form and exceptional local data demanded here have to satisfy those theorems’ hypotheses.

## G05 · Attach an ℓ-adic Galois representation and compare it place by place

[Input 545101](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean#L54) · [Consumer 545102](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean#L69) · **derived from stated inputs**

**Role in the argument.** A single global representation for each polarized cusp has the prescribed jumps, calculations at every required unramified place, crystallinity and the restricted WD tests for every admissible local-law dictionary.

**1.** [Shin, Theorem 1.2 and Corollary 1.3](https://math.berkeley.edu/~swshin/StableGal.pdf) ([2011-05-01](https://annals.math.princeton.edu/2011/173-3/p09)). Shin uses cohomology of compact Shimura varieties to construct Galois representations over CM fields and compare their local data away from ℓ.

**2.** [BLGGT, main theorem, Theorem A, Theorem 1.1 and Corollary 1.2](https://arxiv.org/abs/1105.2242) (2011-05). Barnet-Lamb, Gee, Geraghty and Taylor establish local–global compatibility at places dividing ℓ, with distinct semisimplification conclusions under different weight hypotheses.

**Scope.** Attaching Galois representations to automorphic representations and checking local parameters is an earlier construction for CM fields. The different places and crystallinity clauses retain their original hypotheses.

## G06 · Use congruences and integral realizations to pass between automorphic weights

[Input 532846](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean#L20) · [Consumer 532848](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean#L27) · [RowSrc, line 6](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean#L6) · **derived from stated inputs**

**Role in the argument.** A permitted normalization from Newton identities reduces all positive and negative Satake powers to at most (2a+1)|W| tests, uniformly in every later Hecke family. The seed, polynomial estimate and compact archimedean rank-change formula are also reconstructed. The seed, simultaneous spectral approximation and definite rank change now meet at coreAll_of.

**1.** [Hida (1986), Iwasawa modules attached to congruences of cusp forms, §3, Theorem 3.1 and discussion of (3.6)](https://www.numdam.org/item/ASENS_1986_4_19_2_231_0/) (1986). Ordinary p-adic families and their congruence modules relate forms at varying weights through integral Hecke algebras.

**2.** [Deligne and Serre, §§6.8–6.12](https://numdam.org/item/10.24033/asens.1277.pdf#page=17) (1974). Raise weight with a form congruent to one, lift residual eigenvalues after scalar extension and reduce a stable lattice. An arbitrary chosen eigenvector need not lift.

**Scope.** Integral p-adic variation across modular weights and reduction/lifting of residual representations are earlier automorphic methods. The specific odd-rank seed, limiting step and theta lift form a more restrictive sequence here.

## G07 · Extract usable local information from a large Galois image

[Input 502037](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L4) · [Consumer 514632](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean#L7) · **upstream input consumed by a wrapper**

**Role in the argument.** The single field of OpenImageCondition is RowT. VwinOfRow passes h twice, once as OpenImageCondition.mk h and again directly. RowT requires a continuous semisimple representation, weights and placewise compatibility. Its local IsQpBig(w,n) condition requires E_w ≃ ℚ_p and either n=1 or p>16n², where p is the residue characteristic at w. The cited edge carries no open-subgroup conclusion. Review of the window proof found a separate Burnside spanning argument in a different coefficient-prime branch, now R05. The frozen label conflated openness with representation compatibility. Retain the row for replication and reassign its genuine content to G05 and the window junction. R05 has its own source, conclusion and historical evidence.

**1.** [Serre, Théorème 2](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf) ([1972](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf)). Serre proves adelic openness for the torsion representation of a non-CM elliptic curve over a number field, giving large image away from finitely many primes.

**2.** [Hui–Larsen, abstract and main theorems, Theorem 1.2 in the revised text, §4.2](https://arxiv.org/abs/1707.07366) (2017-07). Hui and Larsen obtain maximality statements for compatible systems under a criterion on their monodromy and applications to abelian and hyper-Kähler varieties.

**Scope.** These precedents concern upstream information about the image. The named wrapper consumes that input. Crediting the wrapper itself with its proof would be circular.
