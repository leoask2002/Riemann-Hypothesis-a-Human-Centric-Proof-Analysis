# A human-centric analysis of the Alpöge–Claude proof of the Riemann hypothesis

The project began with a question about reading mathematics. In a proof spanning 17,374,215 lines of Lean, how can a reader follow **one fixed Dirichlet character** while the arithmetic objects used to study it keep changing? The first place to see the difficulty is a window estimate. An upper bound at one point tells us little about the rest of the interval. An upper bound throughout the interval can rule out the positive excursion that a hypothetical zero would force. [Follow the argument](manuscript/reading-map.md#a-window-a-reader-can-test) · [Read the five precise conclusions](manuscript/reading-map.md#read-the-five-conclusions-without-changing-their-hypotheses)

## From reading the proof to recognizing its methods

We used Lean dependencies and clustering to select passages for close reading. For each passage we recorded the hypotheses, the mathematical operation, and the conclusion needed by the next step. That description made a historical question testable. Where had an earlier author used the same operation, and which hypotheses made the comparison work? [Research guide](RESEARCH.md) · [Historical coding rules](methods/protocol.md)

**All 58 operations in the original historical inventory have a mathematical ingredient documented before the proof’s release on 20 November 2026.** For 48, the literature contains an earlier use of the assembled operation in a comparable role. For the other ten, we identified earlier constituents and derived seven of the ten combinations locally at the stated inputs. The five endpoint deductions in our historical reconstruction still share a prime-sum estimate whose independent derivation remains open. [Historical evidence](data/historical-evidence.csv) · [Audit findings](backwards-audit/results.md)

This result documents how much of one AI-assisted proof a reader can understand through earlier mathematics. Choosing how to combine those techniques can itself be a mathematical contribution. For example, Alpöge credits Claude with suggesting the length of the chain of theta lifts. The precedent counts measure historical coverage at the resolution of our inventory. Assessing model originality across proofs would require evidence about the discovery process and a comparison across cases. [Alpöge’s account, p. 1](https://alpo.ge/remark.pdf)

| Evidence in the frozen 58 | Locally derived | Open at audited interface | Scope corrected | Total |
| --- | ---: | ---: | ---: | ---: |
| Two or more earlier whole-operation uses | 32 | 1 | 1 | 34 |
| One earlier whole-operation use | 13 | 1 | 0 | 14 |
| Earlier constituents | 7 | 3 | 0 | 10 |

## Read and check the argument

The [reading map](manuscript/reading-map.md) leads from the fixed character to the five exports. The [three small Lean proofs](lean/ReadingExamples.lean) isolate the logic of the window and the common auxiliary object. The [59-page illustrated companion](manuscript/prime-sum-windows-reader.pdf) develops the mathematics in the earlier fifth-edition exposition.

- **Find a technique.** Open the [offline atlas](figures/atlas.html) locally. Each operation points to the junctions that use it and the cited mathematical passages. The tables contain [78 edition-labeled operations](data/operations.csv), [34 junctions](data/junctions.csv), and [133 evidence entries](data/historical-evidence.csv), including grouped notes. [Data dictionary](data/README.md)
- **Follow the formal proof.** The [original release](lean/original) is the subject of the 58-operation inventory. [Sernau’s readable and compact rewrites](lean/shorter-editions) supply the later comparison. Both repositories are pinned submodules. Clone this repository and run `git submodule update --init --depth 1` to populate them. GitHub’s source ZIP omits submodule contents. [Editions and community guides](RESEARCH.md#companion-projects-and-how-to-read-them) · [Lean versions](lean/README.md)
- **Reproduce the analysis.** With Python 3.11 or newer, run `python scripts/verify.py` from the root. It checks the public ledgers, atlas, frozen clustering inputs, 807,003 declaration records and five published axiom lists offline. [Full replication instructions](REPRODUCING.md)
- **Audit the interpretation.** Read the [source-first backwards audit](backwards-audit/results.md), its [junction review](backwards-audit/junction-review.md), or the [research index](RESEARCH.md) for the earlier reconstructions, clustering models, counterexamples, field maps and proof-comprehension studies.

## Where the five conclusions stand

The release exports classical RH in two formulations and three Dirichlet L-function statements. Independent kernel and statement checks of the original are recorded by Andrew Sutherland. The expanded original 66-row ledger contains 60 local derivations, five open operations and one scope correction. Of 34 junctions, 28 are locally derived and six remain open. Three additional original-source pilot operations and nine comparisons with a later rewrite are recorded separately. Seven of the nine rewrite comparisons now have a local argument at the stated inputs. [Formal verification record](https://math.mit.edu/~drew/grh/) · [Historical audit and remaining obligations](backwards-audit/results.md)

The dependency census covers the complete backwards-reachable part of the stated source-owned graph. The audit still had 803,528 declarations without an operation assignment and 8,195,353 dependency pairs without a pair-level review. Neither number counts distinct missing techniques. An exhaustive historical reconstruction requires a justified treatment of those occurrences and all essential interfaces. [Graph scope and counting rules](backwards-audit/scope.md)

![Earlier whole-operation uses crossed with local reconstruction status](figures/historical-reconstruction.png)

![Agreement between alternative clustering specifications and the populations compared](figures/cluster-agreement.png)

[Citing and credit](CITING.md) · [Reproduction and verification](REPRODUCING.md) · [Research index](RESEARCH.md) · [Reporting a correction](CONTRIBUTING.md)
