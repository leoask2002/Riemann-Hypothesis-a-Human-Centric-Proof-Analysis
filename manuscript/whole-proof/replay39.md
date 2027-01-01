# Reproduce Review 39

Use Bash and Python 3.12 from `manuscript/whole-proof` with assertions enabled. Install DuckDB 1.4.4, NumPy, SciPy and SymPy as in the [earlier setup](replay38.md). Keep the preceding reviews in their repository locations. In particular, [Review 38](replay38.md) reproduces the unchanged historical registers and the graph used below.

| Variable | Contents |
|---|---|
| lean | Original leanprover-community/riemann-hypothesis checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | [Shore v0.2.1 exports](scope-replay.md) and the applied subdirectory containing historical source files |
| w | Archive root or directory containing [direct37.csv](receipts/index37.csv), [dag38.csv and joins38.csv](receipts/index38.csv) from the two preceding replays |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins39.py "$lean" "$work/applied"
python -B calls39.py "$lean" "$work" "$w" "$out"
python -B adic39.py
python -B incidence39.py
python -B omissions39.py "$work"
sed -n '/^~~~python$/,/^~~~$/p' slope39.md | sed '1d;$d' | python -B -
python -B status39.py "$out"
for f in calls39 periphery39 joint39 changes39 gaps39 extra39 extra-pairs39
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 39 registers reproduced"
```

## Checks and limits

- [Source pins](pins39.py) verify [244 article and range pairs](receipts/pins39.csv), 196 distinct ranges and 127 distinct file hashes. [The reader](second-pins.py) uses the SHA-256 of the exact raw URL as the filename within applied. It can fetch missing files when accessible. Preserve original bytes. The RH tree is read locally. [Revision dates](receipts/dates39.csv) and [version metadata](receipts/provenance39.csv) distinguish the source commit from TeX retrieval. Later commentary receives no earlier-use grade.
- The nine comparison targets are checked against their source owners and direct consumer edges in the original value graph. [The call inventory](calls39.py) recomputes the 344 distinct direct pairs from both reference types, checks them against the earlier index and obtains value-route membership from the verified graph. It tests all 221 new span lists against the original source. The flags column uses 1 for a type, 2 for a value and 3 for both. The two masks describe which exports are reached in the full graph or by value edges alone.
- [Adic lifting](adic39.py) checks 18,360 cyclic cases and 21,780 corrections. The latter use an integer model of the relative valuations. [Incidence](incidence39.py) checks 3,200 two-step ranks, the strict nesting example, 7,981 constraint schedules, 422 rational tangent ranks and the invariant-line examples. [The four-label comparison](omissions39.py) tests eight direct value consumers of the four original callers, 2,550 splittings, four dual-number rings, 2,720 rotations and 684 elliptic comparisons. The embedded [slope replay](slope39.md#finite-verification) checks 7,457 derivative rows and 2,401 interval tests.
- [The status calculation](status39.py) joins the 16 new rows to their populations and verifies withholding counts. All seven generated registers are compared byte for byte. The mathematical readings, scope of a comparable use, human authorship, independence and completeness still require external assessment. The replay does not rebuild Lean.
