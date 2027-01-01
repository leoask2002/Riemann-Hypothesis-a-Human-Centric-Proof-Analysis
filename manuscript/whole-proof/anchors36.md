# Where the wider applications are used

[The new index](receipts/anchors36.csv) covers exactly the 98 wider selections whose consumer field was empty in [the previous ledger](receipts/whole35.csv). The project already documented **20 target and consumer pairs**. That leaves 78 without a pair in those two tables. Each row keeps the previous slot and source, links the catalogue section and example line, and separates the downstream consumer from a nearby declaration or teaching example. Join on ID and slot to retain the original comparison.

| Evidence in the project | Selections | What the reader can check |
|---|---:|---|
| Project pair | 20 | Target and consumer lines for 19 implementations and D20, a worked counterexample |
| Structural only | 9 | Ten target spans with nearest named uses in all five proof paths |
| Outside five | 3 | Four spans for C01, C02 and C11 without a nearest consumer in these paths |
| Unlocated | 66 | 54 project designs, six discovery references and six alternatives |

[Both](early-methods.csv) [method tables](later-methods.csv) together describe 55 IDs. For the 20 selected here the script recomputes the full file and line SHA-256 digests for all 40 spans against the [method receipt](receipts/method-spans.csv) at revision `b06ff6a84ac0d7c5124739227238281e86ac42fe`. D55 has no located consumer and falls outside these selections.

[The wider target table](receipts/wider-targets.csv) has 200 records for 197 IDs. C09, C10 and C11 each have two spans. Across all grades the 20 Lean spans cover 17 IDs, with 14 spans on 12 IDs in all five paths and six spans on five IDs outside. Among the 98 selections C10 and C11 retain both spans in order. A nearest named use shows graph proximity. Establishing the same inference still requires inspecting the actual call and hypotheses.

## Which of the nearest declarations use the result?

[Rechecking the graph and the proof text](receipts/uses36.csv) locates 13 value edges and one type edge for the 14 in-scope spans. The [replay](uses36.py) checks both endpoints and all five path masks. At C03 the first use forwards closure of upper unitriangular matrices. The following cell decomposition applies it after conjugation. At C10 the type of the degree theorem is the proposition being proved. Another declaration merely packages a result. In the separate proof of `sizesSup` the place count identifies the size of the indexing set with the CM half-degree and its positivity supplies a nonempty finite index. Both downstream calls are checked as value edges.

This gives addresses for nine further selections with empty consumer fields, including both spans of C10. [The updated register](receipts/whole36.csv) now lists 20 project pairs and nine Lean placements, leaving **69** blank consumer fields. The 69 comprise three outside the paths and 66 without a located use. A supplied address is only one part of a comparison. For instance, the use of coset invariance at C15 establishes smoothness. The historical comparison concerns Hecke multiplication.

## What a design link establishes

The index includes **50 contextual locations** among the 66 unlocated selections. H01–H14 follow the reviewed order of the mathematical practices in the third edition. For 25 learning examples and two study designs the selected URL matches a study entry after percent decoding. L22 and S04 share an entry, giving 26 study entries for 27 selections. Both crosswalks have fixed digests. The index links their precise rows and the corresponding section in the reading guide, preserving its implementation or caution label. The guide alone cannot establish that a study was run or an effect measured.

Nine visual examples link a diagram definition, a reader link or an interface check. The remaining 16 selections comprise S01, S07 and S10 without a study URL match, V23 without a separate located use, and 12 external accounts or alternatives. For those 12 the target field retains the original reference. Their consumer remains unresolved.

Run `python -B anchors36.py "$out"` from this directory. The sole output file is `anchors36.csv`. This recovers addresses from existing work. This step leaves the [older grades](wider-audit.md) intact. The separate historical additions appear in [the review](guide36.md).
