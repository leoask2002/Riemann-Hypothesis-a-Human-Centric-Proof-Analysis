## Run the portable checker

Save the attached Python file and the two CSVs together. The first positional argument is the operation ledger and the second is the junction ledger. Replace the CSV filenames below with the names of the two downloaded files if necessary. Python 3.8 or later and its standard library suffice.

```bash
python check-v2.py operations-v2.csv junctions-v2.csv --negative-controls
```

A successful run prints JSON and exits with status 0. A rejected record produces a message beginning `FAIL` and exits with a nonzero status. The elementary replay checks all 63 operation IDs, all 34 junction IDs, permitted verdicts, nonempty summaries, explicit declaration numbers and pinned Lean URLs. The 58 original operations retain their individual frozen bins. The five additions have blank historical bins. Each roster is partitioned into original, added and combined counts by `derived`, `open` and `scope`. Counts are calculated from the supplied decisions.

## Compare the underlying evidence

The earlier pack provides the original `rh-methods.csv` and instructions for obtaining `rankings.sqlite` and `formal-proof-sources.zip`. All three flags are optional and can be combined. Supply local paths as needed. <mention url="[workspace reference]">Original executable replay pack</mention>

```bash
python check-v2.py operations-v2.csv junctions-v2.csv --crosswalk rh-methods.csv --database rankings.sqlite --archive formal-proof-sources.zip --negative-controls
```

The crosswalk comparison matches the individual 58 frozen producer/consumer pairs and bins. With the database supplied, the checker uses read-only queries to verify each directed edge and a shared export in its endpoints’ reachability masks. A frozen edge must occur in the proof body and decrease distance to an export. Supplying both files also requires the original edge mask to agree exactly. Source locations are checked against the producer’s file and starting line. In the output, mask 1 means type, 2 means proof body, and 3 means both. With the source ZIP, the checker verifies the original project revision in the archive receipt, checks each cited file against its internal SHA-256 manifest and confirms that every cited line exists. Without the archive, the revision check covers the URL strings in the operation ledger.

The negative controls alter copies held in memory. They replace R01 with R99 and, when the corresponding optional evidence is present, change the A01 declaration pair to a self-edge. The original files remain available for subsequent runs. The executable checks inventory and formal reference data. Judgments about historical passages and mathematical implications are recorded in the linked writeups and need mathematical review.

## Verified release run

The two version-two CSVs passed the full command above. All 58 frozen pairs matched their original crosswalk. All 63 pairs resolved to a directed compiled edge on a shared export route, including 61 proof-body-only edges and two both in the type and in the body. The receipt matched the specified revision, and all 59 distinct cited project files passed the hash and line checks. The controls rejected the changed R01 ID, the changed historical A01 pair and the missing compiled A01 edge.

| Inventory | Derived | Open | Scope |
| --- | ---: | ---: | ---: |
| Original 58 operations | 38 | 19 | 1 |
| Five added operations | 4 | 1 | 0 |
| All 63 operations | 42 | 20 | 1 |
| Original 27 junctions | 19 | 8 | 0 |
| Seven added junctions | 4 | 3 | 0 |
| All 34 junctions | 23 | 11 | 0 |

The frozen whole-operation counts are 34 with two or more earlier uses, 14 with one, and 10 with constituent precedents. The downloadable checker was retrieved from Notion and compared with the executed source. Its SHA-256 is `20d3b8508f9899c49b3eeebf70ead26c8a9c66a676600ae462a93ef5d56ba8d1`.
