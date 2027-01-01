# Reproduce Review 46

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay45.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |
| graph | Directory containing dag38.csv from the Review 38 replay, or the root of the extracted Review 46 archive. |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins46.py "$lean" "$work/applied"
python -B hs46.py "$out" "$graph" "$work" "$lean"
for f in bindings slices inside roles paired pending
do
    cmp "$out/${f}46.csv" "receipts/${f}46.csv"
done
for calc in period dual integer prime field scalar scalarcheck
do
    python -B "${calc}46.py"
done
python -B status46.py "$out"
for f in changes crosswalk priority gaps
do
    cmp "$out/${f}46.csv" "receipts/${f}46.csv"
done
echo "Review 46 tables reproduced"
```

[pins46.py](pins46.py) verifies the [two snapshot dates](receipts/dates46.csv) against the cutoff and checks the dates, author labels, arXiv versions and file digests against pinned archive metadata. The [source table](receipts/pins46.csv) has 306 note/range entries for 222 distinct line URLs and 97 distinct file hashes. The original proof checkout and existing cache supply the bytes. Historical cache misses use the corresponding raw GitHub revision. The script rebuilds both body-reference arms for eleven rows and checks the consumer spans and five-root masks. For J18 the receiving theorem is one further step.

[hs46.py](hs46.py) checks the graph digest and original Lean spans, matches written theorem names against body references, then computes the retained steps twice. Its shared_outputs column on [paired46](receipts/paired46.csv) lists the common return indices for pairs of applied theorems at hsChain. Disjoint means no shared output by this local test. Outside test covers every other role or consumer. The type roles record the identifiers of the theorems whose types refer to the given definition. The test cannot detect all mathematical equivalences.

[The scalar certificate](scalar46.py) uses exact integer signs for enclosures, checks adjacent fractions and excludes the surviving integer candidates. [A second implementation](scalarcheck46.py) tests rational examples directly. [Period](period46.py), [duality](dual46.py), [integer](integer46.py), [prime](prime46.py) and [field](field46.py) check the finite identities and examples explained in their companion notes. The mathematical proofs specify which results rely on cited inputs.

[status46.py](status46.py) preserves the prior grades and reconciles the current gaps from the earlier registers. Ten regenerated tables are compared byte for byte. The snapshot dates, archive metadata table and digest register are inputs to the source check. This replay does not rerun the full Lean project, prove independence of any pair or establish historical completeness.
