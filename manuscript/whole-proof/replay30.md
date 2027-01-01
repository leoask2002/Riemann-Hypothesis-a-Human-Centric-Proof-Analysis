# Reproduce Review 30

Start in `manuscript/whole-proof` with the directory layout intact. See [Review 29](replay29.md) for the previous status and [Review 27](replay27.md) for the traversal. Use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy and SymPy. Allow several GB of RAM and temporary disk.

| Variable | Required contents |
|---|---|
| lean | Git checkout of leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| shorter | lsernau/grh-lean at 72fead102f663d5c7a407964a13dc0cf9d977207 for compatibility with the earlier checker |
| work | The two [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |
| index | Directory with pairs.csv from [Review 22](address-replay.md) |
| w | Directory with fronts.csv and distances.u8 from [Review 27](bridges27.md) |

The [archive of folded declarations](../../backwards-audit/rh-backwards-audit.zip) is used for the analytic crosswalk. The companion ZIP supplies all three structural inputs at its root. Set index and w to that directory. The [historical range checker](pins30.py) uses the [URL cache convention](second-pins.py). Each missing source is requested from its pinned GitHub raw URL. Alternatively obtain that precise repository blob, preserve line endings and use the SHA-256 of the UTF-8 raw URL as its cache name. See the [revision dates](receipts/dates30.csv), including one disputed timestamp. The notebook filename includes an apostrophe and a space, encoded as %27 and %20 in the cache URL.

```sh
set -eu
out=$(mktemp -d)
python -B pins30.py "$lean" "$work/applied" "$shorter"
python -B status30.py "$out"
python -B spans30.py "$work" "$out"
python -B ops30.py
python -B primes30.py
python -B direction30.py
python -B blocks30.py
python -B arith30.py
python -B paths30.py "$work" "$index" "$w" "$lean" "$out"
python -B reader30.py "$out"
for f in "$out"/spans30.csv "$out"/disputes30.csv "$out"/status30.csv "$out"/optima30.csv "$out"/paths30-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
```

## What is checked

- [Historical ranges](receipts/pins30.csv) cover 163 note and URL pairs, 134 distinct ranges and 71 file hashes. The checker also compares both revisions of the Spanish contour treatment byte for byte, checks four analytic edges and one arithmetic edge in the theorem graph, and verifies metadata against the [new comparisons](applications30-uses.csv). A hash fixes the text. It cannot establish who first devised an argument.
- [The status replay](status30.py) regenerates and compares the prior registers before appending columns ending in _30. The [currently admitted pool](receipts/optima30.csv) has 424 options for 197 wider methods. [The 21-row crosswalk](spans30.py) checks all direct links and masks in the Review 26 analytic table. The archive and kernel identifiers differ.
- [Analytic tests](ops30.py) give 4,905 parameter cases, 12,352 single-term checks and two negative controls. [Gaussian primes](primes30.py) reproduce all eight splitting vectors and six finite-field counts. [Matrix tests](direction30.py) cover 625 possible traffic tables, including 576 where taking shares of rows and transposing give different results in the two orders.
- [G31](blocks30.py) checks 77 choices of scales, rounding and trace bounds, 768 pooled-label cases and six integral counterexamples. [G13](arith30.py) tests 60 rank-two comparisons and 15 other cases with 4,000 short traces, 79,340 first-layer representatives, 77,760 fourth differences and 10,935 expansions of length-six words. These checks test the deductions. They do not instantiate the original automorphic data.
- [The path checker](paths30.py) checks 748 locations in 444 files, 111 groups of immediate applications, 3,732 new pairs and their disjointness from 6,600 earlier addresses. It checks 11,340 coefficient cases and 16,000 power inequalities. [The second reading](reader30.py) replays both sets of judgments in 12 bodies, their 36 differences and the final dispositions on 1,838 pairs. The remaining 1,894 have one reading each. These scripts cannot certify a semantic judgment or independent historical origin.

No new Lean compilation, formalization of the deductions or full independent inventory is included.
