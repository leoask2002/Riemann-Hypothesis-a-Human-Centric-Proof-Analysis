# Where the flagged passages are used

**N2 · Review 45** · [Reference paths](receipts/routes45.csv) · [Alternate paths](receipts/cuts45.csv) · [Direct callers](receipts/fan45.csv) · [Prior reading](reading44.md)

The 21 passages yield 26 associations between a range and a possible caller edge. B44-120, 121 and 123 all refer to the same record at the same caller. That leaves 24 distinct edges into 23 distinct constants. For 085 the selected target is the projection hEx, not just the containing record. The original reading and [correction](receipts/binding44.csv) remain separate.

## Two tests from all five roots

1. Follow references to the named caller, then its link to the target. For all 130 root and association combinations, a shortest route through that link uses only body references, even when types and mutual blocks are allowed. These are 120 distinct sequences of length 9–19 edges.
2. In the body graph forbid that last **edge** everywhere and search again from the root. Then forbid the **caller** everywhere. Restricting to the 197 ancestors including endpoints is lossless because any successful route consists of ancestors of the target. The subgraph contains 355 directed edges.

An alternative avoiding the edge exists for 105 of the 130 combinations. An alternative avoiding the caller exists for 100. The five differences are all B44-102. Each root can reach vv through one_char instead of the direct reference from ch_core. Each such route still needs ch_core. Each root also reaches sum_vv through ch_core, with no alternative in this graph.

The five edges required for all five roots are the links to WClosed, the hEx projection, sum_vv, th_le and ch_balance. This is a statement about references in one release. A term may name a definition it discards on unpacking. Other formulations of the proof could have different paths.

## What reading the callers changed

All 127 exported body references to the 23 constants have mask 31. Of these, 78 belong to 40 source declarations. The other 49 come from 46 generated projections, one recursor and two matchers. There are **54 further source edges** beyond the 24 selected ones. None of the 127 edges occurs among the 2,118 pending input roles in the earlier reduced graph. Those queues must be reconciled by meaning before assigning new operations. The CSV gives a reading per source declaration, shared across its relevant edges. The generated references carry owner ranges.

- **A constructed record.** [Lines 51–57](receipts/fan45.csv#L51-L57) link the user of HypsAlt to the other direct references. The constructor at NonemptyHypsOfAllRows lines 46–101 assembles row conditions before classSel, selects one class and one set of witnesses, converts existence via working_classes_frozen, then supplies rRows and the remaining fields. The unramified-exponent theorem instantiates the definite condition. The outer theorem supplies linked bundles. This locates a conditional construction of the record whose [consumption](packets45.md) alone could not certify existence. The joint selection and conversion need historical comparison.
- **A selective discard.** [Node, thin and three-value references](receipts/fan45.csv#L58-L77) and [the subgroup package](receipts/fan45.csv#L81-L85) separate three actions. The estimates are constructed from primitive character bounds and packed with size data. The primitive route later discards ValuesAtX. Meanwhile dl_at_of uses precisely the scalar chC conjunct to bound a real logarithmic derivative and discards the thin implication. Only th_le directly evaluates ThinScales on the moving interval. [The sharp finite test](thin45.md) replaces the latter comparison at core. Proximity still enters one_char.
- **Weights and field selection.** [Lines 86–113](receipts/fan45.csv#L86-L113) show where the primitive map reindexes the kept sum, how the omitted mass is bounded, and which statement supplies the gap at a translation. Another consumer of hostFactsS projects just inertia_d. The construction and transport of that fact are different operations.
- **One congruence, several uses.** [Lines 114–127](receipts/fan45.csv#L114-L127) show five uses of frobCong. Both scalar and minor order proofs act on inverse entries. The jet identity and colFac pass it to the lifted column calculation. The remaining route, resPowAt, concerns a residue identity and needs no invertibility for the power law. Full-period reduction there uses sigPow_mod' alone. [The entrywise refinement](frob45.md) does not imply a uniform extra power in the column calculation. [The local product](loc45.md) has its own exact order.
- **Assembly versus forwarding.** [Family connection](receipts/fan45.csv#L78-L80) is supplied by choosing a family after intersecting bounds in topDesWin. It is invoked at a character request in zeroFreeAll_of_topG. [Threshold references](receipts/fan45.csv#L119-L120) distinguish the forwarding lemma rangeOne_abs from use inside a closed-form conjunction. [hostWW](receipts/fan45.csv#L128) verifies largeness before specializing the closed estimate.

No alternative route here earns credit as a second historical application.
