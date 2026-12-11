# Tracing 57 methods in the Alpöge–Claude proof of the Riemann hypothesis

The [frozen register](../v2/methods/register.json) has 58 labels and 116 comparison slots. G07 forwards a hypothesis twice. It does not establish an open-image theorem. Excluding that wrapper leaves **57 substantive operations**, each with at least one historical comparison under a rule that allows indirect uses. This reanalysis supersedes the inherited G07 interpretation and headline counts in [the original snapshot](../v2/). It preserves the original records so a reader can reconstruct the change.

## Which comparisons survive?

A whole use (W) performs the assembled operation in a comparable role. A constituent (C) supplies one identifiable inference. A trade-off (T) preserves a specified quantitative gain and cost. U means the passage fails this comparison. [The 116 assessments](passages.json) identify both the surviving inference and the conditions missing from the transfer. Each passage received one AI-assisted editorial grade. Access to primary texts was uneven. These judgments remain open to correction.

| Accepted grades | At least one, original | Two, original | Two, repaired | Largest repaired subset with no source address reused |
| --- | ---: | ---: | ---: | ---: |
| W | 29 | 8 | 8 | 8 |
| W or C | 55 | 52 | 54 | 40 |
| W, C or T | 57 | 55 | 57 | 41 |

The best original comparison is a whole use for 29 operations, a constituent for 26, and a trade-off alone for G31 and G35. The two repairs are constituent matches. In G18 the [Gan–Ichino globalization, §6.4](https://arxiv.org/pdf/1409.6824#page=23) realizes the local extension at a specified place. In G50 [Gan, Qiu and Takeda, §2.6 and Theorem 1.2](https://arxiv.org/pdf/1207.4709#page=11) impose complementary ranks with preserved parity. Neither amounts to the full transfer of hypotheses.

To measure source reuse, drop the fragment from each URL, keep parallel edges and maximize the number of disjoint pairs by exhaustive search within connected components. Distinct source addresses need not be independent intellectual lineages. The script also tests the dependence on the 34 supplementary passages, the two repairs, and the removal of Yu and Gallagher. A separate test changes the unit in A09 or adds a graph witness to G16. These are one-at-a-time comparisons.

## What follows mathematically?

The [local register](../v2/route/rows.json) gives 52 derivations among the 57 selected operations at their stated inputs. G08, G13, G14, G17 and G31 remain open in this reconstruction. Six connections overlap these questions. The missing joint estimate requires compatible arithmetic and geometric data at each point of a window for a fixed character. The corrected reading of G07 concerns a forwarded input. The separate residual span calculation is R05. Following an export backwards also uncovers R01, a coordinate localization step omitted by the original inventory.

The count measures a selected mathematical route. It neither proves the whole argument from historical sources nor establishes the sources used by a person or model. See [the original Lean release](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) and [Sutherland’s verification record](https://math.mit.edu/~drew/grh/) for the separate formal result.

## Reproduce the analysis

From the repository root, run the following with Python 3.11 or later. Keep assertions enabled.

```sh
python -B manuscript/v2/verify.py --repo .
python -B manuscript/trace/verify.py
```

The second command runs the new scripts in a temporary directory. For a persistent copy of the results, change into `manuscript/trace` and run the following.

```sh
python -B study.py
python -B compare.py
python -B sensitivity.py
python -B model-study.py
python -B make_atlas.py
```

Open `comparisons.html` for the passage reader. Inspect `sensitivity.json` for all selected pairs, component polynomials, the R01 path and alternate grades. The script `make_atlas.py` generates the eight-part LaTeX appendix. With ReportLab installed, `python -B figures.py` regenerates the five vector graphics.

The proposed experiments distinguish source exposure from expert intervention. The 28 assignments in [cases.json](cases.json) are **artificial test data**. The scorer reports verification and signature rates on all assigned attempts. For each problem it contrasts average witness and checking support with search, then compares those differences across the two availability groups. With one artificial problem per group the uncertainty of that difference cannot be estimated. No model ran in this example.

Automated checks test the specified data and calculations. Historical interpretation, independence of evidence, proof completeness and scientific priority require separate review.
