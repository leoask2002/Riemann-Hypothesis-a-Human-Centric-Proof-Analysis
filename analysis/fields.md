# Source-field crosswalk

The unit is one source path or one explicitly supplied declaration. Labels are coarse source-context tags. The four reviewed exceptions are recorded under `REVIEWED` in `fields.py`. The curated project and Mathlib component tables are separate. A recognized child outranks a broader ancestor. A module with two labels contributes exactly 1/2 to each. All other modules contribute exactly 1 to a single subject, `Proof engineering`, or `Unclassified`. Raw field names are original project metadata only when they appear under `evidence`; the human-facing field names, their weights, and their MSC cross-references were chosen for this study.

The release-root label for `lean/src/Main.lean` and `lean/src/Statements.lean` requires that exact corpus context. A bare `Main`, name such as `goal1`, or opaque unclassified leaf cannot establish a field. When a verified dataset supplies only paths relative to the release's `lean/src/`, prepend that prefix to use the two reviewed entry-file rules.

```python
from fields import classify, classify_detail

weights = classify("GroundTheory.FunctionField.WeilDifferential")
evidence = classify_detail("lean/src/Lemmata/GeneralBFact/Imports.lean")
```

The CLI reads UTF-8 plain paths, one per nonempty line, or a UTF-8 TSV with a header. It streams one row per input/field pair and retains repeated input rows, making one declaration per line a valid input. For a module census supply distinct module paths. `numerator` and `denominator` are integer weights independent of display precision.

```sh
python -B analysis/fields.py paths.txt
python -B analysis/fields.py inventory.tsv --column file
python -B analysis/fields_inventory.py
python -B analysis/fields_inventory.py path/to/files.sha256
python -B analysis/fields_test.py
```

The census script can stream only the pinned metadata manifest or read an identical local copy. It verifies the byte count and Git blob SHA before reporting totals. `fields_release_summary.json` records the complete output. Of 175,187 source files, 160,009 inherit a directory topic, 23 match a leaf, and 4 use individually inspected source. Five are build support and 15,146 are unclassified. No Mathlib file is present in this release-file count. The `Development.AbelianVarietyTheory` ancestor alone drives 99,166 assignments. These shares describe repository organization and granularity, without validating the subject of every theorem or allocating credit.

Primary references: [release manifest](https://github.com/tamnd/riemann-lean/blob/af705e0d9a5904326eb0693310e36d9484df7f8f/manifests/files.sha256), [MSC2020](https://msc2020.org/MSC_2020.pdf), user's field database (workspace edition), coursework terminology (workspace edition).

## Declaration field flow, section heat and premise profiles

After `score_graph.py` has produced `analysis/results/rankings.sqlite`, `offsets.npy` and `dest.npy`, run:

```sh
python -B analysis/fields_flow.py
python -B analysis/fields_premises.py
```

Both programs read the primary rankings database without modifying it. Results go to `analysis/fields_output/`. They use NumPy. The static field figure also uses ReportLab and pypdfium2; the two generated HTML views are self-contained and require only a browser. The field-flow CSV includes every cell in seven directional views and the exact JSON stores integer quarter units. Section summaries have up to six populations. Heat uses the global score from the primary ranking, so heat values retain one baseline when filtering to a cone or theorem-kind nodes. Both scope-specific node-mass sums and edge-mass sums are reconciled to the primary graph.

The second profile TSV inside `all-declaration-premise-field-profiles.zip` contains one row for each of 1,063,440 original IDs. It stores the number m of distinct incoming premises, one or two equally weighted own-field codes, and integer half-units for the incoming fields. An empty row has zero premises and a dash, with an undefined percentage. Every nonempty row sums to 2m. For this data the uncompressed table has SHA-256 `781861744d913e0d995f3ddd743be5f264825306582d6edb0863ab9e245ef00b`. ZIP container timestamps may differ on regeneration while the table bytes agree. The original release has coarsely named folders, so tags shared among neighbouring declarations may describe the same broad source context without revealing its narrow mathematical topic.
