# Five-target result hierarchies

The three native membership CSV files together have all 648,297 source-theorem and lemma members. They can be used without installing analysis tools. A decimal package code is a path. For the direct and weighted methods, 24135 is target 2 / child 4 / child 1 / child 3 / child 5. For the transitive method a three-digit code is a leaf. The lower levels of the first two trees contain 3,125 leaves; the third contains 125. Excluded results and nonmember declarations retain their IDs in the primary database.

`target_mask` uses bits 1, 2, 4, 8 and 16 for `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re` and `LFunction_eq_zero_re_of_isPrimitive`, in this order. A value of 31 means the result lies in all five target closures.

`packages.csv`, `transitive_packages.csv` and the level summaries give exact counts, pinned source anchors, selected gateways, and per-parent objective comparisons. In a target-specific witness tree each gateway is the nearest theorem/lemma at or above the lowest common ancestor of every member. A package whose gateway equals its parent has a zero-hop gateway transition. Its members still have checked routes to their target. An owned representative in the direct trees minimizes distance to the target, then maximizes body users and breaks ties by release ID.

## Use the exact path data

`witness_trees.npz` gives the common ascending `id` column and arrays `parent`, `edge_kind` and `distance` of shape (5,807003). For target t (zero-based), the parent is the next **original release ID** toward target t. Mask 1 is type, 2 body, 3 both. Distance 127 is unreachable, parent -1 is either root or unreachable. Distances strictly decrease by one for all real witness steps. Type/body on an edge describes where the prerequisite occurs in the subsequent consumer. Every valid project declaration participating in a witness can appear as an intermediate.

```python
import numpy as np
w = np.load('witness_trees.npz')
node, t = 514633, 0  # everyCharacter to ordinary RH
while True:
    i = int(np.searchsorted(w['id'], node))
    assert w['id'][i] == node and w['distance'][t, i] != 127
    parent = int(w['parent'][t, i])
    print(node, parent, int(w['edge_kind'][t, i]))
    if parent == -1:
        break
    node = parent
```

## Reproduce from the primary data

Use Python 3.11+ with NumPy. Get the earlier SQLite database and extraction receipts from [workspace reference] . The expected database SHA-256 is `aec73f1b3024beb2e60fe1d362c97fe7eb0e9c1933875a454d4a4c4188e62875`. Put it in a `results` folder. The script below can reconstruct the three CSR inputs if they were not saved from the earlier scoring run. From a Windows developer shell compile the two included, dependency-free C# files. The Windows Framework compiler under `%WINDIR%\Microsoft.NET\Framework64\v4.0.30319\csc.exe` also works. Linux users may compile and wrap each executable using an available C# runtime and supply its executable path with `--exe` and `--localexe`.

```text
python restore_inputs.py results
csc /optimize+ /out:DistinctIntervals.exe DistinctIntervals.cs
csc /optimize+ /out:TransitiveIntervals.exe TransitiveIntervals.cs
python build_hierarchy.py --results results --work work --output output
python transitive_hierarchy.py --results results --work work --output output
python validate_and_export.py --results results --output output
python make_explorer.py --results results --output output
```

`DistinctIntervals` counts exact distinct body-referenced theorem/lemma prerequisites with last-occurrence Fenwick trees. It returns both unit weights and 1+floor(log2(1+number of theorem/lemma body consumers)). `TransitiveIntervals` propagates tile identities in the complete dependency graph to a fixed point and counts inclusive upstream theorem and lemma IDs. Both use the same bounded grid of balanced contiguous cuts. They optimize their respective objectives exactly on that grid. This constraint and the target-specific DFS order make this a repeatable family of plausible reading trees; alternative traversals and unrestricted partitions can produce different minima.
