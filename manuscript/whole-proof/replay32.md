# Reproduce Review 32

Start in `manuscript/whole-proof` with the directory layout intact. See [Review 31](replay31.md) for the previous status and [Review 27](replay27.md) for the traversal. Use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy and SymPy. Allow several GB of RAM and temporary disk.

| Variable | Required contents |
|---|---|
| lean | Git checkout of leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| shorter | lsernau/grh-lean at 72fead102f663d5c7a407964a13dc0cf9d977207 for compatibility with the earlier checker |
| work | The two [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |
| w | Directory with fronts.csv from [Review 27](bridges27.md) |

Set w to the extracted archive root, or generate fronts.csv with Review 27. The [range checker](pins32.py) follows the [URL cache convention](second-pins.py). Missing historical files are requested from pinned GitHub raw URLs. Alternatively use the exact Git blobs, keeping original line endings, named by the SHA-256 of the UTF-8 raw URL in the applied directory. Include each mirrored paper's adjacent provenance.json. The local chapter on geometric comparison comes from the audit repository at 08750c80f8b69c95307b16f0d26ae2e5d44980f5 and is also included in the archive. Use the snapshot of that file if replaying after an edit.

```sh
set -eu
out=$(mktemp -d)
python -B pins32.py "$lean" "$work/applied" "$shorter"
python -B single32.py "$work" "$w" "$lean" "$out"
python -B status32.py "$out"
python -B threshold32.py
python -B minor32.py
python -B lift32.py
python -B signed32.py
python -B analysis32.py
for f in body32 census32 index32 imports32 status32 optima32 local32
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
```

The [source receipt](receipts/pins32.csv) binds 157 note and range pairs to 118 unique ranges in 47 file contents. A span is inclusive, joined with LF and without a final LF. The checker also uses [the eight revision dates](receipts/dates32.csv) and the recorded retrieval dates of mirrored sources. It checks eight distinct target-to-consumer placements against direct body dependencies. V03 is a teaching example in a Markdown chapter. The dates document the versions available and bound their priority. They do not establish first discovery, human authorship of every line or independence.

[Body census code](single32.py) checks the data from all five roots, verifies 61 source readings against the original spans, and writes single-index32.csv in the output directory. Compare its SHA-256 and row count with [the manifest](receipts/index32.csv). The companion ZIP includes the large file at the root. The rows with multiple named inputs occur only in the aggregate census here. [Status code](status32.py) replays Review 31 first, then adds V03, computes the allocation alternatives, and separately counts the 35 local candidates. The stricter local count accepts only the literal quadratic-over-the-rationals use among the two CM cases.

The finite tests study [threshold choices](threshold32.py), [minors](minor32.py), [repeated operators](lift32.py), [signed class groups](signed32.py) and [prime sums](analysis32.py). Compare their inputs and scope with the [reviewer guide](guide32.md). A reproducible result here checks the specified examples and accounting. The prose arguments, source classifications and independent reconstruction require separate review. There is no Lean compilation in this replay.
