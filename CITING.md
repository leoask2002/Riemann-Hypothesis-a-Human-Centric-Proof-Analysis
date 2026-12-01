# Citation, credit and reuse

Cite this **analysis** by repository title, URL, and the full commit hash used. GitHub’s “Cite this repository” reads [CITATION.cff](CITATION.cff). The repository account identifies the artifact steward.

To cite the first manuscript version, use Leonidas Askianakis, *Tracing earlier techniques in the Alpöge–Claude proof of the Riemann hypothesis*, manuscript v1 (2026). Its subtitle is *A historical case study of 58 selected proof steps*. When citing its data, specify the [frozen atlas](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/tree/5368c189c53ad0b3e8dde49133a58ae754a31fa1) or the [v1 companion](manuscript/v1/) and the operation or table used.

| Contribution | Primary reference |
| --- | --- |
| Original proof and authors’ account of the collaboration | Levent Alpöge, [account of the Alpöge–Claude proof](https://alpo.ge/remark.pdf) and [formal release](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005). Credit suggestions by individual collaborators at the granularity the account supports. |
| Independent build, statement and kernel checks | Andrew V. Sutherland, [verification files](https://math.mit.edu/~drew/grh/). The small audit transcript in this repository comes from that record. |
| Project declaration graph | Proofs & Reasons, [graph and boundary description](https://proofsandreasons.io/rh-graph.html). Our analysis uses its source-owned declaration projection, which folds compiler helpers. |
| Later readable and compact formalization | [Sernau and collaborators](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207), including their README, ATTRIBUTION and NOTICE files. Its later date makes it valuable for cross-version comparison. |
| Mathematical expositions for comparison | [Rubinstein’s reading](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) and [Wang’s graph-based exposition](https://hexagonmath.org/pdf/2611.01238v1). Cite a particular mathematical passage when comparing explanations. |
| Formal dependency extraction | Jesse Alama, Lionel Mamane and Josef Urban, [Dependencies in Formal Mathematics](https://arxiv.org/abs/1109.3687). |
| Reader-oriented proof analysis | Mark Hodds, Lara Alcock and Matthew Inglis, [Self-Explanation Training Improves Proof Comprehension](https://mjinglis.github.io/files/JRME_SelfExpl_Paper.pdf). Here self-explanation motivates prompts. We did not measure a reader-performance effect. |

For a specific historical comparison, cite the primary mathematical source and page, equation or theorem listed in [the evidence ledger](data/historical-evidence.csv), alongside the audit operation ID and version. A historical parallel alone does not establish who read a work, independent discovery, or influence.

The two Git submodules retain their respective upstream authorship and terms. The rewrite includes its Apache-2.0 license and notices. The project graph, third-party papers, verification logs and source packages retain their original provenance. This repository does not apply a blanket license to them. No new license for the repository owner's original research materials has been selected in this edition.
