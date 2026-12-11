# The 255-entry evidence catalogue

Each entry identifies a question or operation, describes two earlier uses or components, links the sources and explains the limit of the comparison. Read the two source descriptions before using their heading as evidence. A heading records an assessment of the idea as a whole. The two examples may have different strengths.

**The census is of the project.** Fifty-eight entries describe methods on the released route. The other 197 include discovery proposals, one teaching model, representatives of fitted clusters, alternative approaches, analysis and reading aids. Many methods recur. The 255 entries cannot be interpreted as 255 separate inferences required by a proof of RH.

## Reading order

| Family | Records | Comparable use | Components | Chapters |
| --- | ---: | ---: | ---: | --- |
| Analytic windows and reflection | 26 | 25 | 1 | [A01–A11](chapters/A01-A11.md) · [A12–A22](chapters/A12-A22.md) · [A23–A26](chapters/A23-A26.md) |
| Arithmetic, geometry and discovery | 51 | 37 | 14 | [G01–G12](chapters/G01-G12.md) · [G13–G23](chapters/G13-G23.md) · [G24–G35](chapters/G24-G35.md) · [G36–G47](chapters/G36-G47.md) · [G48–G51](chapters/G48-G51.md) |
| Cluster representatives | 16 | 15 | 1 | [C01–C12](chapters/C01-C12.md) · [C13–C16](chapters/C13-C16.md) |
| Alternative approaches | 20 | 12 | 8 | [M01–M16](chapters/M01-M16.md) · [M17–M20](chapters/M17-M20.md) |
| Proof analytics | 55 | 32 | 23 | [D01–D29](chapters/D01-D29.md) · [D30–D55](chapters/D30-D55.md) |
| Visual methods | 23 | 18 | 5 | [V01–V23](chapters/V01-V23.md) |
| Reading practice | 15 | 14 | 1 | [H01–H15](chapters/H01-H15.md) |
| Learning studies | 39 | 35 | 4 | [L01–L32](chapters/L01-L32.md) · [L33–L39](chapters/L33-L39.md) |
| Strategy and evaluation | 10 | 6 | 4 | [S01–S10](chapters/S01-S10.md) |
| **All records** | **255** | **194** | **61** | **510 paired slots** |

## Which counts answer which question?

- **Link coverage.** All 255 entries have two distinct URLs within the pair. The 510 slots contain 365 distinct literal URL strings across the catalogue. Different URLs can refer to the same work, edition or tradition. This measure does not count independent proofs.
- **Historical similarity.** A comparable use means a source already performed the operation for a comparable purpose. A component verdict means that one or more ingredients have an earlier application while the precise connection is unestablished under that inventory judgment. The December 10 readback has 194 comparable and 61 component records. The older 193/62 total predates the A21 revision.
- **The 77 analytic, arithmetic and discovery records.** There are 62 comparable uses and 15 component records. The route comprises A01–A21, G01–G27, G29–G35 and G49–G51. The remaining 19 are A22–A26 and G36–G48 from the discovery narrative, plus the off-route G28 teaching example.
- **The 58 on-route methods.** The inventory itself has 49 comparable and 9 component records. The nine are A07, G01, G10, G12, G14, G17, G21, G22 and G31. Later targeted reviews record additional applications and use a different test for indirect precedents. This export preserves the live inventory labels, including G22 where a later published comparison is recorded separately. Avoid replacing the inventory judgments with a count from the later register.
- **Credit.** Within the 58, the inventory explicitly credits G16, G19 and G30. Five have a related mention, 49 have no citation located in the text checked, and one has unverified attribution. A missing citation cannot establish absence of influence. A historical comparator cannot by itself establish that the author used it.
- **Mathematical verification.** A source comparison alone validates no implication on the target inputs. Check the hypotheses, quantifier order, identity of data, expected output and constants in the route and junction registers. In particular, an analytic estimate and a geometric estimate on two independently selected fields cannot simply be joined.

## Source and version notes

This is a normalized export of the Precedent scoreboard and its 255 individual evidence pages as read on 10 December 2026, Pacific time. The original November 24 map used 364 literal URLs. At C02 the second Stacks link was replaced by Cox, Little and Schenck, Proposition 6.2.7. At A21 the live source fields and the dated follow-up give Reck and Bhowmik et al. in place of two earlier comparisons remaining in the page body. The December readback after these changes has 365 distinct URL strings. The [A21 entry](chapters/A12-A22.md) records that the Goldbach application is conditional. The [G22 entry](chapters/G13-G23.md) separates its original comparison from the later common-scalar argument.

All route IDs and titles were joined by exact equality to the 58-row archived manuscript operation table. Each route entry retains two numeric endpoint IDs and the supporting statement locations from that table. The 58 pairs have 56 distinct endpoint pairs. A18/A19 share one pair and G11/G12 share another. A route example can span intervening declarations. The C01–C16 identifiers here designate fitted cluster representatives and belong to a different namespace from any C identifier used for edition comparisons.

Each route source slot carries a date and its evidentiary basis in the data. A bibliography year or a month derived from an arXiv identifier is weaker than a dated first-version inspection. Citation labels preserve the precision available, from theorem, section or page locators to named constructions or whole works. A work-level label does not establish an exact theorem number or a verified publication date. The source links and author-credit judgments are evidence to inspect, not a claim that every text or URL was independently recertified in this export.

## Audit and reproduce

The [catalogue](catalogue.json) is the normalized input. Its fields give each item's ID, family, scope, project role, two source objects with locators, URLs and comparisons, earlier operation, verdict, limitation, attribution and any additional source or qualifications. The [file inventory](files.json) contains original path, physical line count and SHA-256 for the 124 files reached by 176 distinct pinned Lean URLs. The extraction checked every path and line against the original source census for [revision 40e56ba](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005).

From this directory use Python 3.9 or newer. There are no third-party dependencies.

```sh
python build.py --check
python build.py
python build.py --check --operations ../../../data/operations.csv
```

The first command checks the roster, paired URLs, verdict distribution, date fields on the route, target anchor bounds and exact generated chapter text. The second regenerates the chapters. The third compares the names and endpoint URLs against the repository operation table. For stronger checks supply the original census or an extracted copy of the source, using the original bytes without line-ending conversion.

```sh
python build.py --check --census /path/to/analysis/source_audit/files.tsv
python build.py --check --lean-root /path/to/lean
```

The census option checks the complete census digest and re-extracts all 124 rows. The source option compares the SHA-256 of each of those files with the recorded value. Neither option obtains data from the network. Neither tests the meaning of a historical argument, replays the Lean kernel, or proves the missing estimates.

To check the cited source bytes directly from the [14 original archive parts](https://github.com/tamnd/riemann-lean/blob/af705e0d9a5904326eb0693310e36d9484df7f8f/manifests/parts.sha256), run `python check_archive.py /path/to/parts`. The directory must contain `lean.tar.gz.part01` through `lean.tar.gz.part14`. The script verifies the joined archive digest, streams the tar members without extracting files, checks every cited file digest and physical line count, and prints a digest of the sorted table of source spans. Allow enough memory for the 239 MB compressed archive and Python’s tar metadata.
