# One character, many auxiliary objects

Fix a primitive character ψ. Suppose a zero has real part β greater than 1/2. Choose θ between 1/2 and β, then choose losses small enough for the comparison. The question throughout the proof is whether a bound obtained on varying arithmetic data still controls the same observable for ψ.

```mermaid
flowchart TD
  H["Fixed character and hypothetical zero"] --> P["Pole and signed moment of the fixed observable"]
  A["Cohomology and trace estimates"] --> J["Both estimates on the same eligible host"]
  T["Theta lifts, divisibility and height"] --> J
  J -. "historical reconstruction open at the common input" .-> W["One-sided bound on entire arbitrarily late windows"]
  W --> M["Compare the same signed moment and derivative order"]
  P --> M
  M --> Z["Exclude the zero in the right half-plane"]
  Z --> E["Conductor, finite Euler factors, dual-character reflection and five exports"]
```

### A window a reader can test

For every sufficiently late interval with endpoints Y and Y^(1+δ), suppose one can produce a point with G(y) ≥ c y^γ, where c > 0 and γ > θ. Then one such interval entirely satisfying G(y) ≤ C y^θ and starting later than (C/c)^(1/(γ−θ)) is impossible for C > 0. A large *negative* value has a different consequence. The quantifiers are visible in `Deduction.zeroFree_of_rpow_window`. Given any starting threshold, the hypothesis supplies a later interval on which the bound holds for **every** point. The arithmetic construction has to supply that interval for the relevant observable. [Pinned Lean statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean#L10-L13)

**Why A01 counts one whole-operation precedent.** Kaczorowski and Pintz obtain signed oscillation on sufficiently late power intervals under their Mellin-transform and real-axis hypotheses. It is the positive excursion that can defeat a uniform upper bound. Schlage-Puchta’s Theorem 3 gives a large *absolute* error for a different prime sum. A negative excursion is compatible with the upper bound, so the ledger retains that paper as a partial comparison. To challenge A01, check the sign, the observable, the interval and the analytic hypotheses on both sides. [Kaczorowski–Pintz, Theorem 1, equations (2.2)–(2.3)](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf#page=3) · [Schlage-Puchta, Theorem 3](https://arxiv.org/abs/1912.00853) · [Evidence ledger](../data/historical-evidence.csv)

### A join a reader can break

If P holds only at host 0 and Q only at host 1, separate existence statements leave their common intersection empty. The proof needs both estimates on the same host chosen after fixing the character, exponent loss and scale. G17 concerns this common input. G31 identifies how a chain of theta lifts buys multiplicity and what its determinant costs. Alpöge attributes the choice of length about √X to Claude. The original proof, the earlier techniques it invokes, and our independent attempts to assemble them are separately identified. [Discovery account](https://alpo.ge/remark.pdf)

### A source-level descent

Review B01 in the atlas. The Iwahori double-coset calculation supplies coefficient valuations for a characteristic polynomial. A Newton-polygon argument gives separability. A reader can recover a familiar construction inside a proof whose main narrative uses the language of traces and representations. Ask which hypotheses concern every matrix in the selected coset. [Original consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/DoubleCosetSeparation.lean#L51)

### Return to the endpoint

Check which character the functional equation supplies after reflection. Then recover the imprimitive cases, explicit pole exception and zeta specialization in their respective domains. Compare A18 (a single operation) with A21 (the combined endpoint package). A second reading follows C01: the compact version selects a favorable auxiliary point for a remainder comparison. The mathematical role and order of quantifiers differ from the whole-window input. [Original five statements](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean) · [Compact source](https://github.com/lsernau/grh-lean/blob/72fead102f66/grh-compact/src/New/Main.lean#L131)

## Read the five conclusions without changing their hypotheses

| Export in the original Main.lean | In words |
| --- | --- |
| `riemannHypothesis` | The Mathlib proposition for the Riemann zeta function. |
| `riemannZeta_eq_zero_re` | A zeta zero other than the excluded negative even integers, with s different from 1, has real part 1/2. |
| `LFunction_ne_zero_of_half_lt_re` | For a character modulo a nonzero modulus and Re(s) > 1/2, exclude the exceptional combination of the trivial character and s = 1. The L-function is then nonzero. |
| `LFunction_eq_zero_re` | A zero of any such character in the open critical strip has real part 1/2. |
| `LFunction_eq_zero_re_of_isPrimitive` | The zero statement in that open strip with the additional assumption of primitivity. |

**Try the inference yourself.** Suppose one construction gives a host with a small height, and a second construction gives a host with enough divisibility. What lets you put the two estimates into one determinant inequality? You need the same eligible host, or a proved transfer carrying one estimate to the other host with controlled loss. Take two points, red and blue. Give only red the height property and only blue the divisibility property. Both existence statements are true and the proposed joint conclusion fails. The [checked Lean example](../lean/ReadingExamples.lean) proves exactly that logical distinction. The arithmetic problem is to provide the missing compatibility with its actual parameters. [G17 case study](../reconstruction-v2/G17-common-host.md)

A second check is to point to the sign and the derivative order on both sides of the analytic comparison before using a zero to obtain a contradiction. To extend the result by symmetry, say aloud which character appears after reflection. If you can explain those two transitions and locate their hypotheses in the atlas, you can follow the main route without reading the declarations in file order. [Formal definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean)
