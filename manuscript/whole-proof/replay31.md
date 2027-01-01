# Reproduce Review 31

Start in `manuscript/whole-proof` with the directory layout intact. See [Review 30](replay30.md) for the previous status and [Review 27](replay27.md) for the traversal. Use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy and SymPy. Allow several GB of RAM and temporary disk.

| Variable | Required contents |
|---|---|
| lean | Git checkout of leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| shorter | lsernau/grh-lean at 72fead102f663d5c7a407964a13dc0cf9d977207 for compatibility with the earlier checker |
| work | The two [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |
| index | Directory with pairs.csv from [Review 22](address-replay.md) |
| w | Directory with fronts.csv and distances.u8 from [Review 27](bridges27.md) |


The companion ZIP supplies pairs.csv, fronts.csv and distances.u8 at its root. Set index and w to that directory. The [range checker](pins31.py) uses the [URL cache convention](second-pins.py). Each missing historical file is requested from its pinned GitHub raw URL. Alternatively obtain the exact repository blob, preserve line endings and use the SHA-256 of the UTF-8 raw URL as its cache name. Include each paper’s adjacent provenance.json. The [revision date](receipts/dates31.csv) and the retrieval dates in the [comparisons](applications31-uses.csv) are distinct.

```sh
set -eu
out=$(mktemp -d)
python -B pins31.py "$lean" "$work/applied" "$shorter"
python -B status31.py "$out"
python -B tower31.py
python -B arith31.py
python -B probes31.py
python -B frame31.py
python -B paths30.py "$work" "$index" "$w" "$lean" "$out"
python -B reader30.py "$out"
python -B second31.py "$out/second31.csv"
python -B adjudicate31.py "$out"
for f in "$out"/disputes30.csv "$out"/paths30-*.csv "$out"/*31.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
```

## What the checks establish

- [Source receipts](receipts/pins31.csv) contain 98 article and URL pairs, 82 distinct ranges and 46 file hashes. The code checks each of five historical applications against the author, version, archive date order and source digest. It checks four target-to-consumer body references in the pinned graph and the additional type reference for G09. Two G08 applications use one placement. A source digest verifies neither authorship nor the accuracy of a paper.
- [Register replay](status31.py) regenerates the earlier status and the [424-option wider comparison](receipts/optima30.csv) before adding the five constituent records and testing two alternative counting rules separately.
- [G09](tower31.py) checks the continued-fraction cycles, Pell equation, sign and square-class inputs. In finite chains 305 examples attain the smaller maximum and 310 the larger. Another 549 pass two single-step tests but fail the composite bound. [G08](arith31.py) checks 285 cocycle levels with 28 decreases in raw order, 1,486 group comparisons with ten premature equalities and 14 conductor 341 weight and precision pairs.
- [G13](probes31.py) checks 43,176 normalized traces, four-polynomial localized modules and restrictions, a nonintegral substitution, character separation, a repeated root, a failure with only two powers, and the sample estimates. [G31 and G17](frame31.py) check 96 upper intervals, 21 lower examples, balanced affine assignments, a strict dyadic cutoff, the failed least choice and the two zero-defect frames.
- [Review 30](paths30.py) rechecks locations, candidate selection and disjointness from the earlier 6,600. [The earlier comparison](reader30.py) reconstructs the first 36 disagreements. [The second pass](second31.py) writes only the remaining 1,894 pairs. [Adjudication](adjudicate31.py) checks both frozen hashes, reads the two stored tables, preserves the 17 new disagreements and writes the final 3,732 decisions and [overlap table](receipts/scopes31.csv). The last loop checks the generated files against those stored in the repository.

The scripts test finite consequences and arithmetic examples. They do not prove the general conditional arguments, establish that a historical use caused a discovery or verify a fresh Lean build.
