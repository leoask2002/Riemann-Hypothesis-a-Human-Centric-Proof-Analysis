## How the common proof supplies `allChi`

This source review stops at the immediate premises of the two component proofs. It does not establish kernel acceptance. Paths start at `rh-lean/src/`. The table abbreviates paths within `Development/AutomorphicArithmetic/`.

| Key | Path |
|---|---|
| C | `CharacterBoxes/` |
| G | `Foundations/GaloisRepresentations/` |
| T | `ThetaCorrespondence/ThetaPairLifts/` |
| W | `AutomorphicVarieties/ModularityArgument/` |
| D | `W/ThresholdArguments/DenseThresholdCases/` |
| L | `T/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean` |

### The conclusion and its supplier

`Supplements/Kernels/MainTheorems.lean:7` gives `allChi` the proof `UpperTheory.FinalTheorems.everyCharacter`. Its type `UpperTheory.EveryCharacter` quantifies over every nonzero natural modulus, every complex Dirichlet character χ of that modulus, and every complex s. From `1 / 2 < s.re` and `χ ≠ 1 ∨ s ≠ 1` it concludes `LFunction χ s ≠ 0`. This includes imprimitive characters. The exception requires **both** χ = 1 and s = 1 (`C/EveryCharacter.lean:13–14`).

`C/MainConclusion.lean:7–11` applies `everyCharacter_of_row` to `h = UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter`. With namespaces shortened, the resulting application is

```lean
every_character_of_literature_of_vWin
  ⟨h, UpperTheory.Zero.LLC.recTExists, h⟩
  (vwin_of_row h)
```

The supplier applies `galoisRepresentations_of_thetaLift` to `UpperTheory.TP.K.tLiftK`. The former passes `geoOne_holds` and the lift to `galoisLocalGlobalStrong_of_geometry_lift`. Its conversion `Row0.row0b` takes `Row0 recT` to `Row0b recT`, retaining the witnesses `r, wt, HT`. The weaker local requirement uses `IsQpBig.isQp` to apply a result valid under `IsQp` (`G/IntegralStructures/RowSrc.lean:4–6`, `G/IntegralStructures/GaloisRepresentationsOfThetaLift.lean:4–6`, `G/IntegralStructures/Development.lean:18,27–31`, `G/TypeConditions/WeightsConjBis.lean:15–20,75–86`).

### What is shared

Write R for `UpperTheory.GalStar.Row0b (fun v rc => UpperTheory.Zero.LLC.IsRecT v rc)`. The supplier's `Gal.Int.recT` unfolds to the predicate inside the parentheses. Both `One.M.Row` and `V.Z.Win.RowT` unfold to R (`Foundations/UnitarySphericalFixing/SatakeParameters/RecT.lean:4–6`, `W/AutomorphyLifting/WeakOfAtt.lean:10,15,47`).

* **Global obligation R.** For every CM number field E with algebraic closure Ω, prime ℓ, isomorphism `Qbar ℓ ≃+* ℂ`, rank a ≥ 1, regular algebraic `π : CuspSub E a` and character χ of the maximal real subfield satisfying `PolarizedPair π χ`, there must exist a continuous semisimple representation `r : G E Ω →* GL (Fin a) (Qbar ℓ)`, integer weight and embedding-indexed multisets of integers satisfying `PropsB`. These include the shifted infinitesimal-character and conjugate-weight equations, `AwayB` away from ℓ, and `AboveB` for the specified local bridges. The local conclusions are conditional. For example, `AwayB x y` gives dimension equality, and gives equality of the parameters under `Tor y` and `y.mono0` (`G/TypeConditions/WeightsConjBis.lean:26–73`).
* **Local existence.** R tests compatibility against **every** admissible `rc`. The separate `RecTExists` supplies **some** `rc : IrrGL (w.adicCompletion E) → WD v` for each number field, closure, valuation subring, finite place w and proof v that the subring lies above w. `IsRecT v rc` requires a local Artin map and `LawsT` for that same rc. The proof `recTExists` obtains an Artin map and a cuspidal assignment, extends the latter, and fills the laws for the extension (`Foundations/LocalLanglands/IsRecTOfIsRec.lean:55–80`, `Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean:20–66`).

In `OpenLiteratureStatements`, the fields in order are `caraianiLocalGlobalDual : One.M.Row`, `localLanglandsExists : Zero.LLC.RecTExists`, and `galoisRepOfPolarizedPairLit : One.M.Row` (`L:215–218`). Thus h supplies the first and third fields. This reuses a proof of a quantified existence statement. The constructor chooses no single representation across different specializations.

### The window input

