# Two earlier applications free eight graded addresses

[The prior search](wider-audit.md) gave every one of 197 wider methods its own address. It could preserve a grade for at most 166. We can now preserve **174**. This change comes from two new applications and reassignment of six existing addresses. None of the 197 historical grades changes.

## How to find consequential missing evidence

[Method D55](../v2/ideas/chapters/D30-D55.md#L380-L393) proposed keeping incomparable partial plans, recording which tasks were deferred and checking the effect of a cap. We use it here for the first time in this audit to make an actual choice of sources. The [implementation](source-frontier.py#L46-L84) and its [consumer](source-frontier.py#L86-L137) postdate the proposal. It remains unverified as a method of teaching a full proof. The [older placement table](later-methods.csv) correctly records the earlier absence of a downstream run.

Use the [two original slots](receipts/wider-addresses.csv) and the [two extra leads for V08 and V09](additional-uses.csv). An address means the literal URL including any range. Issue one distinct address to each processed row or defer it. Keep three counts to maximize simultaneously.

1. How many rows have any lead?
2. How many have an address already graded as a constituent or whole match for that row?
3. How many have a whole match at their assigned address?

For each prefix keep the occupied addresses on which some future row could still draw. Plans with the same occupied set have **identical possible continuations**. A plan with all three counts at least as large and one strictly larger therefore dominates its competitor for every continuation. Keep the rest, combining ties by adding counts of ways, retaining the first slot string in lexicographic order and recording both intersection and union of deferred IDs. Distinct last choices give disjoint sets of strings. Induction proves the recurrence counts all plans attaining every undominated triple. Dropping expired addresses does not affect any future choice.

In [the computed order](receipts/source-plan.csv) the search first minimizes the number of addresses straddling the new cut, prefers more currently shared addresses and breaks ties by ID. With no cap, forward and backward searches agree on [14 attainable undominated triples](receipts/source-frontier.csv), their multiplicities and the deferred sets. The two complete optima agree with the earlier independent price bounds. Each has 64 assignments. If one row is deferred, both optimal triples require deferring **S05**. To get 174 graded addresses with at least 193 assigned rows one must defer **S05 and S06** in the original register with the two V additions. This identifies a useful place to look for sources.

[The cap test](receipts/source-beam.csv) prioritizes the three counts in the order above, then the least slot string. The exact forward search peaks at 76 states, its reverse at 26. Cap four finds a best complete plan forward. In reverse, it misses complete coverage even though it obtains 171 graded leads for 196 assignments. At cap one the two directions cover 196 and 191. The reported counts of plans and forced deferrals use the uncapped runs only.

## The two passages

Both are in the [Isabelle tutorial](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/Doc/Tutorial/document/root.tex#L36-L38) by Nipkow, Paulson and Wenzel, snapshot of 1 June 2019. They have separate application addresses. They do not give independent derivations.

**S05.** In the [attempt at transitivity](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/Doc/Tutorial/Inductive/Star.thy#L65-L114) of reflexive transitive closure, the induction predicate forgets the intermediate vertex. Putting the second relation premise inside the predicate retains that vertex. The authors restore the intended statement with rule format, then [use the repaired lemma](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/Doc/Tutorial/Inductive/Star.thy#L131-L140) to prove containment for a second presentation of the closure. This follows the correction to its consumer. The six-step sequence and an unaided retelling remain untested.

**S06.** In the [grammar example](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/Doc/Tutorial/Inductive/AB.thy#L5-L20) the [two counting lemmas](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/Doc/Tutorial/Inductive/AB.thy#L135-L162) and [the induction](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/Doc/Tutorial/Inductive/AB.thy#L185-L214) meet at a particular split. [The application](https://github.com/isabelle-prover/mirror-isabelle/blob/fd363ad22e11968d327c17ba90db6f3c18cb12a1/src/Doc/Tutorial/Inductive/AB.thy#L222-L276) obtains a prefix with one excess letter and proves that the suffix at **that same index** also has one excess. Recombination uses the take and drop identity, the production rule and the two strictly shorter words. This is evidence for a mathematical join explained in its parent proof. There is no frequency analysis or independent reader evaluation.

## Reassigning the sources

[The two placements](wider-sixteen-uses.csv) each retain grade C. Their consumers in the project are explicit assessments of the proposed methods. They give no claim that the entire lessons were delivered. [Repeat the search](receipts/source-additions.csv) with no changes to older grades.

| Additional placements | Most graded, then whole | Most whole, then graded |
|---|---:|---:|
| Neither | 166 graded, 83 whole | 84 whole, 165 graded |
| S05 | 172 graded, 87 whole | 88 whole, 171 graded |
| S06 | 168 graded, 83 whole | 84 whole, 167 graded |
| Both | **174 graded, 87 whole** | **88 whole, 173 graded** |

In the displayed witnesses maximizing graded rows, S05 frees Morgan and Tian for H12. H12 frees its second address for V07, which frees Lamport for V02. That lets V03 take its second address and V17 take its first. S06 frees the Apriori paper for D25. Thus the 174 comprise 87 whole and 87 constituent placements, with **23 ungraded leads**. Prioritizing whole uses gives 88 whole, 85 constituent and 24 ungraded. There are 128 assignments at each of the two final optima.

Read a witness string in the stated order, reversed for backward runs. Zero means deferred. One and two select original slots. Three selects the added application in the corresponding table. These are source assignments for review, with no independence assumption or change in the historical denominator.
