# Replaying Review 22

Work in this directory on Python 3.11 or newer with assertions enabled. Set `lean` to the root of a [release checkout](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) at `40e56bab026552e089d7afcfeff08d2defb9c005`. Set `work` to a writable directory with the two [Shore v0.2.1 exports](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1). The [Review 21 setup](chain-replay.md) can be reused. A minimal fresh setup after obtaining the release is

```sh
set -eu
work=$(mktemp -d)
python -m pip install duckdb==1.4.4 numpy pandas scipy
for f in constants.parquet edges.parquet
do
    curl -fLsS -o "$work/$f" "https://github.com/james-shore/rh-proof-dependencies/releases/download/v0.2.1/$f"
done
```

The run used DuckDB 1.4.4, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0. Use a 64-bit environment with several GB free. [paths.py](paths.py) checks both Parquet hashes. [address-pins.py](address-pins.py) uses the [earlier reader](second-pins.py) to retrieve public historical files by immutable revision on a cache miss.

Run these commands with the pinned inputs available.

```sh
set -eu
out=$(mktemp -d)
python -B checks-twenty-two.py
python -B address-pairs.py "$work" "$out"
python -B address-status.py "$out"
for f in "$out"/address-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
python -B address-pins.py "$lean" "$work/applied"
```

## What is being checked

[The inventory program](address-pairs.py) uses the two SHA-256-checked Shore exports directly. It regenerates a 194,048,518-byte pairs.csv in the output directory. Allow space for this file, temporary files and several GB of RAM. A copy is included at the root of the downloadable archive. [The expected SHA-256](receipts/address-digest.csv) covers the header and all 4,880,686 records. All output comparisons use the recorded versions of the libraries.

First search all 109,360,356 value references from each root, including definitions. Separately restrict the graph to the 3,022,595 value references between project theorems. Follow a path from a self theorem through generated theorem helpers, stopping at the first self theorem. For each consumer and endpoint keep the minimum positive depth. Pair distinct endpoints at the same consumer. The reference direction in the table is consumer to prerequisite.

A row is (ordinal, consumer, left input, right input, left depth, right depth, full mask, value mask). The last two columns describe the consumer. The bits 1, 2, 4, 8, 16 denote riemannHypothesis, riemannZeta_eq_zero_re, LFunction_ne_zero_of_half_lt_re, LFunction_eq_zero_re and LFunction_eq_zero_re_of_isPrimitive. IDs are Shore kernel IDs. Use the names and spans in constants.parquet for a general ID, or the [selected sites](receipts/address-sites.csv) and [input key](receipts/address-inputs.csv). Blank counts are outside the relation. Zero means a tested site with no such pair or input.

Order by consumer, then by the two increasing supplier IDs. For a consumer with n inputs and zero-based input positions i < j the one-based ordinal is

    number of pairs at smaller consumers + i(2n−i−1)/2 + j−i.

The replay checks this formula for every row independently of the row numbering and compares the old priority triples. The eight descent sites have a [hand-coded allocation](receipts/address-roles.csv) in the program. The [pair comparisons](receipts/address-descent.csv) distinguish same or different first stages, separate output clauses and context. A successful replay checks completeness relative to those inputs. It does not authenticate the reading or show mathematical necessity.

[Status replay](address-status.py) appends the [two conditional decisions](receipts/address-status.csv) to the earlier 297-ID ledger without changing its columns. [Source checks](address-pins.py) verify 265 note and range combinations, 248 distinct pinned ranges and 151 file hashes, including version and source digest checks against five archived TeX metadata records. Each of the seven rows must identify a direct value edge with a consumer on all five body paths. There are five distinct edges. The range hash uses inclusive lines joined by LF without a final LF. The file hash uses the original bytes. The two inaccessible PDFs are outside these counts.

[Mathematical controls](checks-twenty-two.py) check 12,369 trace products, 23,248 tame residue-degree examples, the collision at 5 and paired valuations at 11, 12,375 parameter multisets, 1,502 integral-phase examples and 1,248 prime-power root counts. The residue test models an independent cyclic character and a local component of order at most two. The interval tests verify the cell arithmetic, without searching for actual primes at the asymptotic cutoffs. The continuous estimates, automorphic and geometric arguments require the written proofs and their inputs. There was no new Lean build.

[Review guide](address-guide.md) · [Previous replay](chain-replay.md)
