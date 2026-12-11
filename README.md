# A human-centric analysis of the Alpöge–Claude proof of the Riemann hypothesis

**Which methods have precedents?** The [passage audit and executable comparisons](manuscript/trace/) distinguish 57 substantive operations from one forwarded input, G07. All 57 have an earlier comparison if indirect uses count. Of these, 29 have a whole use, 26 a constituent at best and two a quantitative trade-off alone. After two repairs all 57 have two comparisons. Five local operations and six overlapping connections remain open in the independent derivation. The [original study](manuscript/v2/) and its [58-row historical matrix](manuscript/v2/report/matrix.md) preserve the earlier judgments for replication.

**Companion to the paper.** Leonidas Askianakis, *Tracing earlier techniques in the Alpöge–Claude proof of the Riemann hypothesis*. The first manuscript version examines 58 selected proof steps. Its earlier and later coding rules produce 44 and 48 affirmative comparisons on the same entries. The supplement gives the paired counts, the 14 worked source comparisons, and the commands to reproduce them. [Manuscript v1 companion](manuscript/v1/) · [Exact atlas revision cited in the paper](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/tree/5368c189c53ad0b3e8dde49133a58ae754a31fa1)

How can a mathematician follow one fixed Dirichlet character through **17,374,215 lines of Lean** while the arithmetic objects used to study it keep changing? We used dependency graphs and statistical clustering to choose passages to read together, then traced what each passage proves and where its conclusion is used. The result is a reading map that connects a mathematical idea to its Lean statement, the step that needs it, and its history. [Follow the fixed character through the proof](manuscript/reading-map.md)

**The original card classification, now superseded by [passage-level judgments](manuscript/trace/), recorded 48 of 58 entries with a comparable whole use and ten with constituents.** The inventory makes mathematical reuse visible at the level of a particular inference. It also gives credit for choices made in this proof. Alpöge attributes the proposed length of the chain of theta lifts to Claude. [Historical evidence](data/historical-evidence.csv) · [Matching criteria](methods/protocol.md) · [Alpöge’s account, p. 1](https://alpo.ge/remark.pdf)

## How data science helps a reader

- **Find the relevant part of the proof.** Starting at the five published conclusions and tracing dependencies backwards reaches 807,003 declarations. A reader can start at a conclusion and follow the premises that support it. [Graph scope](backwards-audit/scope.md) · [Five precise statements](manuscript/reading-map.md#read-the-five-conclusions-without-changing-their-hypotheses)
- **Find passages worth reading together.** In a separate release-wide analysis, 798,081 theorems and lemmas had usable proof-dependency profiles. We clustered them by the premises they use and the later results that use them, compared alternative partitions, and identified overlapping families. These comparisons suggest which distant passages may perform the same job. [Clustering methods and results](RESEARCH.md#how-the-analysis-was-made)
- **Test the proposed connection.** A bound somewhere on an interval and a bound throughout that interval can both look like “window” arguments. Only the latter rules out a sufficiently large positive excursion anywhere in the window. Reading the quantifiers explains the difference and gives a criterion for judging a historical match. [Worked comparison with the earlier literature](manuscript/reading-map.md#a-window-a-reader-can-test)

On the same 798,081 declarations, the reference grouping agreed more closely with the Ward partition (adjusted Rand index 0.841) than with the partition that gave extra weight to frequently used results (0.664). This sensitivity check helps readers choose which groupings to inspect. [Underlying scores](data/cluster-agreement.csv)

![Agreement between alternative partitions, with the number of declarations compared](figures/cluster-agreement.png)

## Read and check the argument

The [three small Lean proofs](lean/ReadingExamples.lean) isolate the logic of the window and the common auxiliary object. The [59-page illustrated companion](manuscript/prime-sum-windows-reader.pdf) develops the mathematics in the earlier fifth-edition exposition.

- **Find a technique.** Open the [offline atlas](figures/atlas.html) locally. Each operation points to the junctions that use it and the cited mathematical passages. The tables contain [78 edition-labeled operations](data/operations.csv), [34 junctions](data/junctions.csv), and [133 evidence entries](data/historical-evidence.csv), including grouped notes. [Data dictionary](data/README.md)
- **Follow the formal proof.** The [original release](lean/original) is the subject of the 58-operation inventory. [Sernau’s readable and compact rewrites](lean/shorter-editions) supply the later comparison. Both repositories are pinned submodules. Clone this repository and run `git submodule update --init --depth 1` to populate them. GitHub’s source ZIP omits submodule contents. [Editions and community guides](RESEARCH.md#companion-projects-and-how-to-read-them) · [Lean versions](lean/README.md)
- **Reproduce the analysis.** With Python 3.11 or newer, run `python scripts/verify.py` from the root. It checks the public ledgers, atlas, frozen clustering inputs, 807,003 declaration records and five published axiom lists offline. [Full replication instructions](REPRODUCING.md)
- **Audit the interpretation.** Read the [source-first backwards audit](backwards-audit/results.md), its [junction review](backwards-audit/junction-review.md), or the [research index](RESEARCH.md) for the earlier reconstructions, clustering models, counterexamples, field maps and proof-comprehension studies.

## Apply the method to another large proof

Start with a versioned proof and its target statements. Build the dependency graph, compare candidate groupings, and give each mathematical operation a record linking premises, conclusion, source lines and earlier uses. The outputs are a reader’s map and an evidence table another mathematician can check. The protocol identifies which inputs and modeling choices to replace for a new corpus. [Reusable study protocol](methods/protocol.md#applying-the-protocol-to-another-proof) · [Reproduce the RH case](REPRODUCING.md)

[Citing and credit](CITING.md) · [Research index](RESEARCH.md) · [Reporting a correction](CONTRIBUTING.md)
