# Independent reading A of the 25 endpoint declarations

The five exports use **four proof terms and one shared input**. The two zeta exports use the same theorem. The all-character strip export selects one part of a conjunction whose construction also proves a zeta result. That other zeta proof contributes no premise to the selected strip result.

Line numbers are inclusive and relative to `src/`. Files named by basename below lie in these directories.

- `Main.lean` and `Statements.lean` are at the root.
- `MainTheorems.lean` is in `Supplements/Kernels/`.
- `CritLine.lean` and `RhOfRight.lean` are in `Formalism/GammaFactorNonvanishing/`. Their declarations have prefix `Formalism.VW.`.
- `HalfPlane.lean`, `ClaimStrip.lean` and `EveryCharacter.lean` are in `Development/AutomorphicArithmetic/CharacterBoxes/`.

## Exports and immediate implementations

| Row | Main.lean | Export | Proof used |
|---|---|---|---|
| 1022210 | 4 | `riemannHypothesis` | `rhOfAll` at the imported type `RiemannHypothesis` |
| 1022211 | 6 | `riemannZeta_eq_zero_re` | The same `rhOfAll`, accepted at the explicit zeta proposition |
| 1022212 | 8 | `LFunction_ne_zero_of_half_lt_re` | `allChi` directly |
| 1022213 | 10 | `LFunction_eq_zero_re` | `claimAll.2.1`, the strip component |
| 1022214 | 12 | `LFunction_eq_zero_re_of_isPrimitive` | `critAll` directly |

The common boundary is `allChi`, outside the 25 rows. At `MainTheorems.lean` 7 its body is `UpperTheory.FinalTheorems.everyCharacter`. Its type `UpperTheory.EveryCharacter` unfolds at `EveryCharacter.lean` 13–14 to the same right-half-plane assertion as the public statement. This reading stops at that boundary and at imported library results. It checks how the input is used and gives no independent proof of it.

## What the types quantify over

| Statements.lean | Matching Claim definition in HalfPlane.lean | Scope |
|---|---|---|
| 1063432 `RiemannZetaZerosOnLine` 3–4 | 514615 `Claim.Zeta` 9–10 | All complex zeros of ζ, excluding 1 and −2(n+1) for natural n. No strip hypothesis. |
| 1063433 `DirichletLNonvanishingRightOfHalf` 6–8 | 514613 `Claim.HalfPlane` 3–4 | All characters of every nonzero natural level. For Re(s) > ½, require χ ≠ 1 or s ≠ 1, so s = 1 is covered for nonprincipal χ. |
| 1063434 `DirichletLZerosOnLine` 10–12 | 514614 `Claim.Strip` 6–7 | At every such level, any character and any zero with 0 < Re(s) < 1. |
| 1063435 `PrimitiveDirichletLZerosOnLine` 14–16 | No separate Claim definition | Require χ primitive before quantifying over s in the same open strip. |

Each zero-location conclusion is Re(s) = ½. These seven definitions specify propositions. Matching types let Lean reuse terms without an extra theorem. In particular, the shared zeta statement does not make the other three exports applications of a zeta theorem.

## Both zeta exports

- **1063437** `rhOfAll`, `MainTheorems.lean` 9, supplies `allChi` to **719873** `rh_of_every`, `CritLine.lean` 29–32. The latter specializes the level and character to 1, uses s ≠ 1 for the disjunction and rewrites by `LFunction_modOne_eq`. This supplies right-side ζ nonvanishing to `rh_of_right`.
- **719874** `rh_of_right`, `RhOfRight.lean` 5–9 and 61–62, splits at ½. Equality finishes immediately and a zero on the right contradicts the input. On the left, lines 10–30 use ζ(0) ≠ 0 to exclude s = 0, show t = 1 − s lies on the right, exclude t = 1 and t = −n, then apply `riemannZeta_one_sub` at t and the input at t.
- Lines 31–60 combine nonvanishing of the power prefactor, Γ(t), cos(πt/2) and ζ(t) against the functional equation. A cosine zero forces s = −2k for integral k. Negative k contradicts the left-side bound, zero contradicts s ≠ 0, and positive k gives the excluded natural index k − 1. This proof uses neither `Claim.zeta` nor a strip theorem.

## Primitive strip export

- **1063438** `critAll`, `MainTheorems.lean` 11–13, passes `allChi`, the level, character, primitivity, point, bounds and zero to **719872** `critLine`, `CritLine.lean` 11–27. Lines 13–16 exclude 0 and 1 and split under the assumption Re(s) ≠ ½. Line 27 rules out the right side directly.
- On the left, lines 17–26 preserve primitivity by `conductor_inv`, turn the given zero into a completed zero, and apply the inverse character’s completed functional equation. The input rules out a zero of χ⁻¹ at 1 − s **at the original level**. The proof produces that zero by dividing the reflected completed zero by the gamma factor.
- **719871** `gammaFactor_ne_zero`, lines 6–9, is used at line 21 on the original side. Parity reduces the factor to Γℝ(s) or Γℝ(s+1), both nonzero for Re(s) > 0. The lemma itself has no nonzero-level instance. The reflected division uses `zero_div`, with no second gamma estimate.

## All-character strip export

**1063439** `claimAll`, `MainTheorems.lean` 15–16, packages `allChi`, `Claim.strip allChi` and `Claim.zeta allChi` as a right-nested conjunction. The projection at `Main.lean` 10 selects the middle proof. The following six declarations are in `ClaimStrip.lean`.

- **514585** `Claim.strip` 59–73 splits at ½. Equality and the right side finish at 72–73. Only the left side, 65–71, needs a nonzero conductor, reduction to the primitive character, and reflection. It applies the input at **the conductor**, to the inverse primitive character at 1 − s. Both right-side applications use the point inequality in the disjunction.
- **514582** `Claim.prim_zero` 23–33 uses the upper strip bound to exclude 1, changes level from the conductor, and rewrites the raised character as χ. The resulting zero product gives a primitive zero or a vanishing finite Euler factor. **514581** `Claim.factor_ne_zero` 7–21 excludes the latter for each prime p by combining ‖ψ(p)‖ ≤ 1 and ‖p^(−s)‖ < 1. This needs only Re(s) > 0 and no nonzero-level instance.
- **514584** `Claim.prim_reflect` 42–57 converts the primitive zero to a completed zero, preserves primitivity under inversion, applies the inverse character’s completed functional equation and divides back at 1 − s. **514583** `Claim.gamma_ne_zero` 35–40 supplies the original denominator estimate at 51 by parity. It assumes a nonzero level. The two parity proofs and the two primitive reflection arguments repeat mathematics in separate terms. Neither implementation calls the other.
- **514586** `Claim.zeta` 75–100 is the extra packaged proof. Lines 75–83 exclude 0, invoke `Claim.strip` at level 1 inside the strip, and use library nonvanishing for Re(s) ≥ 1. For Re(s) ≤ 0, lines 84–100 exclude the zeros of Γℝ(s) using s ≠ 0 and the trivial-zero exclusions. They reflect a completed ζ zero and contradict library nonvanishing at 1 − s. The supplied s ≠ 1 is introduced but unused. The call runs from `Claim.zeta` to `Claim.strip`, never in reverse.

The declaration-level inclusion of the last proof under the strip export is explained by the conjunction. Counting it as another ingredient needed to deduce the strip, counting the two public zeta names as independent proofs, or deriving the primitive export by specializing the all-character strip theorem would each misdescribe the displayed terms.
