# Reproduce Review 33

Start in `manuscript/whole-proof` with the directory layout intact. See [Review 32](replay32.md) for the previous status and [Review 27](replay27.md) for the traversal. Use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy and SymPy. Allow several GB of RAM and temporary disk.

| Variable | Required contents |
|---|---|
| lean | Git checkout of leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | The two [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |

The [source checker](pins33.py) uses the [same URL cache](second-pins.py) in the applied subdirectory of work. For each missing GitHub file it requests the pinned raw URL. Alternatively save the exact bytes from the named commit without line-ending conversion, using the SHA-256 of that raw URL as filename. Use URL encoding for the path, with slashes left intact. See the [six dated snapshots](receipts/dates33.csv). Dates refer to the repository snapshots. The scripts compare the supplied dates with the rows. They do not independently retrieve the commit history.

```sh
set -eu
out=$(mktemp -d)
python -B pins33.py "$lean" "$work/applied"
python -B consumers33.py "$work" "$lean" "$out"
python -B status33.py "$out"
python -B clique33.py
python -B character33.py
python -B orbit33.py
python -B maps33.py
python -B rank33.py
python -B places33.py
for f in checked33 reach33 index33 local33
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
```

The [caller audit](consumers33.py) queries all direct value edges into the 61 suppliers and writes direct33.csv. The archive includes it at the root. Compare its bytes with the regenerated file, or check [its digest](receipts/index33.csv). In direct33.csv, consumer is the declaration using body. A reference to a theorem more than once in the same body remains one edge. The scope is that of the original Shore exports. A missing text occurrence in this table cannot establish the absence of a mathematical use.

[The second pass](receipts/second33.csv) is frozen before reconciliation. The [62 original placements](receipts/uses33.csv) and [211 added placements](receipts/more33.csv) are inputs. The caller audit checks references within the indicated source ranges. For the four largest groups among the 35 candidates it also checks coverage of the supplier's identifier on each line of the consumer. Every direct caller of each of the 35 candidates must have a placement. Inclusive lines are joined with LF without the trailing LF before hashing.

The [source receipt](receipts/pins33.csv) contains 223 note and range pairs, 170 distinct ranges and 80 distinct file contents. Its scope is the six mathematical and historical notes and both source tables. The [register code](status33.py) regenerates the three previous tables status32.csv, optima32.csv and local32.csv and compares them byte for byte before updating the local table. The new 21 rows always use a verified target and consumer pair. For the narrow test it retains the two interval applications and the earlier literal quadratic example from Sage. Source matching and independence require further review.

The scripts test [selected word comparisons](clique33.py), [host characters](character33.py), [trace valuations](orbit33.py), [coefficient maps](maps33.py), [rank and height bounds](rank33.py) and [local arithmetic](places33.py). These tests run on finite cases. Several deliberately omit the arithmetic realization to isolate an algebraic implication. They do not compile Lean or certify the general deductions.
