# Reproduce Review 29

Start in `manuscript/whole-proof` with the directory layout intact. See [Review 28](replay28.md) for the previous status and [Review 27](replay27.md) for the traversal. Use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy and SymPy. Allow several GB of RAM and temporary disk.

| Variable | Required contents |
|---|---|
| lean | Git checkout of leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| shorter | lsernau/grh-lean at 72fead102f663d5c7a407964a13dc0cf9d977207 for compatibility with the earlier checker |
| work | The two [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |
| index | Directory with pairs.csv from [Review 22](address-replay.md) |
| w | Directory with fronts.csv and distances.u8 from [Review 27](bridges27.md) |

The companion ZIP supplies all three structural inputs at its root. Set index and w to that directory. The [historical range checker](pins29.py) uses the [URL cache convention](second-pins.py). Each missing source is requested from its pinned GitHub raw URL. Alternatively obtain that precise repository blob, preserve line endings and use the SHA-256 of the UTF-8 raw URL as its cache name. Include provenance.json for the archived TeX sources. The [dates](receipts/dates29.csv) are revision timestamps. For the four archived papers the register also gives source version and retrieval date.

```sh
set -eu
out=$(mktemp -d)
python -B pins29.py "$lean" "$work/applied" "$shorter"
python -B status29.py "$out"
python -B plans29.py
python -B historical29.py
python -B selection29.py
python -B arithmetic29.py
python -B paths29.py "$work" "$index" "$w" "$lean" "$out"
python -B reader29.py "$out"
for f in "$out"/status29.csv "$out"/optima29.csv "$out"/paths29-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
```

- [Historical pins](receipts/pins29.csv) cover 158 note and URL pairs, 124 distinct source ranges and 68 file digests. They check the 13 new comparisons and two direct theorem body references on all five paths. The two V15 earlier code passages are compared bytewise or linewise against the cited versions.
- [The register](status29.py) regenerates the earlier counts, [297 current records](receipts/status29.csv) and [allocation tests](receipts/optima29.csv). It preserves external comparison dates, provisional grades and exclusions. The register normalizes a duplicated comma in the author metadata for source 203184.
- [Earlier mathematical examples](historical29.py) test 999 moment inequalities, 16 dimension-two projector pairs, 560 Abel truncations and 14 vanishing multipliers. [The planning checks](plans29.py) compare two postorder conventions on 33,867 graphs and enumerate the project choices, three trees, 131,072 knapsack subsets and 24 assignments.
- [The G31 checks](selection29.py) include 15,552 slope comparisons, 672 rounding and coefficient tests, 33,867 graph colorings, five boundary cliques and six exact Singer examples. [The arithmetic checks](arithmetic29.py) verify the two number-field examples, 85,875 interpolation tests and 2,700 truncations.
- [The path checker](paths29.py) compares 532 locations in 257 files with the pinned tree. It replays 794 pairs disjoint from the earlier readings and tests 65,536 finite families of obstructions and 4,096 grid configurations. [A second grouping](reader29.py) checks the same readings and all four overlaps of immediate criteria. It also tests 152 lists and 3,575 coefficient vectors in multiquadratic fields.

Use `python -B scripts/verify.py` at the root of a complete repository checkout for the repository checks. The package includes the exposition, code, receipts and selected inputs. The historical cache, proof source trees, Shore exports and dependencies are separate. The finite tests do not certify authorship, resolve independent derivation, rerun Lean or establish the truth of every mathematical input.
