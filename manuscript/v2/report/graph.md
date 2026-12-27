# Reading the dependency graph

## Start from the five statements

The [original declarations](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L12) refer to [these predicates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3-L16). Use a positive modulus in the character statements. Write σ for the real part of s.

| Public export | Human statement | Proof term | Full cut | Body cut |
|---|---|---|---:|---:|
| riemannHypothesis | Mathlib’s zeta proposition | rhOfAll | 6 | 6 |
| riemannZeta_eq_zero_re | A zeta zero away from s=1 and the negative even integers has σ=1/2 | rhOfAll | 7 | 6 |
| LFunction_ne_zero_of_half_lt_re | Every Dirichlet L-function is nonzero for σ>1/2 except for the excluded combination of the principal character and s=1 | allChi | 5 | 2 |
| LFunction_eq_zero_re | Every zero in 0<σ<1 has σ=1/2 for any character | claimAll.2.1 | 15 | 12 |
| LFunction_eq_zero_re_of_isPrimitive | The open-strip conclusion with the primitivity assumption | critAll | 8 | 6 |

The last columns count declarations reachable from each export after cutting just the proof-supplier edge 514633 → 1063436 at allChi. The full projection includes types and bodies. The body projection allows body references on every path. The union contains 27 and 23 declarations respectively. The rows overlap. The [41-edge table](../checks/endpoint-edges.tsv) marks seven type-only, 27 body-only and seven shared edges. The separate Shore extraction agrees directly on 36 named edges. The other five require assigning auxiliary proof constants to their owners. See the [endpoint derivation, §6](../notes/endpoint-appendix.md).

## Which population is being counted?

| Object | Size | Interpretation |
|---|---:|---|
| Original released Lean source | 175,187 files and 17,374,215 physical lines | Source volume in the [external verification record](https://math.mit.edu/~drew/grh/) |
| Backwards union | 807,003 declarations | Reachable from at least one export, including types |
| Body-only backwards union | 801,901 declarations | Restricted to proof-body paths |
| Clustering corpus | 798,081 usable declarations | Release-wide profile sample with its own eligibility rules |
| Focused source graph | 160 IDs by five exports | 747 positive paths including self paths, 53 nonreachable ordered pairs, and 1,479 stored witness-tree edges |
| Historical register | 58 operations | Chosen inferences with two applications under the broad rule |

A path is an assertion about the chosen directed projection. A path does not express the analytic hypotheses or prove historical influence. An absence of a path in one projection does not establish logical independence. [Graph scope](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/backwards-audit/scope.md) · [Route and paths](../route/README.md)

## Why use clustering?

Premise and consumer profiles let us ask whether distant declarations might perform a similar job. On the same 798,081 records, context versus Ward gives adjusted Rand index 0.840914 and context versus heat gives 0.664013. The context versus premises comparison uses only 526,219 jointly assigned records and gives 0.770248. The tuning silhouette and the elbow criterion need not select the same number of clusters. These scores describe agreement between partitions. Source reading decides whether the same signs and choices survive. [Frozen analysis and refit instructions](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/manuscript/v1/README.md) · [Clustering methods](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/RESEARCH.md)

## A reading sequence

1. Trace A01–A07 for the quantifiers and the fixed family. Read A08–A15 for the pole and signed-moment comparisons and A16–A21 for level change and reflection.
2. Read the arithmetic and geometry chapters of the [method register](../methods/README.md) by function. Use the [inference register](../route/README.md) to find the declarations supplying each input and the added R and J observations. These IDs are labels, not an asserted topological ordering.
3. Return to G17 and J16 at the same scale. The shared pointwise choice supplies a bound on an observable independent of the choice. Only then apply the analytic deduction.
4. To challenge one graph relation, reproduce the path with the route verifier and open each declaration at its pinned line. To challenge the mathematics, exhibit a hypothesis the input fails to deliver.

[Illustrated atlas and graph examples](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/figures/atlas.html) · [Full proof reader](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/manuscript/reading-map.md) · [Portable data and algorithms](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/REPRODUCING.md)
