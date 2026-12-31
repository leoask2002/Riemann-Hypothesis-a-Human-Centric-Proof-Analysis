# Historical evidence behind Edition 16

All 65 selected operations have an editorial match through 2019 when a constituent or a quantitative trade-off counts. **35 lack a comparable whole use in that pool.** The wider project has 197 selected candidates. The historical grade for each of the 34 compatibility checks still needs a separate review. No denominator is available for every substantive operation on the five paths.

## Reproduce the tables

Run from the repository root with Python 3.11 or later and assertions enabled. Choose a disposable output directory. The script replaces its four CSV files there.

```sh
python -B manuscript/whole-proof/history.py /tmp/rh-history
```

[The exporter](history.py) runs copies of [the Edition 16 calculations](../trace/extensions.py) and [the sensitivity tests](../trace/sensitivity.py) in a temporary directory. It checks the populations, historical grade distributions, two-placement totals, declaration line bounds and round trips of the UTF-8 CSV files. It reads the archived judgments. It does not fetch primary texts, decide authorship, inspect original Lean bytes or rerun the kernel.

| Table | Unit | How to read it |
|---|---|---|
| `history.csv` | 297 distinct identifiers | Filter by population before counting. The [catalogue](../v2/ideas/) has 255 entries and the [route](../v2/route/) has 100. Their 58 common IDs include the withdrawn G07 interpretation. Chapter spans locate the archived explanations. |
| `history-passages.csv` | 702 source records keyed by ID, pool and slot | Join on ID for the target and consumer. Filter by pool before counting. Some recorded works recur in multiple pools or serve multiple purposes. |
| `history-anchors.csv` | 224 route references | Join on ID and inspect left and right in position order. Each reference gives the declaration, start, cited line, pinned source and recorded file hash. Pinpoints are single lines. No end of a Lean proof is inferred. |
| `history-junctions.csv` | 34 compatibility checks | Read both card lists, contract, checked anchors, paths, first missing implication and failed comparison. JSON fields preserve groups of passages and distinguish forward from reverse paths. |

For 63 records the direct pair mask is 2 for a proof-body reference or 3 for a type and body reference. That count includes G07. For R06–R08 and the 34 checks, the left and right anchors can span several declarations. Read their joint requirement before assigning a consumer. Wider project entries record their documented role and any available target link. The 142 analysis, visualization, reading, learning and strategy entries have catalogue spans but no formal target in that register. Cluster IDs C01–C16 are separate from Sernau comparison IDs.

## Historical denominators

W denotes the whole operation in a comparable role. C denotes an identifiable constituent. T denotes a gain and a competing cost tied to the same parameter. U preserves a failed comparison. A blank grade has no judgment in that pool. The strongest eligible grade takes precedence, followed by earlier year and then lower slot. Counts of two refer to accepted placements. Every claim of independent derivation remains unverified.

| Pool on 65 operations | W | C only | T only | No W/C/T | No W |
|---|---:|---:|---:|---:|---:|
| Fixed through 2019 | 30 | 33 | 2 | 0 | 35 |
| Fixed across all recorded dates | 32 | 31 | 2 | 0 | 33 |
| With Alon and Shapira for G16 | 33 | 30 | 2 | 0 | 32 |
| Also with Fraser for G35 | 33 | 31 | 1 | 0 | 32 |
| Separate 2019 date sensitivity after 26 checks | 29 | 34 | 2 | 0 | 36 |

The fixed 122 placements include two U. Through 2019, 112 qualify, giving 47 operations with two broad matches and six with two W. **18 have only one broad match** across A07, A10, G12, G13, G18, G25, G27, G29, G32, G50 and R01–R08. With all recorded dates, 55 have two broad and eight have two W. The two constituent repairs bring paired broad coverage to 57 of the original 57 substantive operations in the separate repair test. At most 41 of those pairs can be selected without reusing a source address across operations. Distinct intellectual lineages need their own evidence.

For a concrete check, filter for G31. The two T passages are Cantor and Straus and Voutier, both in the determinant tradition. Preserve the 1982 article, its 1983 correction and the later deposit link separately. The decoding comparison is a route example. None supplies the uniform period, divisibility and signed height estimates on the changing theta chain. The operation remains open alongside G08, G13, G14 and G17.

## What the passage pools preserve

| Pool | Records | Use |
|---|---:|---|
| fixed | 122 | 114 placements on the original 57 substantive operations and eight selections for R01–R08. Use `selected_2019` for the primary display. |
| date-check | 26 | Alternative date evidence for the 26 lost rows when both weak date groups are excluded. These records may repeat the same work. |
| withdrawn | 2 | G07's rejected large-image comparisons. The wrapper forwards a supplied row. See R05 for residual matrix span. |
| wider-selected | 197 | One candidate per wider entry, 98 W and 99 C. Dates and exact historical versions often need research. |
| catalogue | 313 | The other 197 wider slots and both catalogue slots for the 58 original labels. Together with the selected wider entries these recover 510 slots. |
| route-example | 12 | Examples attached to six open checks, five open operations and the former G07 interpretation. Their original labels are retained separately. |
| R-guide | 10 | Unselected references from the eight additions. A grouped explanation gives no separate grade for a particular reference. |
| v1-worked | 13 | The earlier worked comparisons except G16-AS. |
| augmentation | 2 | G16-AS and the Fraser comparison for G35. |
| repair | 2 | G18 and G50 alternatives. The unsuccessful passages remain in the fixed pool. |
| human-lead | 3 | Edition 16 p. 55 alternatives for H02, H13 and H15. The selected candidates use one AI-assisted exposition. |

Dates carry the precision of the source records. An identifier month can date an initial deposit while a linked theorem number refers to a later version. Check the actual passage in the dated edition. Excluding the 27 bibliography-only placements leaves 58 matched operations by 2019. Excluding the 34 lacking a written rationale alone leaves 52. Excluding both leaves 39. The separate 26 checks restore broad coverage. None establishes independent priority. The [assessment](../assessment/README.md) records further version and negative tests.

## Compatibility and omissions

The [backwards audit](../../backwards-audit/junctions.csv) and [route register](../v2/route/rows.json) agree on 28 local derivations and six open checks. Only the six open checks have an explicit historical example field in the route register. The other 28 need candidate collection or extraction from underlying discussions. All 34 need a historical decision for the assembled inference.

The card sets differ for J09, J12, J14, J16, J18, J20, J-Aζ, J-native, J-Eis and J-toric. J-local and J-frame differ only in order. For J20 the route retains G28 as a teaching example. The backwards audit links G30, G31, G29 and R02. These discrepancies call for review at the consumer. They do not imply ten missing proof steps. G07, R01 and the separate B01–B03 pilot show why a fresh inventory can change the units. This export preserves the 297-ID union and leaves pilot and rewrite populations outside it.
