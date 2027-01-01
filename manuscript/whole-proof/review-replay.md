# Replaying Review 20

Use Python 3.11 or newer with assertions enabled. Run in this directory. Start with a checkout of [the proof](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) at `40e56bab026552e089d7afcfeff08d2defb9c005` and set `lean` to its root. The [earlier setup](reproduce.md) describes the pinned exports. Set `work` to a writable directory containing the two Parquet files and the Shore checkout below. A fresh setup can use the following commands in a virtual environment.

```sh
set -eu
work=$(mktemp -d)
python -m pip install duckdb==1.4.4 numpy pandas scipy
git clone https://github.com/james-shore/rh-proof-dependencies.git "$work/shore"
git -C "$work/shore" checkout --detach 70fbb2fc21fed8de3c02d9f6df0b6067bf22e879
for f in constants.parquet edges.parquet
do
    curl -fLsS -o "$work/$f" "https://github.com/james-shore/rh-proof-dependencies/releases/download/v0.2.1/$f"
done
```

The replay used DuckDB 1.4.4, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0. The checks accept existing downloads by SHA-256. Historical files are fetched by immutable revision on a cache miss. Use the [Review 19 replay](reading-replay.md) to regenerate the input tables independently of these new scripts.

```sh
set -eu
out=$(mktemp -d)
python -B review-adjudicate.py "$lean" "$work" "$work/shore" "$out"
for f in "$out"/review-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
python -B descent-twenty.py
python -B review-pins.py "$lean" "$work/applied"
```

* [review-adjudicate.py](review-adjudicate.py) checks the 36 source ranges, the exact remaining set of 357 keys, source spans and reasons from the three review CSVs, the nested application and recipient, and totals for all 1,680 pairs. The previous 105 decisions retain their earlier discussion keys. For the new 357 rows the span digest is SHA-256 over UTF-8 lines joined by LF without a final newline. The human-readable reasons are judgments. The script verifies placement and consistency, without deciding their mathematical meaning.
* The [implicit path table](receipts/review-implicit.csv) uses consumer-to-supplier direction. The first edge is a body reference. The second is listed, or marked direct in its absence. Ownership follows the export. The [wrapper table](receipts/review-wrappers.csv) uses local body paths only. The last two columns report removable positions from Shore, where a blank means no position marked. Both compressed inputs are independently hash-checked. This is a cross-check against a separate analysis of related exported data, without rebuilding the terms or removing premises in Lean.
* [descent-twenty.py](descent-twenty.py) uses only the standard library. It checks cyclic orders and geometric sums for 335,100 odd cases, 468 dyadic cases without the sign element, 36 sign obstructions and 420 even-weight checks after removing the sign. The last category overlaps the dyadic tests. It also enumerates 1,020 weight and triangular module combinations, the four quadratic examples and the norms and splitting for the 4097 generator calculation. These test computations supplement the proofs. They cannot establish global class field theory, simultaneous estimates or the infinite claims.
* [review-pins.py](review-pins.py) compares the file and span digests in [review-pins.csv](receipts/review-pins.csv), including all target, consumer, source and application URLs in the [six comparisons](sources-twenty-uses.csv). It also checks the archive metadata against the original TeX hashes and version IDs. The dates and attribution are research records, beyond what a span hash can certify. A C is an applied constituent and U is a retained exclusion. All six have independent derivation unverified.

[Reviewer guide](priority-decisions.md) · [Prior source rules](history.md)
