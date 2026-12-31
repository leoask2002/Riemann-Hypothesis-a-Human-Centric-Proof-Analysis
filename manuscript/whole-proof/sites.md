# From proof references to historical comparisons

**The full-path thesis remains conjectural.** Three questions have different answers. Does the reference occur in the proof? What part of it does the recipient actually use? Did an earlier author perform that inference under comparable conditions? One cannot answer the third by counting the first.

For the sharpest change in what must be reconstructed, start with [G31 forwards](g31-global.md), [backwards](g31-back.md) and the [one-cutoff test](g31-cutoff.md). For the distinction between an occurrence, a method and a use of that method, see [56 finite reordering identities](finite.md). For a concrete branch that survives the argument checks see [Hausdorffness in the height proof](adele-site.md).

## Auditing the five paths

Use RH revision 40e56bab026552e089d7afcfeff08d2defb9c005 of 20 November 2026 and the [earlier traversal and source map](reproduce.md). This review uses the pinned Lean files and Shore's published v0.2.1 reference tables. The original kernel export was inaccessible during this check. There is no second build of the whole project here.

| Screen on the union of the five paths | Count |
|---|---:|
| Named project theorems reached, including 86 without an older ID | 651,774 |
| Of these, common to all five | 651,756 |
| Distinct direct proof references to theorems, including imports | 16,134,262 |
| Of these, to named project theorems | 1,426,636 |
| Pairs with a candidate source position | 1,987,377 |
| Pairs with a source position unique by full name or suffix in the export | 1,474,618 |
| Consumers with at least two distinct direct theorem inputs | 576,028 |
| Consumers with at least two uniquely located inputs | 274,446 |
| Consumers with at least two such project inputs | 105,717 |
| Consumers with every direct theorem input located uniquely, at least one input | 53,943 |
| Of these, with two or more | 552 |

The [screen](proof-sites.py) includes only value references. Project sources and project theorem inputs must be their own owners. Imported theorem entries are retained, including internal names. Definitions, generated project helpers, types, tactic execution, repeated uses and implicit arguments require other tests. A declaration may have a large mathematical proof with no direct named theorem inputs.

We check source bytes against the earlier file hashes, find a top-level assignment in the recorded command span and search for the first term and names after selected proof markers, including exact, apply and the first entry of a rewrite. Of 651,774 subjects, 629,315 are scanned. The other first-stop counts are 3,743 other commands, 11,595 without named inputs, 1,274 unsupported texts, 5,591 assignment exclusions and 256 command exclusions. Across all categories 12,146 have no named inputs. The [results by export, origin and marker](receipts/sites.json) overlap across exports.

The token must resolve to a single direct theorem input by full name or component suffix. The [stricter test](site-review.py) demands uniqueness among **all 1,484,733 exported constants**. Of 2,384,833 written positions, 1,780,874 pass that test. Source locations can repeat for the same pair. The strict rule does not resolve lexical shadowing or prove that Lean elaborated this particular token into that constant. The direct reference is independently present somewhere in the body.

In the [earlier 3,390 application expressions](composition-audit.md), the head is detected 3,389 times and passes the strict test 3,248 times. The missed head at 237461 has an if in the statement outside protected delimiters. The screen stops there. Of the 552 fully located multi-input declarations, [535](receipts/multi-sites.csv) were pending. These are candidates to read for composition. A pair of references alone does not identify what is composed.

## What disappears under the argument test?

The [previous filter](composition-audit.md) corroborated written trees by the distinct names and tree size, without separately decoding kernel trees. We now compare all 9,377 explicit child-to-parent arguments against Shore's two removable-binder analyses. The [slot test](slots.py) matches written positions to the published binder positions and checks the ancestors of each argument. This is a diagnostic. Implicit parameters, proof irrelevance and alternative derivations preclude reading it as a test of mathematical necessity.

| Criterion | Positions flagged | Callers | Flat to head only | Nested to flat | Still nested |
|---|---:|---:|---:|---:|---:|
| Removable binders | 177 | 149 | 45 | 3 | 250 |
| After eliminating dead lets | 178 | 150 | 46 | 3 | 250 |

The [caller and parent spans](receipts/pruned.csv) record all flags. No argument is flagged solely by an ancestor here. The extra flag at 533533 forwards hJ to htCochar_of. Direct omission would be a misdescription of that text.

Eleven positions in eight nested applications are flagged by both analyses. At 3595, 503036, 539807, 544014 and 684239 the called proofs introduce anonymous binders in the relevant position, including the fifth argument of tTr_pf. At 687313 both the generating-function input to elementary_relation_of_generating and the padding input to cauchy_local_of_cauchy go to anonymous positions. An underscore by itself is not a dependency proof. We checked it against the binder reports.

At **542924 and 655523** the called proofs actually start with a function ignoring two proofs. Each constructs the split from five arguments. The fifth uses secLaw_of applied to secUnf_of applied to absConv. The third argument is the same absConv. This repetition excludes the construction from the earlier distinct-name grammar. The two printed premises should not be charged to this application merely because a caller supplied them. The replacement composition must be audited in its own right.

A positive control is [61281 → 544078](adele-site.md). Hausdorffness of two factors yields Hausdorffness of the adelic product. The consumer obtains a closed Siegel subgroup from continuous equations. Compactness of another subgroup is supplied separately. Two human uses, in 2018 and 2023, cover the binary rule. Neither gives the whole height argument.

## Reconciliation with the earlier register

