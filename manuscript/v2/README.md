# A historical precedent for every catalogued method in a proposed proof of RH

**Manuscript companion · Implementation 2 · 10 December 2026**

Can a reader follow the design of the selected argument using earlier mathematical practice? Our audit identifies two dated comparisons for each of 58 methods when indirect applications count. The [manuscript opening and worked example](report/manuscript.md) explain the finding. The [58-row comparison](report/matrix.md) lets a reviewer challenge it one operation at a time.

| Question | Result in this edition | Records |
|---|---|---|
| What is the original target? | Five exports covering zeta and Dirichlet L-functions, pinned to the 20 November release | [Statements and graph](report/graph.md) |
| How much was selected? | 255 ideas including discovery, interpretation and visualization, with 510 source comparisons | [Catalogue and 19 chapters](ideas/README.md) |
| What changed from v1? | 34 paired, 14 single and 10 component-only entries in the frozen study. The later broad test selects 82 earlier and 34 additional comparisons. | [58 methods, two uses each](methods/README.md) |
| How much has a local derivation? | 60 of 66 operations and 28 of 34 connections at their stated inputs | [100-row proof map](route/README.md) |
| What must still be justified? | Five open operations, one scope correction and six overlapping connections. All five endpoint deductions depend on a common analytic estimate. | [Twelve comparisons and remaining conditions](report/residuals.md) |
| Where are the detailed arguments? | Analytic, arithmetic and geometric derivations, finite examples, rejected substitutions and limitations | [49 technical chapters](report/notes.md) |
| How can the study be reviewed? | Claim, evidence standard, publication plan, falsification tests and reporting instructions | [Wording](report/claim.md) · [Plan](report/plan.md) · [Referee questions](report/review.md) |

## Run the offline audit

From the repository root with Python 3.11 or later, no third-party dependencies and assertions enabled, run

```sh
python -B manuscript/v2/verify.py --repo .
```

For the standalone companion, enter this directory and run `python -B verify.py`. See the [reproduction guide](report/reproduction.md) for upstream checks, source archives, stronger graph tests and interpretation. The scripts check data, arithmetic examples and declared correspondences. Human assessment remains necessary for historical fit and the mathematical arguments.

**Scope.** The [external verification files](https://math.mit.edu/~drew/grh/) concern the supplied formal proof. The historical reconstruction here is conditional. Nothing in the comparison counts establishes a new proof of RH, priority or influence. Use the [existing paper companion](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/tree/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/manuscript/v1) for the first study and its original inclusion rule.
