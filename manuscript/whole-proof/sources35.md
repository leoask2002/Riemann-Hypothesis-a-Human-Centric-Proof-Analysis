# Do two applications establish two independent derivations?

**No independent pair is certified.** The [crosswalk](receipts/whole35.csv) connects all 194 recorded whole applications to their target and prior assessment. The [pair register](receipts/pairs35.csv) has 37 comparisons for 35 rows. Three applications at 143684 give three unordered comparisons, with only two slots credited. The [relation notes](relations35.csv) identify what would have to be checked to distinguish a shared source from a separate derivation. Distinct URLs, dates, programming languages or last editors cannot decide this.

## What we can verify now

- **G17.** The [new application](field35.md) uses a Garcia–Stichtenoth tower for a rank construction. The earlier multiplication argument uses a different family. A coauthor of the latter is [thanked for discussions](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L2199). That is evidence of contact. It does not identify a transmitted proof step.
- **D54.** The [knapsack tutorial](https://github.com/jump-dev/JuMP.jl/blob/b4f0874c7c229fb32596b95f9f1b4e6ed9260b7a/docs/src/tutorials/linear/multi_objective_knapsack.jl#L59-L63) and [assignment tutorial](https://github.com/jump-dev/JuMP.jl/blob/4920821ddff308a39b5dda5c5c5edd9adf66d012/docs/src/tutorials/linear/multi_objective_examples.jl#L46-L51) both credit xgandibleux. The second names Ehrgott, Example 9.38. Two examples cannot by themselves establish separate authorship.
- **D41 and D51.** Each pair solves the same posed problem, HDU 3333 and ABC226 C respectively. The first pair uses two query orderings. Whether either pair read a shared editorial is unknown. V03 has a common elementary exercise with no identified common contest.
- **355979.** The [formalization](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/AlgebraicGeometry/ValuativeCriterion.lean#L114-L139) bears Stacks tag 01KE. The [other application](https://github.com/stacks/stacks-project/blob/b2a696dee36ce361fd0b251be1130f7079253c2c/pione.tex#L3841-L3861) uses domination for a specialization map. An explicit link to the project falls short of identifying the two derivations.
- **1361221.** The [reciprocity notes](arith35.md) use a definition requiring norm coprimality under a prime-avoidance hypothesis. The implication is necessary but implicit. A reader requiring its proof in place should withhold this second use.

## What goes missing if a source is set aside?

[The source calculation](sources35.py) groups ordinary links by destination before the fragment. It coalesces arXiv abstract and PDF version links by identifier, and GitHub revisions by repository and file path. A DOI and a different URL for the same work can still be separate. An edited file may contain several distinct works. This is a reproducible grouping of links, with no claim that it identifies all intellectual sources. An additional test collapses each GitHub repository to one unit, including archives of unrelated articles. Treat that as loss of access to a collection.

| Population | Rows with a whole use | Whole records | Resources | Minimum to reopen for one per covered row | Maximum rows with a different resource for each |
|---|---:|---:|---:|---:|---:|
| Operations | 34 | 49 | 43 | 29 | 33 |
| Checks | 2 | 3 | 2 | 1 | 2 |
| Wider methods | 111 | 121 | 113 | 103 | 105 |
| Local candidates | 11 | 21 | 20 | 10 | 11 |

Each line runs separately. Among operations, [Du and Yang](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) are the sole whole resource for both G20 and G23. Setting them aside increases first gaps from 31 to 33. Reuse of the same paper on two operations can be valid. It increases the cost of a failed source check. In the checks, Murata covers J24 and J26. Eberl also covers J26. For the local records, Pham and coauthors have different applications at 143683 and 240286.

Across the tables, a reviewer encounters 176 resources. To revisit one whole application per covered identifier takes at least 141 and can be done with 141. The [sensitivity table](receipts/sensitivity35.csv) also gives maxima with one and two requested slots per covered identifier. Those pooled numbers describe a reading schedule. They never serve as a denominator for mathematics.

**Verification.** For the minimum, take each forced singleton and discard every row it covers. If remaining sets are disjoint take one from each. Otherwise choose a remaining row and branch over every member, each time discarding every row containing it. Every cover takes at least one such member, so induction proves optimality. For maximum coverage without reuse, augment a matching between slots and resources. From unmatched left slots follow adjacency to the right and matched edges back. If a reachable right vertex were free the alternating path would augment. The unreached slots and reached resources cover every edge, and the code checks equality of the cover size and the displayed matching size. These conclusions concern only recorded W links.

## Dates and the wider inventory

Of 121 wider whole records, 94 lack a date in the source date field. **48 have recoverable leads** consisting of 28 years in the citation, 16 initial arXiv months, two dates from a different application of the same resource and two post URLs. The other 46 remain unresolved in this pass. The separate year in the title of PRISMA 2020 was deliberately excluded. Publication version, date of the applied passage and evidence of human derivation still need checking. The Crossref request for D07 returned HTTP 403. No automatic date was accepted from that lookup.

The 98 earlier wider records without a separate consumer field point to the target discussion in the catalogue. Some describe a study method or an experimental comparison with no Lean consumer. Each still needs a specific project application or an explicit reason the field is inapplicable. For the original catalogue and its separate 17 ungraded alternatives see [the earlier allocation](guide32.md). The source crosswalk follows selected whole applications only.

[The withholding tests](receipts/holds35.csv) are counterfactual. Requiring a nonblank date field alone leaves 177/190 wider gaps. Permitting date leads leaves 130/189. Neither test authenticates a date. A separate test withholds the [disputed source](analytic-checks.md), the AI-assisted H02 and H13 illustrations, and the second uses at G17, D41, D51, D54 and 1361221. It gives 32/52 operation gaps, 32/33 check gaps, 88/190 wider gaps and 24/27 local gaps. These are selected concerns. Passing this filter confers no independent derivation credit.

## Repeating the audit on another proof

Start with a dated release and its endpoints. Save the source passage, consumer, quantifiers and restrictions before searching by name or mathematical role. Separate a proof's author, expositor, formalizer, model and editor. Save the first dated occurrence of the exact use, the supplying lemma and the version-specific failure tests. Compare those dates with the preserved discovery record. For a second application, inspect attribution at the step, bibliography, earlier drafts, shared tasks and project history. Record evidence for a link and the exact remaining uncertainty. An absent citation does not prove independence. Preserve an explicit unknown for any inaccessible prompt, later oral account or omitted version. This procedure can be tried on a different proof without transferring any RH evidence to it.
