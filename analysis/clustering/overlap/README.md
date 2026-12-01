# Reading the overlap data

All IDs refer to the source-owned Proofs & Reasons projection of publication commit 40e56bab026552e089d7afcfeff08d2defb9c005. Tables contain 818,755 theorem/lemma nodes and use 1,699,281 distinct internal body-reference pairs between them, including pairs also used in a type. A compiler-inserted argument in a term can yield a body reference. The direct filtered graph does not lift paths across omitted definitions, structures or other non-theorem declarations. A zero context records missing evidence in this particular projection.

## Using the data

Download theorem-contexts.zip, overlapping-families.zip and theorem-source-index.zip to one directory. Extract only lookup.py from the reproducibility kit. Python 3.11+ standard library is sufficient for lookup. Run:

    python lookup.py . --node 1022210
    python lookup.py . --family 197142

theorem-context.tsv gives each theorem ID's incoming premise and outgoing user classes. Row zero of each class table represents every empty set in that direction. Empty contexts do not count as exact matches. Other class IDs represent identical ordered lists of prerequisite or consumer IDs. Identical-class pairs are represented by joining on the same positive class ID. Each cross-class file represents every pair in the Cartesian product of two distinct classes. The two directional class spaces and the family ID space are independent. A and B within an individual neighbor file are unordered.

Each neighbor table records the common and union cardinalities and masses. For the unweighted table the criterion is 10 × intersection ≥ 7 × union and at least two shared IDs. For the separate weighted table it is shared IDF mass ≥ 0.70 × union IDF mass and at least two shared IDs. IDF = 1 + log((1 + 818755)/(1 + number of theorem heads containing the feature)). All pairs meeting either threshold are covered in that table. Threshold 0.85 is obtainable directly from the files. Direction-specific class pairs with one common singleton and both contexts identical have score 1 and appear in the exact class tables.

community-membership.tsv maps a premise class to all qualifying recurrent two-premise motifs. Each family requires at least three theorem members spanning at least two distinct full premise classes. families-with-weights.tsv gives both anchor IDs, support and distinct class counts, cosine, strength, lift and Jaccard. strongest-family.tsv lists every eligible proof, the number of memberships, and its top two family IDs (zero means absent). Any family can be expanded through the premise class and checked against both of its anchor theorems. The source index maps theorem IDs to names, source locations, and five-target masks; combine with paths.tsv to resolve file IDs. A line of zero means the upstream graph has no source coordinate.

## Reproduction

Restore the full read-only rankings.sqlite database from the linked full-graph Notion page. From the directory containing the scripts, execute the commands in the order shown. Python requires numpy and pandas, and PowerShell 7 with its C# Add-Type compiler runs the context joins. If offsets.npy, dest.npy and edge_kind_mask.npy from the same graph run are present alongside rankings.sqlite, the first step reads the arrays for speed. Otherwise the script extracts the same ordered contexts directly from SQLite.

    python contexts.py PATH_TO_DATABASE_DIRECTORY out
    pwsh -File join.ps1 -OutputDirectory out
    python validate_and_rank.py PATH_TO_DATABASE_DIRECTORY out
    python publish_data.py PATH_TO_DATABASE_DIRECTORY out

The checks rederive every reported neighbor score and pair multiplicity, compare sampled neighbor sets against an independent direct posting search, inspect all recurring-family incidence rows and reconcile all support totals. Source locations identify the elaborated declaration, not a point in the history of the manuscript. Float scores in the TSV data are stored for reading; integer counts govern ordinary Jaccard membership.
