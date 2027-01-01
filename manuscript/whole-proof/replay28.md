# Reproduce Review 28

Start in `manuscript/whole-proof`. [Review 27](replay27.md) records the environment and earlier runs. Use Python 3.12 with assertions enabled, NumPy, pandas, SciPy, SymPy and DuckDB 1.4.4. Preserve the repository layout. Use a clean Git checkout for the proof source.

| Variable | Required contents |
|---|---|
| lean | leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| shorter | lsernau/grh-lean at 72fead102f663d5c7a407964a13dc0cf9d977207 |
| work | Both [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |
| index | Directory with pairs.csv from [Review 22](address-replay.md) |
| z | Directory with arcs.csv from [Review 25](nesting-replay.md) |
| w | Directory with fronts.csv from [Review 27](bridges27.md) |

The companion ZIP supplies those three CSVs at its root, so index, z and w can all point there. The historical cache follows [the URL hash convention](second-pins.py). On a missing entry the checker requests the exact GitHub raw file. If delivery fails, populate the cache using the same repository blob at the indicated revision and retain the original line endings. Include provenance.json beside each archived source0.tex in the set of cached URLs.

```sh
set -eu
out=$(mktemp -d)
python -B pins28.py "$lean" "$work/applied" "$shorter"
python -B status28.py "$out"
python -B methods28.py
python -B subset28.py
python -B plus28.py
python -B nested28.py "$work" "$index" "$z" "$w" "$lean" "$out" "$PWD"
for f in "$out"/status28.csv "$out"/optima28.csv "$out"/nested28-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
```

- [Source pins](pins28.py) verify 221 note and address pairs, 188 distinct ranges, 96 file digests, 12 historical rows and five direct theorem body references on all five paths. The [revision dates](receipts/dates28.csv) and metadata bound availability. For item 207923 the name is taken from the TeX because the author metadata includes an address.
- [Status](status28.py) replays the previous register and optimizations. Compare the [current columns](receipts/status28.csv) and [alternative allocation counts](receipts/optima28.csv). U denotes a comparison withheld from credit.
- [Wider tests](methods28.py) cover 119,283 interval queries, 1,099 graphs, 10,105 orders and the four project plans. [Subset tests](subset28.py) cover 2,382 upper root cases, six Singer spectra, 459 cost checks and four lower examples. [Arithmetic tests](plus28.py) cover 1,452 splitting cases, 24,990 operator pairs, 47,652 growth cases, 972 intervals and 7,380 character vectors.
- [Nested paths](nested28.py) checks 67 addresses, 269 named edges and 317 raw steps, 206 vertices in 106 source files, 36 removal tests, 4,840 cyclic gap comparisons and 5,120 determinant cases. The opposite sign fails in 2,560 of them.

From a complete repository checkout also run `python -B scripts/verify.py` at the root. The ZIP includes the review and selected inputs. External source trees, historical cache, Shore exports and software dependencies are separate. The private chronology has a separate offline script, source fingerprints and six tables. The public checks neither read nor publish private messages. They do not certify source independence, prove the classical inputs or run the Lean build.
