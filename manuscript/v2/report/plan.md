# Manuscript and reporting plan

## The question and the audience

A skeptical number theorist should be able to pick any of the 58 named operations, inspect the formal input and its consumer, reconstruct the mathematical role, and dispute either historical comparison without having to accept a claim about all the others. A reader interested in formal proof should be able to rerun the graph checks without drawing historical conclusions from a dependency edge.

**Proposed title.** A historical precedent for every catalogued method in a proposed proof of the Riemann hypothesis.

**One-sentence pitch.** We can trace the design of the selected argument end to end through earlier mathematical practice, including examples from coding theory and arithmetic geometry, and identify exactly where using these techniques together still requires proof.

## Order of presentation

| Part | Task for the reader | Evidence to show |
|---|---|---|
| Opening | Understand one surprising, checkable transfer | The polynomial and 55, 124, 605 comparison in the [manuscript](manuscript.md). Label the example as ours and the method as prior work. |
| Corpus and selection | Identify the exact object being studied | The [five statements and formal verification](../notes/endpoint-appendix.md), [original graph audit](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/backwards-audit/scope.md) and [selection protocol](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/methods/protocol.md). Explain the separate 58, 66, 34 and 255 populations before reporting percentages. |
| Analytic argument | Keep one character fixed and follow its observable | The [conditional deduction](../notes/analytic-reconstruction.md), including the pole calculation, the sign correction and the full-window order of quantifiers. |
| Arithmetic | Compare a local budget with a global integer | Show one marked trace construction, the fixed-prime and low-weight ranges, and the [failed shortcuts](../notes/trace-integer-progress.md). |
| Geometry | Follow the same period, grid and norm through each operation | The [determinant and multiplicity calculation](../notes/flexible-geometry.md), [toric comparison](../notes/geometric-window.md) and [theta chain](../notes/character-window-lineage.md). |
| Synthesis | Test the compatibility of witnesses at a fixed scale | The [residual matrix](residuals.md). Do not interchange the order of scale and host selection. |
| Interpretation | Distinguish reuse, new combinations, priority and proof | The [paired register](matrix.md), the cases below, and the separate causal-attribution field of each idea. |
| Appendices | Reproduce the claims without reading every page in order | The [technical index](notes.md), [machine checks](reproduction.md) and [review questions](review.md). |

## Publication outputs

1. **Mathematics paper.** Retain the fixed-character argument in the main text. Include the original counterexamples, especially the incorrectly signed bound and two disjoint witness sets. Put the other proof details, technical estimates and source pinpoints in the indexed companion. Each locally derived row names its assumptions.
2. **Seminar.** Start with the worked polynomial, derive the switch from forced vanishing to an upper budget, and ask which lattice measures both effects. Move to G31. Close with the smallest statement that would discharge the historical endpoint condition. A graph of source locations is useful after the example has explained what to look for.
3. **Public repository.** Keep manuscript v1 immutable. Submit the new material as a reviewable change under manuscript/v2. Record the pinned proof revision and v1 baseline, the command and result for each replay, known exclusions, corrected links, and the version of the comparison rule. Tag a reviewed release only after disposition of substantive objections. No tag, journal submission or external endorsement is implied here.
4. **Corrections.** Use one issue per disputed historical judgment or mathematical dependency. Quote the stable ID, edition, source location, disputed premise and replacement evidence. Link fixes in both the human chapter and its generating data. Regenerate the totals before describing the result publicly.

## Wording for reporting

**Supported.** All 58 selected operations have at least two dated comparisons under a rule that permits indirect applications and shared lineages. Every remaining operation or link has a concrete earlier comparison. A locally derived implication states what follows if its inputs hold.

**Requires further mathematics.** An independent derivation using only earlier inputs must establish the common analytic estimate or give a complete alternative, with all quantitative hypotheses checked. Reconstructing the particular original route additionally requires closing the bypassed operations and connections. Verification of the supplied formal proof is a separate evidentiary question.

**Requires further historical evidence.** Assertions of first discovery, actual influence or the absence of new ideas. An explicit acknowledgment may establish credit for one choice. It cannot be extrapolated to all 58. Do not attribute endorsement to an institution or to unnamed readers.
