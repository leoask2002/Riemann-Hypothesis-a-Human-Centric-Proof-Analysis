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

For every sufficiently late interval with endpoints Y and Y^(1+δ), suppose one can produce a point with G(y) ≥ c y^γ, where c > 0 and γ > θ. Then one such interval entirely satisfying G(y) ≤ C y^θ and starting later than (C/c)^(1/(γ−θ)) is impossible for C > 0. A large *negative* value has a different consequence. This explains why the sign of an earlier oscillation result matters. Apply the schematic lemma only after matching observable, normalization, exponents and hypotheses. Follow A01 → A08 → the signed-moment comparison in the atlas. [Earlier signed result](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf) · [Absolute-value comparator](https://arxiv.org/abs/1912.00853)

### A join a reader can break

If P holds only at host 0 and Q only at host 1, separate existence statements leave their common intersection empty. The proof needs both estimates on the same host chosen after fixing the character, exponent loss and scale. G17 concerns this common input. G31 identifies how a chain of theta lifts buys multiplicity and what its determinant costs. Alpöge attributes the choice of length about √X to Claude. The original proof, the earlier techniques it invokes, and our independent attempts to assemble them are separately identified. [Discovery account](https://alpo.ge/remark.pdf)

### A source-level descent

Review B01 in the atlas. The Iwahori double-coset calculation supplies coefficient valuations for a characteristic polynomial. A Newton-polygon argument gives separability. A reader can recover a familiar construction inside a proof whose main narrative uses the language of traces and representations. Ask which hypotheses concern every matrix in the selected coset. [Original consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/DoubleCosetSeparation.lean#L51)

### Return to the endpoint

Check which character the functional equation supplies after reflection. Then recover the imprimitive cases, explicit pole exception and zeta specialization in their respective domains. Compare A18 (a single operation) with A21 (the combined endpoint package). A second reading follows C01: the compact version selects a favorable auxiliary point for a remainder comparison. The mathematical role and order of quantifiers differ from the whole-window input. [Original five statements](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean) · [Compact source](https://github.com/lsernau/grh-lean/blob/72fead102f66/grh-compact/src/New/Main.lean#L131)
