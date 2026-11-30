# Specification and review rules

## Target and version

The audit roots are the five declarations in the original Alpöge–Claude release of 20 November 2026, commit `40e56bab026552e089d7afcfeff08d2defb9c005`. Their names, positions and project graph IDs are fixed below. All later examples belong to a versioned supplement. Sernau’s readable and compact projects at `72fead102f663d5c7a407964a13dc0cf9d977207` are separate comparison routes. Their equivalent export statements do not make their internal arguments interchangeable. [Original Main.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L12) · [Sernau readable](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh) · [Sernau compact](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact)

| ID | Exact exported declaration | Main.lean |
| --- | --- | --- |
| 1022210 | `riemannHypothesis` | 4 |
| 1022211 | `riemannZeta_eq_zero_re` | 6 |
| 1022212 | `LFunction_ne_zero_of_half_lt_re` | 8 |
| 1022213 | `LFunction_eq_zero_re` | 10 |
| 1022214 | `LFunction_eq_zero_re_of_isPrimitive` | 12 |

## Structural scope

The compiled project projection records a constant in the elaborated type, in the value or proof body, or in both. An edge is prerequisite to consumer. The backward traversal starts with the consumers. A definition, abbreviation, instance, constructor owner or other non-theorem vertex is traversed like a theorem. Its role may be a type boundary, implementation or substantive mathematical transformation, subject to inspection. Compiler-generated helpers, fields and constructors are folded into their source owner in the publisher's data. The coverage claim is for that projection. It does not count the folded helpers individually.

Lean core and imported Mathlib constants are outside the finite graph denominator. A mathematically critical theorem remains an interface to document, whether implemented here, hidden in a folded helper or imported from a library. To count a delegated theorem as historically supplied, state the exact theorem and dated primary location, the specialization and normalization, the hypotheses discharged at this use, and the conclusion the consumer needs. A library module name, an external certificate or a historical author citation by itself leaves that semantic obligation unverified. The independently checked formal exports provide assurance about the original Lean statements. This audit replays dependency data, never claims a new kernel run. [Graph data and extraction conventions](https://proofsandreasons.io/rh-graph.html) · [Independent original comparison and kernel reports](https://math.mit.edu/~drew/grh/)

## When two steps are one operation

Use the input, transformation and output contract at the actual consumer. Merge repeated uses only when the same derivation passes each substitution, with the same effective hypotheses and maintained invariants. Retain every occurrence and its own downstream role. Split operations if one has a different quantifier order, coefficient or character restriction, sign, estimate strength, selected object, local normalization or exceptional case. A common host, new cancellation, change of scale or gain purchased by a quantitative loss needs an explicit join whenever the conversion entails a separate inference. Pure definitional transport can be recorded as such once its source and compiled reference agree.

The five entry wrappers are a checked syntactic forwarding and projection batch. In particular two wrappers use the identical producer `rhOfAll`, with their public proposition labels and export roles preserved. The replay also tries an exact lexical alias fingerprint. It accepts only theorem or lemma declarations with an identified one-line source owner, a bare proof token, a single compiled project body supplier, the same single compiled project proposition dependency in both declared types, and matching proposition names at both source locations. Accepted members preserve the supplier reference and named proposition dependency, including the type/body distinction. The replay does not recover implicit arguments, imported elaboration or definitional reductions from the graph. The exception file lists candidates that failed the check. Broader grouping by field, source path, centrality or dependency shape proposes candidates only. The narrower batch never turns similarity into semantic evidence for unrelated edges.

## Criteria for a historical and mathematical disposition

Preserve the fifty-eight cards and their historical-use bins. Keep original additions and Sernau-only comparisons in visible cohorts. A direct historical result resolves an exact scope only after the hypothesis and output check. A checked composition requires every bridge, substitution or estimate to be explicit. Constituent precedent records earlier ingredients with any missing combination specified. Separately record author credit and documented reliance. The 20 November 2026 release is the strict historical cutoff for both comparisons. Later Lean and prose may locate a target or an earlier source. They do not earn historical credit.

Some labels apply to different units. A resolved local step can consume an open premise. An example pair records the occurrence of one operation. It does not certify the other prerequisites of its consumer. An edge with unclassified semantics is a review obligation even when its endpoints have names in the method register. Structural traversal can be exhaustive while semantic assignment remains very far from exhaustive.
