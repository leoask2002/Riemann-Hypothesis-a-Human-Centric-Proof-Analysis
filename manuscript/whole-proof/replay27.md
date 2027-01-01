# Reproduce Review 27

Start in `manuscript/whole-proof` at this revision. See [Review 26](scope-replay.md) for the environment and its commands, including the exact Shore v0.2.1 exports. Use Python 3.12 with assertions enabled, NumPy, pandas, SciPy, SymPy, DuckDB 1.4.4 and a C++17 compiler. The graph replay needs several GB of memory and free disk. Use an empty output directory.

| Variable | Contents |
|---|---|
| lean | leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| shorter | lsernau/grh-lean at 72fead102f663d5c7a407964a13dc0cf9d977207 |
| work | The two Shore Parquet files and an applied directory of historical sources |
| index | Directory containing pairs.csv from [Review 22](address-replay.md) |
| z | Directory with arcs.csv and distances.csv from [Review 25](nesting-replay.md) |
| v | The output directory of [Review 26](scope-replay.md), including body.bin, body0.bin through body5.bin, comparison.csv and expansion.csv |

The companion ZIP places the three earlier CSV inputs and the two Review 26 CSV comparisons at its root, so index and z can both be that directory. Replay Review 26 to produce the binary graph and tree files. The project clustering kit in this repository is a separate input to the Ward check. Its membership IDs must not be joined by number to the Shore export.

```sh
set -eu
out=$(mktemp -d)
python -B pins27.py "$lean" "$work/applied" "$shorter"
python -B status27.py "$out"
python -B examples27.py
python -B g31advance27.py
python -B arithmetic27.py
python -B linear27.py
python -B bridges27.py "$work" "$index" "$z" "$v" "$out"
python -B families27.py "$z" "$out" "$out"
for f in "$out"/status27.csv "$out"/optima27.csv "$out"/bridges27-*.csv "$out"/families27-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
```

The [range check](pins27.py) verifies [233 note and range pairs](receipts/pins27.csv), 190 distinct URLs, 98 file digests, 10 comparison rows, and five direct Lean body references on all five roots. Its date test uses [recorded revisions](receipts/dates27.csv) and retrieval metadata. For a missing source, the checker tries the exact raw GitHub URL. An offline cache entry is the original file under the SHA-256 of the UTF-8 raw URL, as computed in [second-pins.py](second-pins.py). When raw delivery is unavailable use the repository blob at the stated revision, retaining line endings. Use the [historical register](receipts/status27.csv) and [allocation results](receipts/optima27.csv) to distinguish whole-use counts from the address stress test.

[The example tests](examples27.py) include a symbolic determinant, a Mellin kernel, 15,600 degree gaps, 18 diagrams, 21,870 positive family checks and three reconstructions of 95 Ward merges. [The G31 program](g31advance27.py) checks 20 Singer cases, 288 endpoint tests, 4,266 centered inequalities and 2,187 label integrals. [The arithmetic program](arithmetic27.py) checks 138 Gauss expansions, 3,900 twisted Bernoulli comparisons, 73 lattice cases plus the conductor 32 test, and 510 floor comparisons. [The precision tests](linear27.py) check 15,360 terms and 162 weighted identities.

The [graph digests](receipts/bridges27-digests.csv) identify fronts.csv, distances.u8, resolved.csv and routes.csv. The [family digest](receipts/families27-digest.csv) identifies families.csv. These large outputs accompany the review ZIP. Their schemas and interpretation are in [the graph report](bridges27.md) and [the family comparison](families27.md). Compare the five generated files byte for byte with the ZIP copies or verify their digests. From the repository root also run `python -B scripts/verify.py`.

The ZIP contains the reviewer text, receipts, replay code, selected project inputs and generated tables. External source trees, historical source cache, Shore exports and software dependencies are not bundled. The checks do not run Lean, verify the classical inputs, establish independent authorship or certify that a reading exhausts a proof.