`D/VwinOfRow.lean:4–5` applies `One.Join.automorphic_window_of_inputs` to `OpenImageCondition.mk h`, `UpperTheory.BaseChangeIdentities.baseChangeN`, and h. Here h supplies both the record's only field `galoisRepOfPolarizedPairLit : RowT` and the final `RowT` argument. The middle argument supplies `BaseChangeIsobaricN` independently. It requires an isobaric decomposition with the specified local and weight compatibilities for unitary automorphic inputs of positive rank over CM fields unramified at every finite place over the maximal real subfield (`D/TemperedProductOfSquareIntegrable.lean:207–208`, `D/TopMainZj.lean:38–47,71–74`, `Foundations/BaseChangeIdentities/DefiniteNHolds.lean:5–6`, `Development/WeilBound/RepresentationTheoryGL/ArchimedeanBaseChange/ArchimedeanBaseChangeProof/BaseChangeIsobaricNOf.lean:18–46`).

`Top.VWin` requires `VWinAt ψ 401` for every primitive character ψ. For each $0<ε<1/52$ and each $e:\mathbb R\to\mathbb N$ with $x^{2+8ε}≤2^{e(x)}≤2x^{2+8ε}$ for $x≥1$, choose $J≥1$ and a threshold $X_0$. For every $X≥X_0$ and every `WinPair ε (X^(1/J)) q d`, there must be a common $Y≥X^{1/J}$ with $Y^2≤X$ such that **every** $x∈[Y,Y^2]$ satisfies `VAt`. For every field satisfying `IsChiField ψ (e x) q d`, closure and local data family, this requires finite `shaLen` at each prime p and each integer index $1≤i<\lfloor x^{401}\rfloor$. The sum of these lengths weighted by $\log p$ over any finite set of primes must be at most $\sqrt{\exp(x^ε)}$ (`C/ExistsPageN.lean:12–49`, `Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/PrimePairSizeCondition.lean:5–11`).

### How the literature proof consumes the window

At `L:810–813`, `every_character_of_literature_of_vWin O hV` calls `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` with seven arguments in the following order (`T/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean:69–73`).

| Position | Required proposition | Supplied proof |
|---|---|---|
| 1 | `Fc.S0.UnitaryGroupThirdPlaceHypotheses` | `published_results_eigen O` (`L:666–726`) |
| 2 | `FunPr.ThetaLocalInputs` | `published_results_first O` (`L:727–780`) |
| 3–4 | `WeilTensorModels.ThetaIntegralsAgree`, then `LocalMatching` | Projections .1 and .2 of the same conjunction `theta_integrals_agree_and_local_matching_of_literature O` (`L:561–566`) |
| 5 | `CovTop.CovolumeBoundOfX` | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` applied to the fifteen inputs below (`L:812`) |
| 6 | `Zero.LLC.RecTExists` | `local_langlands_gl_recT_exists_of_literature O` (`L:283–284,313–314`) |
| 7 | `Top.VWin` | hV unchanged, supplied here by `vwin_of_row h` |

The first two arguments are records (`T/ThirdPlaceSeries/BernsteinUnitaryProductIrreducible.lean:22–82`, `T/LocalTypeDictionary/BernsteinUnitaryProductIrreducible.lean:5–59`). In the first record, the polarized cuspidal result uses the third field of O and the above-ℓ result uses its first field (`L:285–286,389–390,459–462,671,688`). The same `baseChangeN` also feeds the definite unitary result (`L:259–262,672`). The field `siegelEisensteinSimplePole` has type `UnusedSlot72`, an abbreviation for `True`, filled by `trivial` (`L:505–506,718`, `T/LocalTypeDictionary/DiscreteSpectrumResidualClassification.lean:7–9`).

The third argument requires decay for every admissible triple, `OneConst` and `Coinv` for every match, and separate choices of signs for `StepBeta` and `StepAlpha`. The fourth requires existence of matched maps for each admissible triple (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean:581–592`).

The fifth argument requires a nonnegative threshold C₀ and the eventual `L3` bound for all C ≥ C₀ within `Closed FamHyp` (`T/ThirdPlaceSeries/LiftLambdaBound.lean:60–61`). In order, its inputs are `ResolutionCharZero`, `PrincipalisationCharZero`, `PoincareLelongInv`, `HSUse`, `MoriwakiBigStatement`, `FarguesExact`, `ZarhinStatement`, `NefRR`, `SiegelToroidalIntegral`, `ToroidalForFanKS`, `SemiAbelianLieSeminegative`, `PointSeparationPair`, `ArDegree`, `PublishedHodgeBundleTheorems`, and `GrothendieckDeformation`. Inputs four and five come directly from `hsUse_outright` and `moriwakiBig_outright`. All other applications take O, including `published_results_arithmetic O` at position fourteen (`T/ThirdPlaceSeries/TopCovolSlim2Use.lean:16–17`, `L:781–809,812`).

The sixth argument passes `O.localLanglandsExists` through `llOf_alt`. Its body returns the first proof and ignores the other eleven arguments (`T/ThirdPlaceSeries/LlOf.lean:18–21`). The full application uses the literature record **and** the window to obtain half-plane nonvanishing.
