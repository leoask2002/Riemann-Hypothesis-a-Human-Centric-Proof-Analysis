# Tracing earlier techniques in the Alpöge–Claude proof of the Riemann hypothesis

**A historical case study of 58 selected proof steps**

Leonidas Askianakis · Manuscript v1 (2026)

The paper compares a mathematical inference in a fixed Lean proof, the step that uses its conclusion, and a dated earlier argument. Among the 58 selected operations, the historical register identifies 48 with a comparable whole-operation precedent. Seven of the ten remaining operations admit a local derivation from earlier ingredients. All five endpoint deductions in the historical reconstruction still depend on a common estimate for the weighted prime-power sum attached to each primitive character. [Frozen atlas cited by the manuscript](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/tree/5368c189c53ad0b3e8dde49133a58ae754a31fa1) · [Original Lean proof edition](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005)

## Where to find the evidence

| Question | Public material |
| --- | --- |
| What did the historical coding rule count? | [58 operations](anc/operations.csv) and [121 frozen historical candidate records](anc/historical-evidence.csv) |
| What happens under the earlier rule? | [77 original direct-label records](anc/earlier-labels.csv), of which 58 match the on-route inventory. The public export omits the private workspace URL column. All coding fields are preserved. |
| What actually transfers between two proofs? | [14 worked passage comparisons](anc/worked-evidence.csv), including the signed-window countercomparison and the Alon–Shapira construction for G16 |
| How do the graph partitions compare? | [Endpoint labels](anc/endpoint-labels.csv), [partition contingencies](anc/partition-contingencies.csv) and [cluster figure data](anc/context-profiles.csv) |

## Reproduce the paper’s tables

From the repository root, with Python 3.11 or later and assertions enabled, run

```sh
python manuscript/v1/anc/replay.py
python manuscript/v1/anc/check-coding.py
python manuscript/v1/anc/check-partitions.py
```

The historical bins are 34 with two or more whole-operation uses, 14 with one, and 10 with constituent evidence. The paired comparison gives 44 affirmative decisions under the earlier rubric and 48 under the later one. Eight entries gain an affirmative decision and four lose one. The context-versus-Ward adjusted Rand index is 0.840914 on 798,081 jointly assigned declarations. The historical scripts check the aggregation of recorded judgments. The [worked evidence](anc/worked-evidence.csv) gives the hypotheses and translations a reader can examine directly.

To repeat the endpoint join from the full membership archive, run `python manuscript/v1/anc/replay.py .` from the repository root. To refit the partitions, follow the [graph setup instructions](../../REPRODUCING.md), then run `python manuscript/v1/anc/replay-refit.py . path/to/rankings.sqlite`. The recorded fit used Python 3.12.14 and NumPy 2.3.5.

The v1 PDF has 23 pages and SHA-256 `324402a1ad71e1c3d676986f3464a3ceca50173a6836eb8d5327f94b89cf8af8`. The [59-page illustrated reader](../prime-sum-windows-reader.pdf) is the project's earlier exposition. [Citation and attribution](../../CITING.md)
