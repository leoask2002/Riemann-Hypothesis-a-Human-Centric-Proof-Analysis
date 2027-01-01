# Reproduce Review 50

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay49.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |
| graph | Directory holding dag38.csv from [Review 38](replay38.md), or the unpacked Review 50 archive root. |

Run these commands at the Review 50 revision. The original Lean checkout and the Shore export remain external inputs. On cache misses the verifier retrieves source bytes by pinned raw GitHub URL. For an offline replay use the same cache, with each filename the SHA-256 of its raw URL.

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins50.py "$lean" "$work/applied" "$out"
python -B roles50.py "$out" "$graph" "$work" "$lean"
for calc in f k st probes
do
    python -B "${calc}50.py"
done
python -B status50.py "$out"
for f in anchors changes consumers crosswalk dates extra focus gaps joint paired pairs pending pins provenance reuse routes unowned
do
    cmp "$out/${f}50.csv" "receipts/${f}50.csv"
done
echo "Review 50 tables reproduced"
```

[The verifier](pins50.py) resolves the 74 older references used in this crosswalk and the 34 new ones. It checks that both historical links in each row belong to the same repository and version. The [eight snapshot dates](receipts/dates50.csv) are recorded inputs. The [28 versioned articles](receipts/provenance50.csv) have separate checks on archived author, arXiv version, retrieval date and file digest. [The digest register](receipts/pins50.csv) includes 426 note and range pairs at 361 distinct URLs across 165 files. The cutoff is 20 November 2026.

Each of the 85 new [routes](receipts/routes50.csv) needs a direct value edge to a declaration on all five paths. K07 already has a [route](receipts/routes49.csv). The [full list](receipts/consumers50.csv) retains type references and auxiliary declarations. The [other 37 observations](receipts/unowned50.csv) are checked for raw constants in their line ranges. The verifier replays the [eleven priority meetings](priority26.md), including J18's separate downstream consumer.

[Role checks](roles50.py) compare 513 manual [readings](reads50.csv) to raw references and the original declarations. Line anchors carry their own hashes. [Shared assumptions](receipts/joint50.csv) distinguish extraction of a field, receipt of a separate input and cases without an identified selection. A textual marker cannot by itself establish necessity. The check for tuple unpacking uses seven named consumers. Inclusion in the reduced graph is checked separately from raw references.

[Counting](status50.py) compares the frozen [four-file observations](blind48.csv) and [earlier alignment](receipts/alignment48.csv) against the three judgment tables. A line address ending in #L2 refers to the first data record. The [reuse table](receipts/reuse50.csv) gives the earlier and current grades at their respective scopes. [The comparison ledger](receipts/crosswalk50.csv) remaps 20 earlier applications to current targets and consumers, then appends all 34 new comparisons. [The denominator tests](receipts/gaps50.csv) keep all earlier populations and add the 85 overlaps and the disjoint union with the 25 earlier candidates. Application and role judgments remain reviewable inputs.

[The coefficient test](f50.py), [polynomial expansion](k50.py), [local host test](st50.py) and [primitive counts and four-square cancellations](probes50.py) use finite exact calculations. Their domains are described in the three notes. Checks on larger algebraic classes are distinguished from tests under the caller's hypotheses. No command here rebuilds the full Lean development, establishes historical independence or verifies completeness.
