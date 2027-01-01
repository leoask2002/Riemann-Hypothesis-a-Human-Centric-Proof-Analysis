# Replaying Review 26

Start in `manuscript/whole-proof` with Python 3.11 or later, assertions enabled, a C++17 compiler, several GB of free memory and space for the graph files. Use the [earlier setup](address-replay.md) for NumPy, SciPy, pandas and DuckDB 1.4.4. Set the following shell variables before running the commands.

| Variable | Input |
|---|---|
| lean | Lean project source at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | Directory with the two [Shore v0.2.1 exports](paths.py) and the historical cache in applied |
| index | Directory containing [pairs.csv](receipts/address-digest.csv) from Review 22 |
| z | Directory containing [arcs.csv and distances.csv](receipts/nesting-digest.csv) from [Review 25](nesting-replay.md) |

The review ZIP puts the last three CSV files in its root, so `index` and `z` can point to the same directory. Generate them with the earlier instructions when working from GitHub alone. The source cache uses the SHA-256 of the raw file URL as filename. The script retrieves missing files at the cited revisions. Where raw download is unavailable the GitHub file API at that revision can supply the bytes. The external source cache, Lean checkout, Parquet exports and software dependencies are not bundled.

```sh
set -eu
out=$(mktemp -d)
python -B scope-inputs.py "$work" "$z" "$out"
g++ -std=c++17 -O3 -Wall -Wextra scope-trees.cpp -o "$out/trees"
g++ -std=c++17 -O3 -Wall -Wextra scope-uses.cpp -o "$out/use"
"$out/trees" "$out"
"$out/use" "$out"
python -B scope-report.py "$work" "$index" "$out"
python -B scope-readings.py "$work" "$index" "$z" "$lean" "$out"
python -B scope-helpers.py "$work" "$z" "$index" "$out"
python -B scope-expand.py "$work" "$z" "$index" "$out"
cmp "$out/prefix-arcs.csv" receipts/prefix-arcs.csv
cmp "$out/prefix-pairs.csv" receipts/prefix-pairs.csv
python -B scope-status.py "$out"
for f in "$out"/scope-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
python -B g08scope26.py
python -B g31scope26.py
python -B applications26.py
python -B scope-pins.py "$lean" "$work/applied"
```

## What the checks establish

1. [Preparation](scope-inputs.py) verifies the export and prior index hashes. [Two dominator algorithms](scope-trees.cpp) run for six choices of root on two graphs. [Direct removal and projection counts](scope-uses.cpp) and [cross-checks](scope-report.py) validate 135 distinct tests, 188 survival paths, shortest-distance shells at the named anchors and both neighbourhood projections on the selected pairs. Root bits follow [paths.py](paths.py). The large binary files use little-endian 32-bit integers. The first two header integers in each input graph are vertex and edge counts. A tree file stacks parent, preorder index, subtree size and depth, including the virtual root. Check [binary hashes](receipts/scope-digests.csv) and the [comparison digest](receipts/scope-changes.csv). The latter refers to `comparison.csv` in the output directory. The count is the number of suppliers dominated by this consumer in the union.
2. [Source readings](scope-readings.py) incorporate the earlier [5,016 rows](receipts/nesting-register.csv). The new [790 rows](receipts/scope-readings.csv) are keyed by ordinal and consumer with the two supplying theorem IDs. Letters follow supplier ID order within a consumer. [Spans](receipts/scope-spans.csv) give the keyed interpretations, with context where a precise use is implicit. The [decisions](scope-decisions.tsv) retain a pair together only when its letters occur in the middle field. A dash keeps all disputed pairs at that site separate. The code checks transitivity of the proposed grouping and joins each pair to the release and distance records. The older batches have their own disagreement rules. No script verifies mathematical interpretations.
3. [Generated definitions](scope-helpers.py) change the allowed intermediate vertices. The two addition files [prefix-arcs](receipts/prefix-arcs.csv) and [prefix-pairs](receipts/prefix-pairs.csv) keep the old files intact. [The expansion](scope-expand.py) tests the resulting graph. The [review note](helpers26.md) gives the changed example and the scope of the new denominator.
4. [Historical replay](scope-status.py) rebuilds 297 identifiers and 702 passage records before adding later readings. It checks the earlier options, the two disputed historical sensitivities, the wider assignments and the 17 ungraded options. Enumeration counts full assignments. Separate weighted bipartite matchings check optima. A literal URL is the unit of scarcity in that experiment.
5. [G08](g08scope26.py) checks the class number example and both character matrices. [G31](g31scope26.py) runs 6,898 finite checks. [Project examples](applications26.py) test 4,096 directed graphs on four vertices and 1,422 cuts across 186 admissible orders. The programs test consequences and finite cases of the written arguments.
6. [Source pins](scope-pins.py) verify the exact ranges cited in the new articles and registers, including seven distinct Lean consumer-to-input edges. Hash each file as retrieved and each span with internal line breaks but without a final newline. [The dates](receipts/scope-dates.csv) record GitHub commit metadata. For three articles the provenance record dates archive retrieval separately from publication. The Demarche–Harari check uses the archive’s native excerpt including its final newline. These checks establish the identity of the inspected texts, without certifying an authorship chain or a new formal build.
