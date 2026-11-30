# A human-centric analysis of the Alpöge–Claude proof

How can estimates on changing arithmetic objects constrain the zeros of one fixed Dirichlet L-function? This review snapshot follows that question from proof dependencies to mathematical operations and their historical precedents.

The original historical inventory contains 58 operations. Each has a documented earlier ingredient. For 48, the earlier literature performs the whole operation in a comparable role. Seven of the ten other operations have local derivations at their stated inputs. The independent historical reconstruction of all five endpoints remains conditional on a common prime-sum estimate. These results describe this proof and the stated coding resolution.

## Read the mathematics

- [Follow a fixed character through the proof](manuscript/reading-map.md)
- [Work through an example and its historical comparison](methods/protocol.md)
- [Browse the complete review tables](data) or download [the standalone HTML atlas](figures/atlas.html) and open it locally. GitHub’s code viewer displays its source.
- [See the section plan and release criteria](manuscript/outline.md)

## Reproduce the results

From the repository root with Python 3.11 or newer:

```sh
python scripts/review.py
```

This standard-library command validates the exported data against the frozen checksums, checks the junction-to-operation references, prints the historical-by-reconstruction cross-tabulation and regenerates the offline atlas.

For the five-endpoint graph replay install NumPy, download the [pinned public graph](https://photos.proofsandreasons.io/alp-graph/alp-declaration-graph.json.gz), then run:

```sh
python scripts/prepare_graph.py alp-declaration-graph.json.gz graph-cache
python scripts/check_graph.py graph-cache
```

The graph builder verifies the compressed input hash. The replay checks all-edge and body-only reachability and the witness-edge removal test. Allow a few hundred megabytes of working memory and disk space. See [evidence definitions and scope](data/README.md) for denominators and current limitations. [Original declarations](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean) · [Discovery account](https://alpo.ge/remark.pdf) · [Independent formal verification](https://math.mit.edu/~drew/grh/) · [Graph publisher](https://proofsandreasons.io/rh-graph.html)

## Figures for review

![Historical use versus local reconstruction](figures/historical-reconstruction.png)

![Agreement between clustering models](figures/cluster-agreement.png)

Regenerate both charts with matplotlib installed using `python scripts/plot_evidence.py`.
