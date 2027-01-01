# Which later labels point to a separate proof step?

[The November commentary](after36.md) identified 234 distinct declarations reached from all five exports. Sixteen already matched selected statement identifiers. The other **218** now have [a target and a selected direct user each](receipts/owners37.csv), with all alternate users retained in the replay. This resolves their graph placement. The questions of which represent new substantive operations and which were already described under other names remain open.

## From the declarations to the five exports

The replay starts with the pinned 1,484,733 kernel constants. It checks all 160,315,873 recorded references and adds 51,626 directed steps within definition blocks using the [original traversal](paths.py). No nonproject node points into the project. Removing nonproject nodes therefore preserves routes between project nodes. The remaining graph has 1,270,184 nodes, 14,197,727 distinct ordered pairs and 12,601,485 pairs with a value reference. The recomputed five-bit masks and minimum depths agree at every reached project node.

| Direct reference to the 218 | Pairs |
|---|---:|
| Value only | 1,790 |
| Type only | 1,339 |
| Both | 7,007 |
| Union | **10,136** |

There are 9,489 distinct direct users. Of the 218 targets, 171 are theorems, 40 definitions and seven inductive declarations. Nine theorem bodies consist of a single constant. Of the direct pairs, 40 are themselves forwarding uses by the same test. A generated component is retained separately from the command containing it. These counts overlap the [earlier search](relay34.md). No subtraction from its unread population is justified.

For each target the register selects a first user on a shortest route toward an export using value references alone, breaking ties by next ID then export ID among the five computed paths. If none exists it uses the unrestricted traversal. For 215 targets there is a value route to each export. Three need more than value edges, namely 190922, 592642 and 1199723. Even a value reference can occur when passing an entire conjunction to a projection.

## Separating reach from necessity

[The anchor comparison](receipts/reach37.csv) takes the union of [the original statement locations](receipts/statement-anchors.csv) for the five operations and six connections with [the earlier priority locations](receipts/bridges27-priority.csv). This gives 39 distinct endpoints, with overlap between labels. In the dependency direction an endpoint reaches a supplier. The route table records the reverse order, from supplier to endpoint.

J09 contains a late common conclusion, kernel 1484701. All 215 value-reachable suppliers occur below it. [Removing its outgoing references](receipts/bypass37.csv) leaves none reachable from any of the five exports. Removing the other 38 together also leaves none. A late common conclusion can give the appearance of covering every item by a single label.

For a more local test keep only endpoints attached to at least one label other than J09. This gives 34 distinct nodes including those shared with J09. Their dependencies contain 134 of the 215 suppliers through value edges. After disabling outgoing references at those 34 nodes, exactly the same 144 suppliers remain reachable from each export. Thus the [partition](receipts/partition37.csv) is the same for every export.

| Relation to those 34 endpoints | Suppliers |
|---|---:|
| Every value route passes through the set | 71 |
| Routes exist both through and around the set | 63 |
| Value routes only around the set | 81 |
| No route using values alone | 3 |

This is a test of routes in the released proof. An obligatory node in this graph need not be mathematically indispensable. Conversely a bypass can be a different reference in the same argument. The 81 are a useful group to read for potential omissions. They are not 81 proved omissions.

## G31 · The shorter route goes through a different clause

[SizeData₂](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) and [ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L114) reach two of the 218 through the unrestricted graph, the Weyl objects 88661 and 88681, and neither by value edges alone. Review 30 already identified [the six users of the numerical definition](receipts/g31-entries.csv). Even [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L36-L296) sees neither Weyl object by values alone. But [the caller](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L693-L721) reaches ten of the 218, nine by value edges alone. They include all eight of the later A-10 frame entries. The caller supplies the frame estimate separately to the construction.

[The two branches](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L236-L252) share the matrices, weights, error parameters and numerical witnesses. The first lower bound subtracts the logarithm of the word count. The second omits it. [The next declaration](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L254-L258) explicitly projects the first. Yet from [frame_theorem_sharp](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L388-L388) the shortest value route recorded here goes through the **second** branch, in seven edges. The first branch takes eight.

- The [first branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L187-L192) invokes [theoremF](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/ShiftInvariance.lean#L61-L61), obtained by [weakening the sharp theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L390-L400). Thus the first projection still uses sharpness upstream.
- The [second branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L194-L213) takes [the sharp estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/ShiftInvariance.lean#L60-L60) directly. It is available on the original upstream witnesses as in [the signed comparison](g31-global.md). Its stronger conclusion cannot be recovered merely by stripping a logarithm from the first bound.
- [Withholding the second edge](receipts/projection37.csv) preserves all eight A-10 entries. Withholding the first instead retains seven. The missing item is the proposition `TheoremFSharp` (173442), which the weakening uses in the value expression. The proof of the sharp estimate is still present. Removing both edges leaves only the ramification conclusion and the trace estimate among the eight. Removing the caller's reference to [frameF_of](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L606-L646) removes all eight. Removing its reference to `linkCore` leaves all eight.

The graph test changes individual references solely to measure reach. It does not re-elaborate an edited proof. The [54 checked spans](receipts/focus37.csv) also cover the immediate G14 comparison. See [the rank certificate](frame37.md) for an independent test of the simultaneous image bounds.

## Reproducibility

[The replay](replay37.md) regenerates 4,008 selected routes, 10,136 direct pairs and 10,232 source locations including intermediate nodes. [The index](receipts/index37.csv) gives exact file hashes. In the route and pair tables, 1 denotes a type, 2 a value, 4 a literal, 8 a quotient and 16 a block step. Add flags on coincident pairs. The direct table includes reference edges only. Its attribution column distinguishes named owners from generated components. In the owner register, `frame_sites` covers the six numerical definition users plus 177043. The two searches choose a separate shortest path per start and endpoint. Neither enumerates all paths.
