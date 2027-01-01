# Replaying Review 21

Work in this directory on Python 3.11 or newer with assertions enabled. Set `lean` to the root of a [release checkout](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) at `40e56bab026552e089d7afcfeff08d2defb9c005`. Set `work` to a writable directory with the two [Shore v0.2.1 exports](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1). The [Review 20 setup](review-replay.md) can be reused. A minimal fresh setup after obtaining the release is

```sh
set -eu
work=$(mktemp -d)
python -m pip install duckdb==1.4.4 numpy pandas scipy
for f in constants.parquet edges.parquet
do
    curl -fLsS -o "$work/$f" "https://github.com/james-shore/rh-proof-dependencies/releases/download/v0.2.1/$f"
done
```

The run used DuckDB 1.4.4, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0. Use a 64-bit environment with several GB free. [paths.py](paths.py) checks both Parquet hashes. [chain-pins.py](chain-pins.py) uses the [earlier reader](second-pins.py) to retrieve public historical files by immutable revision on a cache miss.

```sh
set -eu
python -B scalar-twenty-one.py
python -B chain-pins.py "$lean" "$work/applied"
out=$(mktemp -d)
python -B chain-paths.py "$work" "$out"
for f in "$out"/chain-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
```

* [Scalar checks](scalar-twenty-one.py) compare 5,184 rational support values over 45,864 assignments, test the nonlinear optimization against 108 grids and check the interior example. The value computation on the grids uses floating point. The endpoint signs and leading Chebyshev coefficient use rational logarithm intervals. The prime checks include 5,508 charge comparisons and all 30 residues. See [the proof](scalar-twenty-one.md) for the continuous argument.
* [Source receipts](receipts/chain-pins.csv) cover 257 note and range combinations, 221 distinct pinned ranges and 77 file digests. SHA-256 is computed on complete file bytes and on the inclusive line range joined by LF without a final LF. The check compares all locators for the seven [historical comparisons](historical-twenty-one-uses.csv), including the failed transfer. For each of the three archived TeX files the recorded source digest, version and retrieval date are also checked. Pinned lines are the locators in these editions. The inaccessible A01 PDF is excluded from these counts.
* [chain-paths.py](chain-paths.py) forms the directed graph of 109,360,356 value edges sorted by destination within each source and runs breadth-first search from each root. The [head table](receipts/chain-heads.csv) selects self theorems and definitions whose **start** lies in any pinned proof span. [Depths and paths](receipts/chain-paths.csv) use one shortest chain per reachable pair and include the root. Depth zero means the root itself. A missing depth means unreachable under this filter. Look up intermediate IDs in `constants.parquet`. The [uses table](receipts/chain-uses.csv) checks the unique self declaration containing each full target or consumer span and explicitly tests the immediate value edge from consumer to target. [Totals](receipts/chain-totals.csv) compare the value masks with the supplied full masks. In the totals only, rows 0 and 31 report the union and intersection. Review 21 reuses the earlier full masks, without constructing new membership edges.
* The corresponding bits 1, 2, 4, 8 and 16 denote `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re` and `LFunction_eq_zero_re_of_isPrimitive`. The script checks that every visit belongs to the corresponding full closure.

For the unchanged [status table](receipts/reading-status.csv) and [previous decisions](receipts/review-disposition.csv) follow the [prior replay](review-replay.md) and its input instructions. None of these scripts rebuilds the Lean proof, measures which arguments are indispensable or certifies authorship.
