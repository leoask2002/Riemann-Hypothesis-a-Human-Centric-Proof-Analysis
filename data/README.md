# Evidence in this snapshot

The historical cutoff is the original release on 20 November 2026. Data were exported for manuscript review on 30 November 2026. IDs are scoped to the source edition. Every table is UTF-8. The graph covers source-owned declarations with folded compiler helpers; external Lean and Mathlib declarations form a boundary.

| File | Unit and interpretation |
| --- | --- |
| operations.csv | One row per original A/G operation, later R addition, original-proof pilot B operation, or Sernau-edition comparison C. The original 58 have a populated whole-use bin (0, 1, 2+). A zero records earlier ingredients only. Blank means outside that historical denominator. |
| historical-evidence.csv | Evidence entries attached to operations, including partial comparisons. A URL is a candidate witness; interpret it using the locator, role and the parent verdict. Some B/C entries preserve several sources as one free-text entry. Blank dates require primary-version review. |
| junctions.csv | One recorded interface, linked operation IDs, the producer–consumer contract, source anchors, disposition and first missing implication. The two anchor links may require intervening declarations. |
| graph-summary.json / example-edges.csv | Original proof graph, five roots, reachable set, audit counters and the 56 distinct example pairs on the original 58 cards. Coverage of a formal path alone cannot settle historical scope. |
| cluster-agreement.csv | Shared population and adjusted Rand index for alternative partitions. The final full fit includes the diagnostic rows. Partitions were used to select passages for close reading. |
| review-snapshot.json | Input and public export checksums, cutoff, editions, metadata and claim status. |

The 78 operation rows in this snapshot include 66 earlier original-release records, three additional original pilot rows and nine rewrite comparisons. All three original pilot rows have a local composition checked at the stated inputs. In the publication refresh, seven rewrite comparisons have checked local arguments and two remain open at their stated scope. C05 and C09 acquired the revised dispositions after the review export. In the 66-row earlier register the split is 60 locally derived, five open and one corrected scope. For the 34 junctions it is 28 derived and six open. Five conditional deductions share the same upstream bound.

For the 58-row census, count distinct historical uses from the adjudicated bin, never from the number of URLs. Local derivability, historical precedence, author credit and documented influence answer different questions. The export includes selected public-facing fields from the working ledgers; a future archival release should add individual source-date verification, independent decisions, exact audit boundary, batch certificates and exceptions. Do not replace blank fields with zero.

The published reader tables can be rebuilt with `python scripts/export_atlas.py`. The recorded numeric declaration IDs resolve through declaration-anchors.csv to the pinned compiled graph. Composite source passages and dated bibliographic evidence are retained. The public_input_sha256 entries cover the distributed public edition. Earlier input_sha256 entries identify the original workspace receipts.
