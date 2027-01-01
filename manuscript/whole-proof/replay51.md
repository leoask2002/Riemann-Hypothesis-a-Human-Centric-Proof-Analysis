# Reproduce Review 51

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay50.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |
| graph | Directory holding dag38.csv and joins38.csv from [Review 38](replay38.md), or the unpacked Review 51 archive root, which also contains joins38.csv. |

Run these commands at the Review 51 revision. The original Lean checkout and the Shore export remain external inputs. On cache misses the verifier retrieves source bytes by pinned raw GitHub URL. For an offline replay use the same cache, with each filename the SHA-256 of its raw URL.

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins51.py "$lean" "$work/applied" "$out"
python -B id51.py "$out" "$work" "$lean"
python -B roles51.py "$out" "$graph" "$work" "$lean"
python -B sets51.py "$out" "$graph"
python -B twist51.py "$lean" "$work"
for test in squeeze tensor witt last pole
do
    python -B "${test}51.py"
done
python -B status51.py "$out"
for table in arity breakdown crosswalk dates delta dependence examples gaps higher \
             ids local members models newsets pairs pins provenance reads-lines \
             references register repeat roles routes solo-lines typeonly
do
    cmp "$out/${table}51.csv" "receipts/${table}51.csv"
done
echo "Review 51 tables reproduced"
```

**Source inputs.** The [historical verifier](pins51.py) compares 254 note and line-range pairs, 218 distinct URLs and 145 file hashes in [the digest register](receipts/pins51.csv). It checks snapshot date, attribution as recorded in six [versioned manuscripts](receipts/provenance51.csv) and their retrieval dates and digests. [Snapshot dates](receipts/dates51.csv) are recorded inputs. The pinned reader's historical-evidence table is included at data/historical-evidence.csv. All nine [target routes](receipts/routes51.csv) and the [eleven priority routes](priority26.md) use the pinned release.

[Reader reconciliation](id51.py) uses the original compressed declaration inventory in backwards-audit/rh-backwards-audit.zip, the frozen example subset in backwards-audit/explicit-pairs.csv, and three reader tables in data. It rebuilds the [owner lookup](receipts/ids51.csv), [all candidates](receipts/members51.csv), [examples](receipts/examples51.csv) and [reference modes](receipts/references51.csv). Use the reader ID as the key to the first table, then take the kernel ID into the graph. The two ID namespaces differ.

**Graph.** The [input verifier](roles51.py) reloads the 1,441 hashed spans. It checks all 3,498 internal value edges, the [657 additional type references](receipts/typeonly51.csv), the older judgments including the Review 50 correction, and the two batches of new line digests for [multiple](receipts/reads-lines51.csv) and [single](receipts/solo-lines51.csv) inputs. The six reading files are hand assessments. Line references and theorem tokens make them auditable without certifying their interpretation. [The pair register](receipts/pairs51.csv) keeps a pointer to the earlier record. The input roles are ordered as they appear there. [The breakdown](receipts/breakdown51.csv) sorts the two roles before counting.

[The higher-order test](sets51.py) checks the DAG and join table against the earlier digests. It runs the minimal-set calculation, independent clique test, inclusion-exclusion, enumeration of triples and direct exhaustion of the repeated sets. [An empty result](receipts/newsets51.csv) with its header is expected for the search for larger minimal sets. The size table uses exact integers. Open it as text or use arbitrary precision to preserve them.

**Historical and mathematical tests.** [Reconciliation](status51.py) groups 21 comparisons by original scope, retains the 297 identifiers and checks every first and second gap. It adds a separate selected sample of five local inferences. [The dependency table](receipts/dependence51.csv) includes two comparisons of A13 against its earlier sources. [Twists and missing references](twist51.py), [the height bound](squeeze51.py), [multilinear powers](tensor51.py), [the local contraction](witt51.py), [reciprocity](last51.py) and [the pole test](pole51.py) have different assumptions and finite domains. Their articles give those limits. The reproduction regenerates **25 tables**. It does not compile the Lean project, certify the provenance of an idea or prove historical completeness.
