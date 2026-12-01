# The visual proof of classical RH and Dirichlet GRH

Iteration 3 of Proof Comprehension (workspace edition), 24 November 2026. Open the standalone file **proof-comprehension-iteration-3.html** next to this folder. It contains the entire visual edition with mathematics, diagrams and the interactive workbench. Its external source citations require internet access. The accompanying Iteration 2 ZIP contains the longer specialist derivations and the extended course.

## Read or rehearse

1. [Follow one hypothetical zero](chapters/01-one-zero.md). Learn what each of the two branches has to supply.
2. [Grant the windows and derive the contradiction](chapters/02-analytic-windows.md). Track the real sum and the same orders of differentiation.
3. [Build the arithmetic window](chapters/03-arithmetic-window.md). Keep the target fixed while the auxiliary data vary.
4. [Match the geometry with the arithmetic](chapters/04-geometric-comparison.md). Recover a common fixed-level bound including the discarded characters.
5. [Derive the five statements](chapters/05-five-conclusions.md). Track the conductor, inverse character and ζ exclusions.
6. [Reconstruct the argument](chapters/06-reconstruct.md). Use the [interactive workbench](figures/change-a-condition.html) after answering. The [scoring key](review/solutions.md) is separate.

The [specialist atlas](review/specialist-witnesses.md), [comparison with other long proofs](review/reading-and-benchmarks.md), [coverage audit](review/coverage.md) and [revision history](review/revisions.md) open different questions. The first pass is intended for a reader familiar with advanced number theory and analysis. On a cross-specialty reading, open the linked definitions and specialist contracts at the first unfamiliar term. Human mastery and time to completion have not been measured.

## What the bundle includes

The project graph export contains 807,003 declarations in the union of the five targets. The source-location lookup handles five declarations created by a command. The raw study and method crosswalks preserve the original findings and give their specific relevance to this visual edition. The 27 mathematical obligations have source locations in the TSV. The separate junction paths give actual graph edges for selected named pairs.

- [Five exact cones](checks/cone-receipt.json) and [full compact declaration index](checks/scoped-declarations.tsv.gz)
- [Generated declarations](checks/generated-locations.json) and [name/ID lookup](checks/lookup_declarations.py)
- [Mathematical obligations](checks/obligations.tsv) and [named dependency paths](checks/junction-paths.json)
- [Source citation receipt](checks/source-anchors.json) and [source lines](checks/source-anchors.tsv)
- [Study decisions](checks/study-crosswalk.tsv) and [method decisions](checks/method-crosswalk.tsv)
- [Rendered book and browser QA receipt](checks/reader-qa.json)

## Reproduce the checks

The compressed index and name lookup work offline with Python 3. Run these commands from the directory containing this folder.

```sh
python proof-comprehension-v3/checks/lookup_declarations.py --id 733313
python proof-comprehension-v3/checks/verify_cones.py analysis/results/rankings.sqlite
python proof-comprehension-v3/checks/junction_paths.py --help
python proof-comprehension-v3/checks/verify_anchors.py --manuscript proof-comprehension-v3 --parts analysis/data --prior-inventory analysis/source_audit --output proof-comprehension-v3/checks
```

Recomputing the full graph and source checks requires the original read-only graph and the 14 source archive parts. Scientific figures were generated with ReportLab. The offline HTML builder uses pinned Mermaid 10.9.3, KaTeX 0.16.22, marked, Playwright and Chrome. Its source and receipts remain in the checks folder. Source pin: `40e56bab026552e089d7afcfeff08d2defb9c005`. Project graph (workspace edition) · [Original archive parts and manifests](https://github.com/tamnd/riemann-lean/tree/af705e0d9a5904326eb0693310e36d9484df7f8f) · [Formal release](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) · [Independent formal verification](https://math.mit.edu/~drew/grh/)

All substantive proof steps in the explanatory spine are mapped to their source obligations. Each stated specialist lemma retains its own proof in the formal release. The figure examples illustrate mechanisms on selected values. They do not replace the universally quantified results.
