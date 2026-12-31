# Reproduce the five-path inventory

Run from the repository root in a fresh working directory for outputs. These commands read the pinned release, the archived declaration inventory in this repository and the [Shore v0.2.1 dataset](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1). The three hashes are pinned in [paths.py](paths.py). The calculations here used Python 3.12 on Linux with 16 GB of RAM. Enable assertions. Keep the source and results in separate directories.

```sh
set -eu
work=$(mktemp -d)
python3 -m venv "$work/venv"
. "$work/venv/bin/activate"
python -m pip install duckdb==1.4.4 numpy==2.3.5 pandas==2.2.3 scipy==1.17.0
git init -q "$work/lean"
git -C "$work/lean" fetch --depth 1 https://github.com/leanprover-community/riemann-hypothesis.git 40e56bab026552e089d7afcfeff08d2defb9c005
git -C "$work/lean" checkout --detach FETCH_HEAD
out="$work/out"
mkdir "$out"
for f in constants.parquet edges.parquet decls.csv.gz
do
  curl -fLsS -o "$work/$f" "https://github.com/james-shore/rh-proof-dependencies/releases/download/v0.2.1/$f"
done
p=manuscript/whole-proof
python -B "$p/history.py" "$out"
python -B "$p/junctions.py" "$out"
python -B "$p/source.py" "$work/lean" "$work" "$out"
python -B "$p/paths.py" "$work" "$out"
python -B "$p/bridge.py" "$work" "$out"
python -B "$p/review.py" "$work" "$out"
python -B "$p/check_uses.py" "$work/earlier" "$out"
python -B "$p/g31.py"
python -B "$p/arithmetic.py"
python -B manuscript/v2/route/verify.py --src "$work/lean/src"
cp "$work/constants.parquet" "$out/"
for f in source.json paths.json bridge.json review.json common.csv legacy-exceptions.csv
do
  cmp "$out/$f" "$p/receipts/$f"
done
python -B "$p/lookup.py" "$out" d:1063432 4
python -B "$p/lookup.py" "$out" 1484705 4
python -B "$p/lookup.py" "$out" d:514632 1
```

The first lookup reports that the zeta proposition is outside the nonvanishing export. The second shows a shared arithmetic helper reaching that same export through its type. The third gives a path from the Galois row consumer to the first zeta export. Each line displays the remaining distance, kernel ID, name, owning command if available and the way the next consumer refers to it. A block step records a package dependency. A path alone cannot certify a mathematical use.

## Reading the output

- `paths.parquet` has one row per kernel constant, joined to `constants.parquet` on `id`. Suffixes 1, 2, 4, 8 and 16 follow the five exports in source order. A missing distance or successor is −1. The via bits are 1 type, 2 value, 4 literal, 8 quotient and 16 block. Each pointer lowers the corresponding root distance by one. The traversal uses the published [block convention](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/docs/dataset.md). It compares the reconstructed masks and minimum distances to the published labels for every constant.
- `declarations.parquet` retains the original ID, nearest original consumer, pilot status, file, position, second command span, main constant ID if available, owned mask, comparison and single-constant supplier. Join on `main_id` for a direct lookup. A private name loses only the exact module-specific private prefix when matching within a file. Shared helpers stay in the kernel data. The command owner may itself be absent. `projection-differences.csv` preserves every discrepancy. See the [original projection](../../backwards-audit/replay-guide.md) for its distinct pair convention.
- `files.csv` has the Git blob and SHA-256 for each Lean file. All release files, the toolchain and lockfile were checked against the Git tree. `markers.csv.gz` records 1-based lines and byte columns for selected lexical forms across the whole release, including unreachable files. Comments and quotations may contribute matches. A term without those forms is invisible to the scanner. These are work locations only.
- `relays.csv` and `suppliers.csv` preserve the one-constant body rule, source spans, older classifications and terminal suppliers. The tree-size and reference-count rules follow the [export parser](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/tools/export-parse/src/main.rs#L93-L137). `legacy-exceptions.csv` and `review.json` retain the rejected old proposals. `common.csv` enumerates the bounded common cases. Endpoint IDs and typed consumer sets are checked against [endpoints.csv](endpoints.csv).
- `history*.csv` follows the [historical codebook](history.md). `anchor-spans.csv` adds verified command bounds. `junction-search.csv` carries two manually selected leads for each of the 34 combined tests. Compare the actual inference at the source with the proposed transfer and first missing condition. A grade at the supplying operation does not propagate to the junction. J05 originally selected two references to the same publication. A11 slot 2 supplies another comparison. Distinct addresses do not establish separate derivations.
- [check_uses.py](check_uses.py) downloads only the eight immutable public source revisions listed in [applications.csv](applications.csv). It checks hashes, cited identifiers and both ends of the project spans. Authors, dates and interpretations require reading the source and commit records. An archived journal locator is kept separate from a fresh inspection of that paper.
- The [G31 calculations](g31.md) and [arithmetic checks](arithmetic.md) use exact integer or rational arithmetic. They test specific consequences of the hypotheses. The full Lean proof was not recompiled.

Use the original graph database for any proposed change to its edge denominator. A direct download of that input was unavailable during this replay. We used the checked-in declaration shards and explicit pair register and obtained a separate complete kernel export. The two graphs retain different units and different rules for shared auxiliaries.
