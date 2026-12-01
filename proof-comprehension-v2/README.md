# Reading the Alpöge–Claude argument

Second edition of the Proof Comprehension roadmap (workspace edition), 23 November 2026. The mathematical text follows release `40e56bab026552e089d7afcfeff08d2defb9c005`. It concerns the classical Riemann hypothesis and Dirichlet L-functions. The source and independent verification reports give the five exact released statements. [Pinned release](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) · [MIT verification record](https://math.mit.edu/~drew/grh/)

Start with [the argument in one sitting](chapters/00-the-argument.md). Read the mathematical chapters for the mechanisms, and use the [ten-day plan](course/two-weeks.md) if you want to reconstruct them yourself. The proposed budget is 50 focused hours for a mathematician with the listed specialist background. The publication includes worked calculations and a transfer examination. Actual completion time and human learning outcomes have yet to be measured.

## The mathematical chapters

| Reading | What you should be able to explain afterwards |
| --- | --- |
| [One hypothetical zero](chapters/00-the-argument.md) | The complete route and the order in which its objects are chosen. |
| [1 · The five endpoints](chapters/01-endpoints.md) | Why conductor descent and reflection carry an imprimitive zero across the critical line. |
| [2 · The analytic engine](chapters/02-analytic-engine.md) | How the sign of a one-sided prime-sum bound and the location of a pole constrain the same derivative orders. |
| [3 · The geometric estimate](chapters/03-geometric-estimate.md) | Why a chain of length near √x enters and why the finite Fourier average leaves a remainder. |
| [3A · One family and its error budget](chapters/03a-common-family-and-error-budget.md) | Which grid, family and host must agree, and how the four errors produce 9ε. |
| [4 · The arithmetic supply](chapters/04-arithmetic-supply.md) | Where the fixed target survives the choice of primes and how a window at cutoff 401 pays for 400. |
| [4A · One budget for all finite prime sets](chapters/04a-cohomological-window.md) | Where finiteness, prime-uniformity and one simultaneous interval enter. |
| [5 · The theta periods](chapters/05-theta-period-comparison.md) | Why one scalar works for every compatible vector and which representative is changed. |
| [6 · Seven specialist inputs](chapters/06-specialist-inputs.md) | The exact role and producer of seven deep results admitted by the compressed exposition. |

The archive also includes a continuous Markdown manuscript, `proof-comprehension-iteration-2.md`, alongside this folder. The chapter headings, displayed mathematics, tables and Mermaid flowchart are suitable for a repository Markdown viewer. The HTML route chooser works in a local browser. Links to original Lean source and native Notion pages need an internet connection.

## Choosing, testing and revising a route

- [Five forward orders](course/choosing-a-route.md) and the [interactive chooser](course/compare-reading-orders.html) show five nondominated orders among 30 feasible sequences in a pedagogical eight-unit model.
- [Final defense](course/defense.md) and [separate scoring key](course/answer-key.md) give ten changed cases and 50 scored criteria. Keep the key closed until after the defense.
- [The six editorial passes](review/editorial-passes.md) and [cross-reader audit](checks/independent-reading.md) show corrections and the source evidence behind them.
- [Mathematicians’ practices](methods/mathematical-practices.md), [clustering decisions](methods/clustering-in-practice.md) and [learning research](methods/learning-evidence.md) give the rationale for the selected operations.
- The 102 study decisions are available in the [complete TSV](methods/study-decisions.tsv) and three registers covering [cognition and expertise](methods/cognitive-decisions.md), [practice and interaction](methods/practice-decisions.md), and [reading and formal proofs](methods/reading-decisions.md). Of these 54 supplied an adopted design choice, 20 informed an optional choice and 28 set limits on interpretation.

## Audit and reproduction

Run with Python 3 from the unpacked directory containing this folder. The first two commands require only the standard library and the book.

```sh
python proof-comprehension-v2/checks/check_estimate_budget.py
python proof-comprehension-v2/checks/compare_routes.py
```

The [scope receipt](checks/scope-receipt.json) records the five-root closure check, and a [worked witness](checks/example-witness.json) follows the arithmetic window to the public half-plane result. The [36-row landmark table](checks/landmark-assignments.csv) retains both structural declarations outside the 34-row theorem/lemma fit. The [archive anchor receipt](checks/source-anchors.json) and [line table](checks/source-anchors.tsv) locate cited Lean lines in the authenticated release. The data files are included for inspection. To rerun external-input audits, supply the original project graph, clustering exports or release parts as applicable. Project graph and download (workspace edition) · Joined cluster results (workspace edition) · [Original split source and manifests](https://github.com/tamnd/riemann-lean/tree/af705e0d9a5904326eb0693310e36d9484df7f8f)

```sh
python proof-comprehension-v2/checks/trace_scope.py analysis/results/rankings.sqlite
python proof-comprehension-v2/checks/trace_scope.py analysis/results/rankings.sqlite --id 502037
python proof-comprehension-v2/checks/join_landmarks.py analysis landmark-check.csv
python proof-comprehension-v2/checks/verify_anchors.py --help
python proof-comprehension-v2/checks/build_edition.py
```

The full formal verification is the work reported in the original release and independent replay. This edition rechecks source locations, the scope of the project graph, worked instances and selected mathematical joins. Its two-week target is intuitive command of the entire route while treating established specialist results at their stated interfaces. It does not certify an independent reproof of every upstream theorem.
