# A human-centric analysis of the Alpöge–Claude proof of the Riemann hypothesis

Can a mathematician follow a proof with 17,374,215 lines of Lean by recognizing the jobs its ideas perform? This repository follows one fixed Dirichlet character through the original release, identifies the estimates its proof needs, and compares the operations producing them with dated mathematical literature.

**Every one of the 58 operations in the frozen historical inventory has a documented earlier mathematical ingredient.** For 48, earlier authors used the assembled operation in a comparable role. For the other ten, the evidence identifies earlier constituents; seven of those ten also have a checked local derivation at the required inputs. A theorem can be new even when a reader can recognize its techniques. Historical priority, documented influence on the authors, and the correctness of a new composition are separate questions. [Historical evidence](data/historical-evidence.csv) · [Coding rules](methods/protocol.md)

| Evidence in the frozen 58 | Locally derived | Open at audited interface | Scope corrected | Total |
| --- | ---: | ---: | ---: | ---: |
| Two or more earlier whole-operation uses | 32 | 1 | 1 | 34 |
| One earlier whole-operation use | 13 | 1 | 0 | 14 |
| Earlier constituents | 7 | 3 | 0 | 10 |

## Read the mathematics

Start with the [intuitive reading map](manuscript/reading-map.md). Can a bound obtained using many auxiliary arithmetic objects constrain the zeros of **one fixed** L-function? A favorable point, a whole interval of favorable points, and two estimates valid on the same auxiliary object have different logical force. The map shows where each distinction matters. Then follow one worked example into the [three small Lean proofs](lean/ReadingExamples.lean) or the [illustrated 59-page reading companion](manuscript/prime-sum-windows-reader.pdf). The companion is the earlier fifth-edition text; its source folios and attached archive are supplied here through the pinned formal sources. The historical verdicts below belong to the later audit.

- **Find a technique.** Open the [offline atlas](figures/atlas.html) locally. Each operation points to the junctions that use it and the cited mathematical passages. The tables contain [78 edition-labeled operations](data/operations.csv), [34 junctions](data/junctions.csv), and [133 evidence entries](data/historical-evidence.csv), including grouped notes. [Data dictionary](data/README.md)
- **Follow the formal proof.** The [original Lean project](lean/original) and [Sernau’s readable and compact rewrites](lean/shorter-editions) are complete Git submodules pinned to their studied revisions. Clone this repository and run `git submodule update --init --depth 1` to populate them. GitHub’s source ZIP omits submodule contents. [Lean verification and exact versions](lean/README.md)
- **Reproduce the analysis.** With Python 3.11 or newer, run `python scripts/verify.py` from the root. It checks the public ledgers, atlas, frozen clustering inputs, 807,003 declaration records and five published axiom lists offline. [Full replication instructions](REPRODUCING.md)
- **Audit the interpretation.** Read the [source-first backwards audit](backwards-audit/results.md), its [junction review](backwards-audit/junction-review.md), or the [research index](RESEARCH.md) for the earlier reconstructions, clustering models, counterexamples, field maps and proof-comprehension studies.

## Where the five conclusions stand

The release exports classical RH in two formulations and three Dirichlet L-function statements. Independent kernel and statement checks of the original are recorded by Andrew Sutherland. Our historical reconstruction derives the five consequences **conditional on a common prime-sum estimate**. The expanded original 66-row ledger contains 60 local derivations, five open operations and one scope correction. Of 34 junctions, 28 are locally derived and six remain open. Three additional original-source pilot operations and nine comparisons with a later rewrite are recorded separately. Seven of the nine rewrite comparisons now have a local argument at the stated inputs. [Formal verification record](https://math.mit.edu/~drew/grh/) · [Historical audit and remaining obligations](backwards-audit/results.md)

The dependency census covers the complete backwards-reachable part of the stated source-owned graph. The audit still had 803,528 declarations without an operation assignment and 8,195,353 dependency pairs without a pair-level review. Neither number counts distinct missing techniques. An exhaustive historical reconstruction requires a justified treatment of those occurrences and all essential interfaces. [Graph scope and counting rules](backwards-audit/scope.md)

![Earlier whole-operation uses crossed with local reconstruction status](figures/historical-reconstruction.png)

![Agreement between alternative clustering specifications and the populations compared](figures/cluster-agreement.png)

[Citing and credit](CITING.md) · [Reproduction and verification](REPRODUCING.md) · [Research index](RESEARCH.md) · [Reporting a correction](CONTRIBUTING.md)
