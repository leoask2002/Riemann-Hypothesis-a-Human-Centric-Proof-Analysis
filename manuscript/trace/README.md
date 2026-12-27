# The human mathematics behind AI-assisted discovery

Could every technique in the Alpöge–Claude proof have a precedent in earlier human mathematics? This is a conjecture for the entire proof. We find a match for **all 65 recorded operations even when the cited works are restricted to 2019 or earlier**. The rule includes a quantitative trade-off. The inventory is retrospective. The scripts expose the judgments and the outstanding mathematical work.

| Passages admitted | Comparable whole use | Constituent only | Trade-off only |
| --- | ---: | ---: | ---: |
| Fixed passages dated through 2019 | 30 | 33 | 2 |
| Original 57 operations and eight additions | 32 | 31 | 2 |
| Add [Alon and Shapira, Lemmas 4.1–4.2](https://www.cs.princeton.edu/courses/archive/spring04/cos598B/bib/AlonS-EasilyTestSat.pdf) for G16 | 33 | 30 | 2 |
| Also add [Fraser, Lemma 6.2, (17), pp. 18–19](https://par.nsf.gov/servlets/purl/10382110#page=19) for G35 | 33 | 31 | 1 |

G16 uses a set avoiding weighted means for bounded positive coefficients, with a quantitative density estimate. The application to an orbit still requires a reduction to those integer equations. G35 absorbs fixed factors with predetermined small exponent losses. The bound on extra surviving characters has to be supplied separately. For G31, [Voutier, Lemmas 7–8 and (1)](https://arxiv.org/pdf/1211.3110#page=12) shows a gain from repeated divisibility and a competing column cost. This does not supply the changing theta-space estimate. A correspondence does not establish a historical influence.

The two inventories have 355 rows, 58 shared IDs and 297 distinct IDs. These comprise 65 selected proof operations, 197 other project entries, 34 compatibility checks and one forwarding label. The additional project entries have 98 whole-use and 99 constituent candidates based on archived descriptions. Live resources can change. Exact pre-release dates for all versions have not been independently established.

## Test the dates

Run `python -B extensions.py` from this folder, then open `historical.html`. The table selects one earlier passage per operation, giving precedence to grade, then earlier year, then smaller source position. `chronology.json` includes the 122 placements, year cutoffs, single-address deletions, selected comparisons and 26 date checks. It also distinguishes three version issues involving Inoue, Bernstein–Lapid and Cantor–Straus.

| Date restriction | Operations with at least one match |
| --- | ---: |
| 2010 or earlier | 48 |
| 2015 or earlier | 62 |
| 2018 or earlier, work dates in the register | 64 |
| 2019 or earlier | 65 |
| Through 2019, remove 27 bibliography-only placements | 58 |
| Through 2019, instead remove 34 placements with no written date rationale | 52 |
| Through 2019, remove both groups | 39 |
| Restore one dated comparison per lost operation | 65 |

The last test gives 29 whole uses, 34 constituents and two trade-offs. The 26 replacements use explicit date evidence. A link can point to a later revision. G25 separately tests [Schembri’s 2018 text](https://arxiv.org/pdf/1804.07225v1#page=8) in place of its 2019 publication date. G31 requires reading the [1983 correction](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/42/3) alongside the 1982 citation.

These tests concern the record of human-authored works. They do not measure invention, model access, or the coverage of as yet unrecorded inferences. The wider project includes mixed provenance in H02, H13 and H15. Each cites [a 2026 exposition that credits AI assistance](https://terrytao.wordpress.com/2026/08/12/a-digestion-of-the-proof-of-sendovs-conjecture/).

## Reproduce the larger analysis

Use Python 3.11 or later without optimization. Run `python -B verify.py` to test the code against the sibling v2 register in a temporary directory. Running `python -B extensions.py` here writes the population, grade and cohort summaries, the linked reader for 205 extra comparisons, and the connection index. It rejects a missing source slot or a difference between the selected source and its pinned record. The historical judgments remain editorial.

The [300-proof comparison](controls.json) contains anonymized grouped counts per proof, using a stricter earlier-use rule. The baseline has 2,259 qualifying matches among 3,277 recorded operations. All 300 proofs have a match somewhere and 71 have one at every operation. This is a separate study. None of its records reaches 50 operations. The assignment scorer uses entirely synthetic data and tests a case where perfect switching of approach gives zero additional verified successes.

The reconstruction derives 60 local deductions and 28 connections at stated inputs. Open deductions G08, G13, G14, G17 and G31 overlap six open connections. The [connection notes](junctions.json) and [full register](../v2/route/README.md) state what remains. There is no new independent proof of RH in these materials.

## The original 57 methods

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

Open `comparisons.html` for the passage reader. Inspect `sensitivity.json` for all selected pairs, component polynomials, the R01 path and alternate grades. The script `make_atlas.py` generates the eight-part LaTeX appendix. With ReportLab installed, `python -B figures.py` regenerates the ten vector graphics.

The proposed experiments distinguish source exposure from expert intervention. The 28 assignments in [cases.json](cases.json) are **artificial test data**. The scorer reports verification and signature rates on all assigned attempts. For each problem it contrasts average witness and checking support with search, then compares those differences across the two availability groups. With one artificial problem per group the uncertainty of that difference cannot be estimated. No model ran in this example.

Automated checks test the specified data and calculations. Historical interpretation, independence of evidence, proof completeness and scientific priority require separate review.
