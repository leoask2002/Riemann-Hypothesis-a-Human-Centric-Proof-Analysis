Each heading tests the operation at the proof interface described on the frozen card. A derived operation can have upstream dependencies elsewhere in the ledger. An open row states which mathematical input still lacks a historical derivation.

## G02 · Select auxiliary primes with several simultaneous requirements

**Historical derivation open.** Fix M, ε, A. Obtain the pair threshold at (ε, ε/2, A, 8M), the auxiliary growth threshold and exp(1+log(8M)), then take their maximum. At every eligible Y insert Yᴬ and Y^(ε/5)(log Y)² in pair_exists. The same q,d satisfy the congruences, coprimality and twist estimates in PairGood. WinPairs needs the estimates at the pair it passes to VWin.

[QH.pairEx · 551907](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/MeanSquareBounds/pairEx.lean#L112) → [UpperTheory.T3.supplyOfAdmOf · 552922](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Taylor–Wiles (1995), §4, auxiliary sets Qₙ in the proof of the main theorem. Congruence selection and the required zero-free boxes for the same q,d follow by Chinese remaindering, effective Chebotarev and a zero-density count. The outstanding estimate is the progression-normalized second moment for each subfamily, its continuum-y supremum and tail or logarithmic-derivative control. An all-squarefree quadratic large sieve has a larger averaging population. See the G03/G02 supplement.

The frozen comparison records 2+ whole-operation use(s). No citation to Taylor–Wiles, auxiliary sets Q for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://virtualmath1.stanford.edu/~rltaylor/hecke.pdf) · [Second comparison](https://arxiv.org/abs/1311.4600) · <mention url="[workspace reference]">Frozen card</mention>

## G03 · Supply prime norms and controlling estimates over short intervals

**Derived at the stated interface.** Use the identity class of the ray class field of ℚ(√−d) modulo M. With B=4dM², Chebotarev's parameter is ≤B, degree over the base is ≪B, and a possible exceptional zero has 1−β≫B⁻³. Subtract estimates at X and X(1+h), remove degree-two and ramified ideals, then select a generator equal to 1 modulo M. Writing 2α=a+b√−d gives 4p=a²+db², M∣b and 2M∣a−2−b, with ≫hX/(B⁴log X) primes. Linnik supplies the separate small progression prime. The supplement checks the absolute thresholds and the two Lean calls.

[UpperTheory.T3.shortNorm · 552897](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/Primes.lean#L5) → [UpperTheory.Top.hostOfField · 514616](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostOfField.lean#L8). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Thorner–Zaman (2018 preprint, 2019 journal), Theorems 1.4 and 3.3. Xylouris (2011), Theorem 1.1. The mathematical transfer closes for both prime estimates. G02's weighted twist requirements and G17's common design are audited separately.

The frozen comparison records 1 whole-operation use(s). No citation to Thorner, main theorem for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/variant-of-the-bombierivinogradov-theorem-in-short-intervals-and-some-questions-of-serre/C3FA83E31282228AF1A68E82832D4A4C) · [Second comparison](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G04 · Realize many local specifications in one automorphic representation

**Historical derivation open.** For a regular polarized cusp representation, splitting gives unramifiedness there. The assumptions on the nonsplit places give the other cases and local data, and polarization gives conjugate self-duality after the norm-character computation. Weak descent selects one U. Strong descent further invokes factor uniqueness, rigidity and multiplicity one on that U.

[UpperTheory.Gal.Desc.desc_of · 531305](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/Strong.lean#L127) → [UpperTheory.Gal.Desc.desc · 531299](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/BcBackOffT.lean#L28). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Labesse (pre-2010 manuscript), §5, Théorème 5.1, Remarque 5.2 and the subsequent packet and descent arguments. The original trace comparison imposes a degree hypothesis and packet conditions. The tests with Mok's quasi-split classification and weak base change leave the specified inner form and exceptional components to establish.

The frozen comparison records 2+ whole-operation use(s). No citation to Labesse, §§5–6 for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://webusers.imj-prg.fr/~michael.harris/CBCM.pdf) · [Second comparison](https://arxiv.org/abs/1206.0882) · <mention url="[workspace reference]">Frozen card</mention>

## G05 · Attach an ℓ-adic Galois representation and compare it place by place

**Historical derivation open.** Fix π, ℓ and ι. The same continuous semisimple r must meet every away-from-ℓ compatibility in PropsB, the shifted infinite weights and their conjugation identity, and the above-ℓ comparison under LocTied. Assemble the clauses into Row0b only after identifying the representation and normalizations.

[UpperTheory.GalStar.PropsB · 545101](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean#L54) → [UpperTheory.GalStar.Row0b · 545102](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean#L69). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Shin (2011), Theorem 1.2 and Corollary 1.3. Barnet-Lamb–Gee–Geraghty–Taylor (2011 preprint), Local-global compatibility for l=p II, main theorem. Shin's CM and regularity hypotheses, including the even-rank restriction in his theorem, and the hypotheses of the above-ℓ result require transfer to the release's full input range. Comparing two unrelated semisimplifications loses the required same r.

The frozen comparison records 2+ whole-operation use(s). No citation to Shin, Theorem 1.2 and Corollary 1.3 for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://math.berkeley.edu/~swshin/StableGal.pdf) · [Second comparison](https://arxiv.org/abs/1105.2242) · <mention url="[workspace reference]">Frozen card</mention>

## G06 · Use congruences and integral realizations to pass between automorphic weights

**Historical derivation open.** coreAll_of requires SeedFinOdd, CongFinOdd and TLiftK. Form limFinOdd from the first two, then use closed traces, descent off T and the theta lift before deriving the row and its local compatibility. Integral congruence alone supplies only part of the construction.

[UpperTheory.Gal.Int.coreAll_of · 532846](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean#L20) → [UpperTheory.Gal.Int.galoisLocalGlobal_of_geometry_lift · 532848](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean#L27). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Hida (1986), Iwasawa modules attached to congruences of cusp forms, §§1–3, pp. 231–273. Hida's ordinary families of modular forms do not identify the odd-rank seed with the limiting representation on the needed unitary groups. A stable lattice supplies a reduction, but gives no lift with the required local type.

The frozen comparison records 1 whole-operation use(s). No citation to Hida (1986), Iwasawa modules attached to congruences of cusp forms for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://www.numdam.org/item/ASENS_1986_4_19_2_231_0/) · [Second comparison](https://pmihes.centre-mersenne.org/item/10.1007/s10240-008-0016-1.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G07 · Extract usable local information from a large Galois image

**Scope correction to the frozen label.** The single field of OpenImageCondition is RowT. VwinOfRow passes h twice, once as OpenImageCondition.mk h and again directly. RowT requires a continuous semisimple representation, weights and placewise compatibility. Its local IsQpBig(w,n) condition requires E_w ≃ ℚ_p and either n=1 or p>16n², where p is the residue characteristic at w. The cited edge carries no open-subgroup conclusion. Review of the window proof found a separate Burnside spanning argument in a different coefficient-prime branch, now R05.

[UpperTheory.One.vwin_of_row · 502037](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L4) → [UpperTheory.FinalTheorems.everyCharacter_of_row · 514632](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean#L7). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Serre (1972), Théorème 2, and Hui–Larsen (2017) were the frozen historical comparisons. The actual row is compared in G05 with Shin, Theorem 1.2. The frozen label conflated openness with representation compatibility. Retain the row for replication and reassign its genuine content to G05 and the window junction. R05 has its own source, conclusion and historical evidence.

The frozen comparison records 2+ whole-operation use(s). No citation to Serre, Théorème 2 for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf) · [Second comparison](https://arxiv.org/abs/1707.07366) · <mention url="[workspace reference]">Frozen card</mention>

## G08 · Bound a locally trivial global cohomology group by duality

**Historical derivation open.** For finite ℓ-primary modules, prescribed continuous action and local data, form the normalized nine-term sequence. Kernels of localization are paired with dual kernels. Finiteness and the product of local factors can then bound a global kernel after the local terms and chosen twist are identified. At ℓ=2 the real places require the specified treatment or totally complex base.

[PositivityTheory.Lit1.PTN.nineAddFS_V · 673387](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNineTerm/PoitouTateNormalisedHolds.lean#L13) → [PositivityTheory.Lit1.PTN.poitouTateNormalised_holds · 673388](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNineTerm/PoitouTateNormalisedHolds.lean#L18). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Geisser–Schmidt (2017), Poitou–Tate duality for arithmetic schemes, Theorems A and B. The exact sequence and duality have historical inputs. A duality pairing alone leaves the sizes of the dual and local kernels uncontrolled. The remaining inference is the particular negative-twist inequality uniformly over the fields of the arithmetic window.

The frozen comparison records 2+ whole-operation use(s). No citation to Mazur–Rubin, §§1–2 and dual Selmer group for this operation was located in Alpöge’s four-page release note (20 November 2026). The earlier use is a historical comparison. [Primary comparison](https://arxiv.org/abs/1709.06913) · [Second comparison](https://www.numdam.org/item/10.5802/jtnb.933.pdf) · <mention url="[workspace reference]">Frozen card</mention>

## G09 · Control every layer by passing to a cyclotomic tower

**Derived at the stated interface.** In the cyclotomic ℤℓ-tower over the abelian field K take X=lim Cl(Kₙ)[ℓ∞] under norm. The structure theorem and μ=0 make X finitely generated over ℤℓ. Beyond a finite layer, a prime over ℓ is totally ramified, so the next layer is disjoint from the Hilbert ℓ-class field. Reciprocity makes its class norm onto. Projection from X is then onto every sufficiently late class group. Thus dim over 𝔽ℓ of Cl(Kₙ)/ℓ is at most dim X/ℓX. Enlarge r for the finitely many earlier layers. Cardinality is at most ℓʳ. The specified roots, including i at 2, put K(μ_{ℓⁿ}) in the cyclotomic tower.

[UpperTheory.V.Published.FerreroWashington · 508304](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PublishedTheorems/FerreroWashington.lean#L7) → [UpperTheory.V.FW.ferreroWashington · 479514](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/FerreroWashingtonIndex/FerreroWashington.lean#L104). The direct graph reference is identified here alongside the wider mathematical step.

**Historical test.** Ferrero–Washington (1979), main theorem, pp. 377–395. Iwasawa (1970 ICM), On Zℓ-extensions of algebraic number fields, pp. 391–394. The uniform exponent is a rank bound. The full class number may grow. This derivation supplies the tower-rank ingredient only; the conversion to ABound requires additional cohomology.

The frozen comparison records 2+ whole-operation use(s). Discovery item 11 names an Iwasawa tower and a function-field pigeonhole analogy. It does not establish that every tower reference below influenced discovery. [Primary comparison](https://annals.math.princeton.edu/1979/190-2/p05) · [Second comparison](https://www.jstage.jst.go.jp/article/tmj1949/31/1/31_1_91/_pdf/-char/en) · <mention url="[workspace reference]">Frozen card</mention>

[Iwasawa, 1970 ICM, pp. 391–394](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf) · [Iwasawa, 1973](https://annals.math.princeton.edu/1973/98-2/p04)

## Detailed derivations

G02–G03. The ray-class calculation supplies the uniform prime norms. The congruence-pair test isolates the weighted estimates still needed for the chosen pair. <mention url="[workspace reference]"></mention>

G07 and R05. The two original G07 lines reuse G05’s local compatibility. The residual matrix span has its own producer, historical source and identifier R05. <mention url="[workspace reference]"></mention>

G09 to G10. The tower-rank bound enters the odd-prime and dyadic obstruction budgets. <mention url="[workspace reference]"></mention>
