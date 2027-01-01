# Can a first combination be invisible to every pair?

**Within the 81 selected suppliers on the five pinned value graphs, no.** Every set of at least two suppliers reaching a declaration for the first time there contains a pair that first reaches it there. This statement concerns co-occurrence in kernel references. It gives no bound on the number of mathematical choices that must work together.

For example, if three inputs reach respectively $\{a,b\}$, $\{a,c\}$ and $\{b,c\}$, no pair is new at their consumer. Yet the triple meets there for the first time. A method used on another proof has to test for this possibility. The [calculation](sets51.py) includes this example as a negative control.

## Proof on the selected graph

Use the [1,441-node graph from Review 38](meeting38.md). At a declaration $c$, let $U$ be its set of reachable suppliers, computed from the inputs upward. Take the supplier sets of its immediate inputs as blocks. If $c$ is itself a supplier, add the singleton $\{c\}$ so that its meeting with an earlier supplier is counted. Delete duplicate blocks and blocks contained in others. Write the remaining blocks as $B_1,\ldots,B_t$.

A set $X\subseteq U$ of size at least two first meets at $c$ precisely if no $B_i$ contains it. Indeed any path continuing upstream from $c$ starts at one of those inputs, and a singleton cannot contain $X$. Thus $X$ must hit every complement $U\setminus B_i$. Start with the empty set. For each complement, keep sets that already hit it, extend each unhit set by each element of that complement, and discard strict supersets. Induction gives the minimal hitting sets after each step. Every hitting set of the enlarged family contains a previously minimal one, with at most one new element required for the extra complement.

[At every one of the 74 sites](receipts/higher51.csv) where a new set is possible, every minimal hitting set has size two. The resulting 3,294 pair and site records agree individually with the archived list for all 3,240 pairs. The 330 selected pairs in [the interaction reading](receipts/all-pairs42.csv) have **immediate inputs** as endpoints. The 3,240 here have **suppliers** as endpoints. A single input can stand for many suppliers.

**Second test.** Join two suppliers by an undirected edge when some one input already reaches both. A set without a new pair is a clique. Such a set can meet for the first time only if some maximal clique is contained in no input. We computed adjacency directly from the blocks and enumerated maximal cliques by the Bron–Kerbosch algorithm. They agree with the maximal blocks at each site. This property is called conformality. A separate enumeration of triples checks the counts below.

## Counting all sizes

The number of size-$j$ first meetings at $c$ is
$$
 { |U| \choose j} + \sum_{\varnothing\ne I\subseteq\{1,\ldots,t\}}
 (-1)^{|I|}{|\bigcap_{i\in I}B_i|\choose j}.
$$
This is inclusion-exclusion for sets contained in some block. The [size table](receipts/arity51.csv) keeps one incidence per set and site. Every set reaches every export. Descending into a covering input whenever possible eventually produces a first site, since the graph is finite and acyclic.

| Size | Distinct supplier sets | First incidences | Extra incidences |
|---|---:|---:|---:|
| 2 | 3,240 | 3,294 | 54 |
| 3 | 85,320 | 85,397 | 77 |
| 4 | 1,663,740 | 1,663,798 | 58 |
| 5 | 25,621,596 | 25,621,624 | 28 |
| 6 | 324,540,216 | 324,540,224 | 8 |
| 7 | 3,477,216,600 | 3,477,216,601 | 1 |
| 8 through 81 | Each binomial count | Same | 0 |

**Direct check on repeats.** A set first appearing at two sites must lie in their common reach. If that intersection is inside an input at either site, the site pair is impossible. Only 31 site pairs survive, with intersections of size at most seven. Exhausting their subsets yields [181 repeated sets](receipts/repeat51.csv), 172 with two sites and nine with seven. This accounts for all 226 extra incidences over $2^{81}-82$ distinct sets. The seven-element repeat occurs at 1190302 and 1197376. The four-element set $\{1075300,1143646,1161371,1161391\}$ appears at seven sites, including 1182353. Several sites locally skip a component. A repeated reachable set says little by itself about repeated mathematical work.

## What happens if the input rule changes?

The [sensitivity table](receipts/models51.csv) recomputes reach from scratch and retains sites connected to an export. [Every changed pair and site](receipts/delta51.csv) is recorded. All models keep the same 1,441 candidate declarations. None expands the graph to outside endpoints.

| Edges allowed | Edges | First sites | Distinct pairs | Pair incidences | Triples with site multiplicity |
|---|---:|---:|---:|---:|---:|
| Original value graph | 3,498 | 74 | 3,240 | 3,294 | 85,397 |
| Include internal type references | 4,155 | 76 | 3,240 | 3,295 | 85,398 |
| Omit locally unused | 3,266 | 74 | 3,240 | 3,294 | 85,397 |
| Also omit local type and nested roles | 2,846 | 84 | 3,160 | 3,226 | 82,248 |

* The 657 [type-only references](receipts/typeonly51.csv) change thirteen pair incidences to fourteen others. Merely comparing the net increase of one would miss this turnover.
* Removing the 232 locally skipped inputs changes 47 declarations' supplier sets while preserving the entire pair and first-site list.
* The strongest deletion loses 1363851, VanishOrdL, at all five exports. [The sole retained value reference](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SphericalDecomposition/SphAtTw.lean#L16-L34) at 1378855 uses this definition in the proposition. Treating every such role as dispensable loses the entire supplier and therefore 80 pairs.

No larger minimal set appears in [any of the four tests](receipts/newsets51.csv). An empty data section in that table means the search found none. The deletions are graph experiments. They do not certify that a Lean proof would survive editing the inputs.

## What still requires reading

The [role register](receipts/roles51.csv) gives one local judgment on each value edge. The [pair register](receipts/pairs51.csv) joins the two roles at each consumer. Of the 11,755 pairs, 1,027 have at least one locally skipped input. Including type and nested roles brings this to 5,044. A pair of role labels cannot tell whether the two uses require the same object, conflicting choices, or an order of application. Only 330 pairs in this particular inventory have a dedicated interaction reading. The other 11,425 still need substantive screening, together with [other projections of the five paths](meeting38.md).
