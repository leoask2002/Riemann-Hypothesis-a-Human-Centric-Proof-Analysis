# Reproduce Review 34

Start in `manuscript/whole-proof`. See [Review 33](replay33.md) for the value census and [Review 27](replay27.md) for the traversal. Use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy and SymPy. Allow several GB of RAM and temporary disk.

| Variable | Required contents |
|---|---|
| lean | Git checkout of leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | The two [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |

The [source checker](pins34.py) uses the [same URL cache](second-pins.py) in the applied subdirectory of work. For each missing historical file it requests the pinned raw URL. Alternatively save the exact bytes from the named commit without line-ending conversion, using the SHA-256 of that raw URL as filename. Use URL encoding for the path, with slashes left intact. [Snapshot dates](receipts/dates34.csv) are supplied separately. The script checks agreement with the table, without independently recovering git history.

```sh
set -eu
out=$(mktemp -d)
python -B pins34.py "$lean" "$work/applied"
python -B relay34.py "$work" "$lean" "$out"
python -B status34.py "$out"
python -B costs34.py
python -B ceilings34.py
python -B scales34.py
python -B moments34.py
python -B local34.py
for f in reach34 types34 index34 local34
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
```

[The source receipt](receipts/pins34.csv) covers the six notes, the four comparison tables, [the two reassignments](receipts/reassigned34.csv) and [the arXiv metadata](receipts/provenance34.csv). It has 267 note and range pairs, 185 distinct ranges and 85 file hashes. Line numbers are inclusive. Hash the lines joined by LF without the last LF. A CR before LF is retained. The six arXiv records use the archive's retrieval date and exact version. For Maynard the archive supplies the author TeX path and has a null TeX hash. Verify the path and our pinned byte digest. For the other five, also check the archive's primary source hash. The [correction](receipts/reassigned34.csv) changes the label and extends the target through the conclusion. Both J20 and G31 consumer edges are checked in the original graph.

[The caller audit](relay34.py) reruns the earlier value pass. It then unions type and value by supplier and user, maps each auxiliary to its parent by the export's declaration field, compares source spans, and records direct references into auxiliaries separately. The archive includes direct34.csv and upstream34.csv at its root. Compare those files with the same names under the output directory, or check [their digests](receipts/index34.csv). In direct34.csv, consumer refers to body. In upstream34.csv, user refers to auxiliary. Parent is the matched declaration, with no assumption that the auxiliary is private to it. A named line in the placement check is a token match inside the given span. This scanner does not parse elaboration.

[The status calculation](status34.py) replays [Review 33](status33.py), including the earlier dated registers. It verifies that all 20 previously unexamined candidates now have records and caps counts at two while retaining the third use. The two scope tests are judgment calls recorded in the notes. The narrow test retains the two prime interval counts and the earlier explicit quadratic base case. The calculations check arithmetic implications, finite models and boundary examples. They do not independently verify mathematical authorship, causal dependence or the complete Lean proof.
