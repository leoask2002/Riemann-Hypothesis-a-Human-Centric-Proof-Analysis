# Replaying Review 24

Use Python 3.11 or newer with assertions enabled in this directory. Follow [Review 22](address-replay.md) to set lean to the release checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 and work to the directory containing the two Shore v0.2.1 Parquet files. Install DuckDB 1.4.4. [Review 23](signed-replay.md) describes the input ledger. Use a clean temporary output directory. Source tools read the released files locally and use a cache at work/applied, named by SHA-256 of each raw URL. Missing public inputs are fetched at pinned revisions. If raw GitHub access is unavailable, place the identical bytes at the corresponding cache paths using the repository file API. The review package omits those external checkouts, cache and Parquet exports.

```sh
set -eu
out=$(mktemp -d)
python -B companion-index.py "$work/applied" "$out" "$lean"
python -B grid-status.py "$out"
for name in files proofs calls targets history ports headers
do
    cmp "$out/companion-$name.csv" "receipts/companion-$name.csv"
done
for name in domains status
do
    cmp "$out/grid-$name.csv" "receipts/grid-$name.csv"
done
python -B design-twenty-four.py
python -B volume-twenty-four.py
python -B ranks-twenty-four.py
python -B companions-twenty-four.py
python -B grid-source-pins.py "$lean" "$work/applied"
```

## Expected results

* [Companion scan](companion-index.py) reads 140 companion files and compares 11 imported RH modules at two revisions. The 65 and 57 solution modules yield 206 and 219 proof headers. Exactly 54 listed header texts match after removing comments and whitespace, and 31 public headers match across the 11 changed RH modules. Read [the version audit](companions-twenty-four.md) for limits on these tests. The other outputs are lexical candidates and keyed locations. Source header extraction depends on the layout of these particular files.
* [Status check](grid-status.py) preserves all previous columns and validates the conditional, historical, second-use and wider totals. Review the 197 domain assignments separately from the 297 identifiers. The additional groups in the second paper have no silent entries in either population.
* [Design](design-twenty-four.py) checks 180 rank ratios, 6,912 scalar comparisons and 384 threshold cases. [Volume](volume-twenty-four.py) checks generation, height, Hilbert–Samuel, weighted and descent estimates. These are finite controls on the inequalities.
* [Ranks](ranks-twenty-four.py) checks 594 profiles, 2,339 independently enumerated target minima, 6,272 pooled comparisons, 1,283 nullity comparisons, both failures of unadjusted increments and window controls. [Spacing](companions-twenty-four.py) compares 70,048 windows, 57,600 cell traces, 187 quota tables and 4,481 maximal families. These tests do not construct arithmetic witnesses.
* [Pin check](grid-source-pins.py) recomputes [332 note and range pairs](receipts/grid-source-pins.csv) at 301 addresses with 199 file digests. It checks the archived proof bytes and version locators, and checks eight direct value references against the pinned five-path masks. Three are target-to-consumer links in the historical table. Five connect select, topsGroup, topsFrame, topsBase, topsChoiceH and hostOfFieldOf. The later proof of interpolation is not an edge of that release. No new Lean build, theorem equivalence or source-independence certification is included.

To repeat the historical review, read the source step **and its downstream application** in [the comparison table](applications-twenty-four-uses.csv), then compare them with the target and consumer. The publication versions and archive dates are separate. Keep the failed error estimate in the record. The scripts establish the integrity of the locators and inputs. Evaluation of the inference still requires mathematical review.
