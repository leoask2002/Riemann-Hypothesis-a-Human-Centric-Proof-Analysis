# Direct proof-reference communities

Inputs are the primary 1,063,440-declaration rankings.sqlite from the proof-mapping page and the statistical-memberships.zip from the statistical clustering page. All of the underlying reference pairs and most of the comparison metadata come from SQLite. The statistical ZIP contributes the k-means and Ward labels used for comparison.

```powershell
python prepare.py rankings.sqlite output
pwsh -File run.ps1 -OutputDirectory output
python report.py rankings.sqlite statistical-memberships.zip output
python replay.py output
```

These commands use Python with NumPy and PowerShell with its .NET C# compiler. The pipeline reads the SQLite input in read-only mode. Inputs and outputs are local. The graph stage uses a deterministic unsigned integer hash of the vertex index to order each sweep. On Windows the PowerShell executable name may be powershell instead of pwsh. The C# numeric byte files assume a little-endian platform.

A directed edge is a direct theorem or lemma body reference to another theorem/lemma, including a link also present in its type. In flow tables it points from prerequisite to consumer. Each original edge has weight one; symmetrization places the edge weight in both endpoints' adjacency rows. In principle a reciprocal pair would have weight two. In this pin there are no reciprocal pairs. Self links are absent. A vertex with no retained neighbors has no membership and gets code zero in both outputs.

The C# routine locally optimizes the usual undirected modularity with a resolution parameter. It temporarily removes each vertex and compares its existing community, adjacent communities and, where strictly better, an unused singleton. It requires strict objective improvement. It breaks ties between equally good alternatives using the lower temporary community index; equal gain with the current group keeps the vertex in place. A sweep with zero moves finishes each local stage. After aggregation, self-weights are doubled in adjacency strengths and counted once in the original edge total. A final connected-component split ensures every published group has internal paths among all members. Original project IDs break ties when sorting equal-sized communities. IDs are local to the resolution.

The all-ID ZIP contains memberships.tsv, keyed by node_id, including zeros. In the kit, profiles-g1.csv and profiles-g2.csv contain every group. Internal hub means greatest number of incident internal pairs; boundary hub means greatest number of incident crossing pairs. The lower ID breaks ties. Every ordered group pair with at least one edge has a row in flows-g1.csv or flows-g2.csv, including internal flows. Keep the original direction for queries on flow. Group size, edge direction, cross-boundary counts, and plurality source section or field profile are descriptive. A source field profile combines the earlier path-classification labels. The notebooks' field weights are not additional weights in Louvain. The ARI field comparison compares these whole categories of assigned labels, not fractional mass.

The report independently recomputes modularity, verifies every reported group is connected and re-reads every membership from the compressed TSV. The replay runs both resolutions in a fresh directory, hashes the raw and connected assignments and all logs, then checks a graph consisting of two disconnected triangles. Comparing modularity across models at fixed gamma is meaningful for this specific objective. Between different gamma values its objective changes. Five-target proof scope and sources are those of the original pinned public graph, with archive title and URL given on the accompanying Notion page.
