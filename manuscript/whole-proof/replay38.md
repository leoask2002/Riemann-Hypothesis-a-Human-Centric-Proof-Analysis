# Reproduce Review 38

Run from `manuscript/whole-proof` with Python 3.12, assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy and SymPy. Keep the earlier registries and analysis files at their repository paths. Follow [the preceding setup](replay37.md) for the [Shore exports](scope-replay.md) and [the historical cache](replay36.md). Use three directory variables.

| Variable | Input |
|---|---|
| lean | Original leanprover-community/riemann-hypothesis checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | Two original Shore v0.2.1 exports and the applied subdirectory containing historical files |
| w | Directory with fronts.csv from [Review 27](replay27.md) and single-index32.csv from [Review 32](replay32.md), or the unpacked Review 38 archive root |

Allow several GB of memory and temporary disk. Use Bash.

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins38.py "$lean" "$work/applied"
for test in extrema weights powers middle selmer torsion late indexbound community
do
    python -B "${test}38.py"
done
python -B joins38.py "$work" "$w" "$lean" "$out"
for f in index38 inventory38 sites38;do cmp "$out/$f.csv" "receipts/$f.csv";done
python -B status38.py "$out" |tail -7
python -B sources38.py "$out" |tail -8
python -B extra38.py "$out"
for f in status38 local38 whole38 sensitivity38 holds38 pairs38 extra38 extra-pairs38;do cmp "$out/$f.csv" "receipts/$f.csv";done
echo "Review 38 registers reproduced"
```

## What is checked

- [Source pins](pins38.py) check 208 note and range pairs covering 169 distinct ranges and 87 distinct file hashes. The [pin table](receipts/pins38.csv) supplies the exact locators. Cache the unmodified contents of the historical files under the SHA-256 names of the corresponding raw URLs as in [the reader](second-pins.py). The two project analysis files are read directly. [Revision dates](receipts/dates38.csv) and [retrieval metadata](receipts/provenance38.csv) have different meanings. The script checks the five target and consumer edges of the historical proof comparisons in the original value graph. D35 is a separate project method.
- [The graph computation](joins38.py) uses all 12,601,485 distinct project value edges. It joins [the 81 first readings](read38.csv) to their original declarations and checks reachability in two orders. It compares the 1,441-node table dag38.csv and 3,294-row table joins38.csv through [row counts and SHA-256](receipts/index38.csv). The two files are included at the review archive root. Keep them together. Node IDs in the two paths in each meeting row refer to dag38.csv and run from a supplier to a user. A mask of 31 means all five exports. The [site table](receipts/sites38.csv) excludes nested meetings.
- [Extremal directions](extrema38.py) test 16,384 feasibility cases and 7,168 flags. [Local character counts](weights38.py) compare 4,032 counts with direct subgroup enumeration, 2,016 on earlier pages, as well as 768 signed partitions, 1,024 bounds and 6,182 valuation checks. The [power](powers38.py), [finite reduction](middle38.py), [descent](selmer38.py), [torsion](torsion38.py), [unit and spectral](late38.py) and [index](indexbound38.py) tests check finite instances and boundary cases. [Modularity](community38.py) tests 32,256 comparisons and a failed weight transfer.
- [Status](status38.py) reruns the earlier counts, checks equality with the prior registers, then appends the local and wider assessments. [Sources](sources38.py) checks the uncapped crosswalk, withholding cases and [pair relation](relations38.csv). [Additional bodies](extra38.py) keeps its own denominator. The replay compares 11 generated tables byte for byte, including the two-file digest index.

The source texts, original proof checkout and Shore files are external inputs. This replay checks data, graph claims and finite consequences. It cannot establish the mathematical arguments in general, human origination, independence or completeness. It does not run Lean.
