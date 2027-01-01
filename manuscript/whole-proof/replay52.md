# Reproduce Review 52

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay51.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |
| graph | Directory holding dag38.csv and joins38.csv from [Review 38](replay38.md), or the unpacked Review 52 archive root, which also contains joins38.csv. |

Run these commands at the Review 52 revision. The original Lean checkout and the Shore export remain external inputs. On cache misses the verifier retrieves source bytes by pinned raw GitHub URL. For an offline replay use the same cache, with each filename the SHA-256 of its raw URL.

```sh
set -euo pipefail
out=$(mktemp -d)
python -B triples52.py "$work" "$lean" "$out"
python -B screen52.py "$out" "$graph" "$lean"
python -B pins52.py "$lean" "$work/applied" "$out"
python -B status52.py "$out"
for test in middle end support expand
do
    python -B "${test}52.py"
done
for table in consumers crosswalk dates dependence facets flow joint local manifest \
             missed nodes paths pins populations provenance queue \
             recount routes shift totals triples
do
    cmp "$out/${table}52.csv" "receipts/${table}52.csv"
done
echo "Review 52 tables reproduced"
```

The archive also includes first52.csv and pair-sites52.csv at its root. [The manifest](receipts/manifest52.csv) checks their generated hashes in the same replay. The first table lists every site with at least one minimal first group. The second lists all first sites for each supplier pair. A single field can contain over 130,000 characters. When reading with Python, increase csv.field_size_limit as in [the second counting program](screen52.py). All line numbers in joint52a through joint52g refer to the consumer file. Hashes join the listed lines with LF, without an extra terminal LF.

**Reading order.** Inspect [the seven input populations](receipts/populations52.csv), [the 47 sites](receipts/missed52.csv), [the three branches of each triple](receipts/triples52.csv), [their paths](receipts/paths52.csv), [the declared source spans](receipts/nodes52.csv) and [the consumers](receipts/consumers52.csv). The [634 interactions](receipts/joint52.csv) refer to the earlier 11,755 immediate argument pairs. The same pair of suppliers may index different immediate arguments. The [local historical register](receipts/local52.csv) counts selected inferences. [The existing operation register](receipts/register51.csv) is unchanged.

Run [Review 51](replay51.md) first to regenerate the earlier comparisons and [test the fixed-residue contraction formula](witt51.md). The new count is proved in [the note on common support](support52.md) and its finite tests use only the standard library. The checks validate source identities, mathematical examples and graph calculations. They cannot verify a human attribution from a file header or certify a manuscript argument as a new Lean theorem.
