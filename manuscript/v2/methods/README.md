# How to read the 58 method comparisons

**Every method in the selected register has two dated comparisons when indirect applications count.** The 116 entries are comparison slots. A single paper may appear in several slots for different operations. Two applications in one tradition can qualify. Neither authorial influence nor historical priority is inferred.

The unit is an inference in a proposed route to RH and the Dirichlet form of GRH. For each inference, the reader can follow a producer and consumer in the [pinned Lean source](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005), inspect the input assumptions, compare the two dated uses and check the limit of the comparison. A dependency sometimes leads through a wrapper. Where available, extra links expose the mathematical step behind it. The declaration numbers belong to the archived graph. The linked file and line identify the location in the pinned revision.

## Reading order

| Cards | Chapter | Question |
|---|---|---|
| A01–A07 | [Windows and families](01-windows.md) | Which sum stays fixed as the auxiliary field varies? |
| A08–A15 | [Moments and poles](02-moments.md) | How can a one-sided bound exclude a singularity? |
| A16–A21 | [Endpoint statements](03-endpoints.md) | Which character is reflected and what happens at the boundary? |
| G01–G07 | [Arithmetic data](04-fields.md) | How are compatible local and global inputs selected? |
| G08–G14 | [Prime costs](05-obstructions.md) | Which valuation pays for which obstruction? |
| G15–G22 | [Matching](06-matching.md) | When can local comparisons refer to a single object? |
| G23–G27, G29–G31 | [Height and multiplicity](07-height.md) | How does local divisibility contribute to a global estimate? |
| G32–G35, G49–G51 | [Assembly](08-assembly.md) | How do normalization, summation and transfer use that estimate? |

Numbering follows the selected register. The gaps in the G sequence are intentional. This is a retrospective inventory, not a completeness theorem about every declaration in the proof graph. Of the selected 58, 52 are locally derived with stated inputs, five are open and G07 is a scope correction. The larger register includes eight additional operations and 34 connections. Its 60 derived operations include the 52 here.

## Reconciliation with the first manuscript

The [first register](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/manuscript/v1/anc/operations.csv) classified 34 cards with at least two comparable uses, 14 with one and ten with constituent evidence. Thus 48 had at least one qualifying use in that edition. For this comparison select two records on each paired card, one on each singleton and none on the others. That yields 82 selections from 121 candidates. The archive did not grade every candidate separately. The first one or two listed candidates are our display selections, subject to the scope notes. The [worked readings](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/manuscript/v1/anc/worked-evidence.csv) include countercomparisons, such as the unsigned excursion that fails the signed test for A01.

| Paired after this step | New comparisons | Cards |
|---|---|---|
| 34 | 82 selected initially | Earlier count, capped at two per card |
| 37 | 3 | A13, A17, G13 |
| 48 | 11 | A01, A06, A10, A11, G03, G06, G25, G30, G32, G34, G49 |
| 50 | 4 | G12, G21 |
| 51 | 2 | G10 |
| 52 | 2 | G22 |
| 53 | 2 | A07 |
| 54 | 2 | G17 |
| 55 | 2 | A21 |
| 56 | 2 | G14 |
| 57 | 2 | G01 |
| 58 | 2 | G31 |

Each of the 34 further comparisons has a source, date, locator and argument in [the supplement](additions.json). A date may refer to a first preprint, a cited version or a journal issue. The cutoff is 20 November 2026. All selected dates are from earlier calendar years. Some dates and section numbering refer to different versions of the same work. A paper’s proof of its own result is distinguished from our substitution on new inputs. For G14 the special-value formulas are published and the summation over a range is our consequence. For G01 the four-restriction specializations are ours. For G31 the two determinant applications count under the indirect criterion and belong to one lineage. Imposing an additional independent-transfer requirement on G31 alone leaves 57 paired. No register-wide claim of independence follows. G16 explicitly distinguishes three-term constructions from the additional bounded-ratio example.

## Reproduce and challenge the decisions

Run from this directory with Python 3.10 or later.

```sh
python check.py
python check.py --repo ../../..
```

The first command is self-contained. It reads [the frozen extract](frozen.json) and [the supplementary judgments](additions.json), recalculates the bins and compares the resulting [machine register](register.json) and eight chapters with the committed files. The second command checks the extract against the full repository, including the [earlier operation summaries](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-1/operations-v31.csv) and [later statuses](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4-followup/ledger-3-4a.csv). Use --write to regenerate after an intentional input change. The optional full-checkout comparison expects the manuscript/v1/anc directory and the two earlier reconstruction registers in that checkout.

The verifier checks the identities, status joins, cutoff, link format, distinct URLs within each pair, membership and exact rendering. It does not fetch links, recheck Lean or decide whether a given comparison is mathematically adequate. For a challenge, quote the card ID and source locator, identify the premise or conclusion that changes and test whether the stated comparison survives that change. A direct proof requires all premises, parameters and quantifiers on the original objects. A documented analogy requires only the operation or trade-off stated in the card’s scope.