The archived 8,197,645 pairs include many different roles. We grant a new role only for corroborated old membership. The complete old edge file was unavailable. A strict marker plus the archived nearest consumer adds 238,068. No blanket credit is given to 82,332 ambiguous suffixes or 351,660 unconfirmed pairs. The [finite family](finite.md) independently supports 34 more, including 26 of those ambiguous pairs. The [reconciliation](site-totals.py) tests each against the previous credits, checks pair uniqueness and emits the identifiers.

| Structural queue | Previously pending | Newly scoped | Remaining |
|---|---:|---:|---:|
| Declarations in the original 803,528 unassigned rows | 757,979 | 10,988 with all direct theorem inputs located and 28 further finite identities | **746,963** |
| Archived pairs | 8,138,656 | 238,068 and 34 | **7,900,554** |

[Totals](receipts/final.json) are 56,565 scoped out of the original 803,528 and 297,091 of 8,197,645 pairs. These are structural dispositions of differing depth. No extra subtraction is made for a case note or a historical comparison. The earlier 3,475 declaration links include anchors and require their own quality review.

## What must still be shown

[Every recorded value route](receipts/route-sites.csv) is cross-referenced, including 86 operation pairs, 45 compatibility pairs and the G07 forwarding pair. Among the operation legs, 64 pass the strict marker rule, seven have only local uniqueness, 63 have no marker and 27 lie outside this theorem screen. Among compatibility legs the figures are 89, five, 77 and four, with five additional records having no edge to test. These are leg counts. They do not change the denominator of 34 checks.

* **G31 and J20.** The local minor affects the choice of weights on the live branch. The global estimate uses verified lattice inclusions and an index, with period, slope and height data at the same selected point. We can drop the blanket demand for every Smith order of every product. Equal indices do not imply inclusion. Reusing the original frame witnesses removes a logarithmic word-count charge. The [cutoff criterion](g31-cutoff.md) optimizes the numerical choice within that frame. The scalar conclusion alone does not recover those witnesses. The [2017 comparison and 2025 controls](global-history.md) leave the uniform signed comparison on the actual moving family open.
* **G08, G13, G14 and G17.** The first three have no marker at the anchor pair, although the direct references are present. The G08 supplier is the third name in the nested expression. G17 has a strict marker. The outstanding tests are signed length for the preselected dyadic pair, simultaneous trace nonvanishing and valuation control with the marked arithmetic data, complementary characters on the same growing pages, and joint estimates on the required late windows of one host.
* **J09, J12, J14, J16 and J18.** The [connection register](priority.md) retains the same endpoint, quantifier order, weighted obstruction, shared host and common grid requirements. Along with J20 these leave 28/34 locally reconstructed. All 34 combined historical comparisons still require uniform adjudication.
* **Wider methods.** [All 197](receipts/wider-targets.csv) have been checked for an existing Lean locator. Twenty locators belong to 17 IDs. Twelve IDs occur on all five paths. C01, C02, C05, C11 and G28 are outside them. Of 180 without a pinned Lean target, 142 are project entries, 20 alternatives and 18 discovery steps. Their own documentary sources are needed. See [41 positions](receipts/wider-sites.csv), [11 direct references](receipts/wider-chains.csv) and [three source readings](wider-applications.md). C04 retains a whole application, C07 a constituent. Kedlaya's December 2020 finite additive cohomology application gives C16 a proposed whole comparison at that scope. This would change 98 whole and 99 constituent to 99 and 98 in a separate all-dates assessment. It cannot change a through-2019 pool. The other 194 have not had this follow-up, and the broader grades remain provisional.

The [eight additional comparisons and controls](applied-uses.csv) and [finite order comparisons](receipts/finite-matches.csv) are separate from Edition 16. For the 65 selected operations there are zero without a broad placement, 35 without a comparable whole use through 2019 and 33 without one across the fixed dates. [Supplementary searches](second.md) propose a second broad placement for all 65 and two whole applications for 11, without establishing independent derivation. Five local reconstructions remain open. No total of substantive operations or compositions for the entire proof is yet established. An independent inventory must also cover the rejected and unexamined forms, definitions, shared auxiliaries, simplifications and their source lineage. An earlier application establishes precedent. Demonstrating how a person or a model found a step also requires dated discovery records.

## Reproduction

Complete [the base setup](reproduce.md) and [the previous application run](composition-audit.md) in the same shell. Keep assertions enabled. Use a clean output directory.

~~~sh
set -eu
audit="$work/sites"
for f in proof-sites site-review slots register-sites finite-sites finite-history site-totals site-check
do
  python -B "$p/$f.py" "$work" "$out" "$new" "$audit" "$work/lean/src"
done
python -B "$p/applied-pins.py" "$work/lean" "$work/applied-sources"
python -B "$p/g31-back.py"
python -B "$p/g31-controls.py"
~~~

Two runs agreed byte for byte on 23 CSV and JSON outputs. Seven Parquet files agreed under EXCEPT ALL in both directions. Use subjects.parquet to link export IDs to source declarations, direct.parquet for references, written.csv and unique.csv for positions, site-pairs.parquet for membership, final-queue.parquet for remaining declarations and pair-credits.parquet for the disjoint pair credits. The [receipt check](site-check.py) also checks the product references and all 11 flagged nested slots. The [pin check](receipts/applied-pins.csv) covers 247 note and range pairs, 238 distinct URLs and 117 file digests. It checks bytes, not authorship or interpretation. The two G31 scripts test arithmetic, counterexamples and small instances of the written deductions. Neither those tests nor the model readings constitute independent human replication.
