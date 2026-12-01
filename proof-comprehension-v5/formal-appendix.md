# Appendix F. The complete project source

The five theorems end in one small file. `src/Main.lean` imports the statements and the results that supply their proofs. The complete proof term written on each of its five theorem lines is a name or a projection. Reading those lines tells us exactly where to start following the proofs. Following them requires the definitions and theorems to which those short terms refer. The PDF carries the entire author release and its pinned source libraries in the attachment `formal-proof-sources.zip`. [Released source](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005)

## F.1 The five end points

| Line of `src/Main.lean` | Theorem in the release | Complete right-hand side |
| --- | --- | --- |
| 4 | `riemannHypothesis` | `rhOfAll` |
| 6 | `riemannZeta_eq_zero_re` | `rhOfAll` |
| 8 | `LFunction_ne_zero_of_half_lt_re` | `allChi` |
| 10 | `LFunction_eq_zero_re` | `claimAll.2.1` |
| 12 | `LFunction_eq_zero_re_of_isPrimitive` | `critAll` |

The first two entries use precisely the same term. Mathlib defines `RiemannHypothesis` at lines 185–186 of `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`. The submission spells out that proposition in its own `src/Statements.lean`. The audit contains a one-line formal check that these two propositions are equal by definitional reduction. The remaining three propositions, also in `Statements.lean`, specify the exception at the pole of the principal character, the open strip in which the line statement holds, and the primitivity condition where it is needed. Each entry in the table can be located by its exact name in the attachment. [Main](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean) · [Statements](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean) · [Mathlib definition](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185) · [Audit source](https://math.mit.edu/~drew/grh/Audit.lean)

## F.2 What a source proof looks like

One small geometric fact used in the analytic argument is worth reading at its original scale. Suppose a complex disk has center $z$ and radius $r\leq\Re z$. Every point $w$ in its interior has positive real part. The strict inequality comes from membership in the open ball. Lean turns that membership into a norm bound and uses $|\Re(w-z)|\leq\lVert w-z\rVert$ to bound the change in real part. The source then finishes by linear arithmetic. The following is the entire proof, including its statement, at lines 75–81 of `landauWindow.lean`. [Open-ball lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L75)

```lean
theorem landau_window_re_pos {z w : ℂ} {r : ℝ} (hr : r ≤ z.re) (hw : w ∈ Metric.ball z r) :
    0 < w.re := by
  have h1 : ‖w - z‖ < r := by simpa [dist_eq_norm] using hw
  have h2 : |(w - z).re| ≤ ‖w - z‖ := Complex.abs_re_le_norm _
  have h3 := (abs_lt.mp (h2.trans_lt h1)).1
  simp only [Complex.sub_re] at h3
  linarith
```

Several longer proofs from the main exposition can be read the same way. In the following list the line number is the beginning of an actual declaration; the `lookup` command gives its entire recorded span and numbered source.

- `UpperTheory.Comparison₂.level_family` begins on line 41 of `PrimitiveCosets/LevelFamily.lean`. Follow the preceding definition of the weights and the proof of their sum identity to see how one arithmetic level becomes a family for the analytic theorem. [Level family](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L41)
- `UpperTheory.Comparison₂.core_gm` begins on line 12 of `PrimitiveCosets/CoreGm.lean`. Here the common arithmetic realization enters the bound for the level sum. Its assumptions tell the reader which data must be available together. [Geometric bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L12)
- `Deduction.landau_window_contra` begins on line 20 of `DedekindLFunctions/LandauTheorems/landauWindow.lean`. Its quantified hypothesis supplies both a window scale and a derivative order. Line 83 begins `Deduction.landau_window`, which calls on the analytic apparatus to exclude a pole. [Window contradiction and criterion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L20)
- `Claim.prim_zero`, `Claim.prim_reflect`, `Claim.strip` and `Claim.zeta` begin on lines 23, 42, 59 and 75 of `CharacterBoxes/ClaimStrip.lean`. Reading them in that order follows the passage to the conductor, the reflection of a primitive zero, the conclusion throughout the strip and the specialization to ordinary zeta. [Descent and reflection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L23)

## F.3 Reading the attachment offline

In the complete PDF, citations to the pinned project source open the printed module at its cited line. The folios have page labels S1 onward, their own directory and a bookmark for each module. The attachment `cited-lean-modules.zip` contains the original UTF-8 text of these printed files. The larger attachment extends the search to the entire project and the imported libraries. Readers using a browser preview can save the PDF and open its attachments panel in a desktop PDF viewer.

Save `formal-proof-sources.zip` from the PDF viewer's attachments panel. Python 3.12 or later can run the ZIP directly. These commands print the complete endpoint file, the source of one named theorem and the upstream definition of RH. Each works with the ZIP in place.

```text
python formal-proof-sources.zip read src/Main.lean
python formal-proof-sources.zip lookup Deduction.landau_window_contra
python formal-proof-sources.zip external mathlib Mathlib/NumberTheory/LSeries/RiemannZeta.lean 185 186
python formal-proof-sources.zip verify
```

The file index covers all 175,187 Lean files and their 17,374,215 physical lines. The attachment also preserves `lean-toolchain`, `lakefile.toml` and `lake-manifest.json`. Reconstructing the author archive from its fourteen parts yielded a stream of 239,275,554 bytes. A SHA-256 digest was computed for each of its 175,190 regular members. The sorted list of paths and digests agrees with the published manifest. The `verify` command repeats the comparison on the files recovered from the attachment. The declaration lookup uses 1,063,284 project declaration locations in James Shore's v0.2.1 inventory. Whole-file lookup also covers modules that have no declaration entry in that inventory. [Original checksums](https://github.com/tamnd/riemann-lean/blob/af705e0d9a5904326eb0693310e36d9484df7f8f/manifests/parts.sha256) · [Per-file manifest](https://github.com/tamnd/riemann-lean/blob/af705e0d9a5904326eb0693310e36d9484df7f8f/manifests/files.sha256) · [Location data](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1)

The project explicitly imports 348 distinct module names outside its source tree. Every one resolves in the bundled foundations. The attachment carries the full source of Lean 4.33.1, Mathlib at commit `0df444a3`, and all eight additional packages pinned by the Lake manifest. These ten Git trees contain 22,935 regular files and ten symbolic links. Their 16,438 Lean files include implementation, library and test sources. For every snapshot, the archive verifier reconstructs the Git tree from the bytes, names, executable modes and link targets. Its root must equal the tree named in the exact pinned Git commit. The Lean tree includes the source of the kernel that performs type checking. [Lean release](https://github.com/leanprover/lean4/tree/819816b2e0a3bf405af45ae5c7af2491d8f5bee6) · [Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474)

## F.4 From source identity to kernel evidence

Two questions deserve separate answers. Is a reconstruction using precisely this source? The attachment answers that through hashes and the two tree comparisons. Do the elaborated proofs inhabit the intended propositions with the stated axiom dependencies? That requires a build, kernel checking and comparison with the challenge. No Lean build was run for this edition. The attachment includes the independent audit source, audit output, checker logs and sandbox build scripts. Sutherland reports that a sandboxed `lake build Main` reproduced the published export byte for byte and that independent kernels accepted the proof. His axiom audit lists `propext`, `Classical.choice` and `Quot.sound` for each of the five theorems. [Verification record and rebuild conditions](https://math.mit.edu/~drew/grh/) · [Axiom audit](https://math.mit.edu/~drew/grh/audit.log) · [Statement comparison](https://math.mit.edu/~drew/grh/con-leche-compare.log)

The dependency records supply another inventory with a different unit of account. The union of the five target dependency sets in Shore's kernel-constant projection has 1,484,729 constants, including generated constants, with 1,270,184 classified as project-owned. Of the remainder, 204,488 are attributed to Mathlib, 9,796 to Lean core, 258 to Batteries and three to Aesop. A location in that graph says which dependency can be followed. The attached sources say what was written. The independently verified elaborated export is a separate artifact of 61,570,595,788 bytes before compression. Its published hash and replay instructions are in the attachment. [Kernel dependency data](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1) · [Export and checksums](https://math.mit.edu/~drew/grh/)

For a fresh build, `python formal-proof-sources.zip info` gives the restoration commands. On a suitable case-sensitive POSIX filesystem these recreate the original project and its nine pinned Lake package checkouts. With Lean 4.33.1, Git, native build prerequisites and sufficient compute already provisioned, `lake build Main` is the project build entry point. The compact attachment supplies the formal proof and its libraries as source. Prebuilt modules, a ready-to-run compiler and the separate exported proof require their own storage and provisioning. [Sandbox build script](https://math.mit.edu/~drew/grh/sandbox-build.sh)
