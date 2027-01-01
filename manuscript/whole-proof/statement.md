# What survives when two theorems say the same thing?

**A shorter proof may need the longer one.** A six-line argument says that a class function is zero when all its irreducible coefficients vanish. It invokes an expansion theorem. To prove that theorem, the development first uses an 81-line argument for the same vanishing assertion. A historical precedent for the short argument tells us little about the longer one. [Follow both proofs to their use in a product of groups](character-cycle.md).

This review asks which such substitutions can coexist across all five exports. It also gives two conditional bounds at the original arithmetic inputs. **The full historical claim remains conjectural.** The calculations leave Edition 16 unchanged.

## Where the five open operations stand

| Operation and shared checks | Evidence and next test |
|---|---|
| G31 · J20 | [Estimate the period minors before taking the scalar bound](period-input.md). On the actual word family, subtract the shift inside the ramified space and integrate the rank losses. The old contribution away from the level prime was $(\sigma_u-1)\mathrm{Ta}+2\sigma_u\mathrm{IO}$. The new upper bound there is $\sigma_u(e^t-1)\mathrm{IO}/t$ for $t=x^{-\varepsilon}$. Its coefficient tends uniformly to one. This uses the product description, descent, walk bounds and period estimates. A historical reconstruction must still supply these uniformly with the same absolute heights. |
| G08 · J09 and J12 | [One torsion level](g08-signed.md) still needs the normalized local row, its length control and large-prime vanishing at every required mark. |
| G13 · J14 | [Choose the smaller gap before summing characters](trace-cost.md). Establish separation at an allowed mark for each representation, the single-character implication and the weighted height estimate. The failed interchange at 73 remains relevant. |
| G14 · J14 | The [later odd minus bound](odd-transfer.md) leaves plus, exceptional and interior terms and the common dyadic cutoff to prove. |
| G17 · J16 and J18 | [Bound analytic failures before picking a window](prime-input.md). With the original zero and Perron estimates, progression sizes and quadratic large sieve, an arithmetic event as sparse as $e^{-\delta' Y^{\varepsilon/5}}$ suffices for any fixed $0<\delta'<4\varepsilon/5$, along arbitrarily large $Y$. Choose $q$ first and $d$ conditionally. The host-only variant reaches $9\varepsilon/5$ as a strict limit with a changed intermediate assertion. Neither estimate produces the arithmetic event. [Realization, a common sampling grid and the integrated bound](window-cost.md) still matter. |

The estimates concern a sufficient route to a **reconstruction**. They do not identify a defect in the original proof. They have mathematical arguments and finite tests here, with no new Lean formalization. In particular, an earlier second moment with fixed parameters alone would give no license to take growing moments. The [separate estimates](prime-input.md#growing-moments-and-the-sparse-event) track the two ranges.

## Which older uses qualify?

The [two character operations](character-uses.csv) with whole matches are deriving vanishing from expansion and proving irreducibility of a product by norm one. Both occur in Mathematical Components in 2019. Its proof that all irreducibles arise this way uses degree squares. The target uses two vanishing arguments on slices. GAP computes a product table. These last two comparisons support constituents only.

* [Integral subgroups](period-uses.csv) and [five earlier slope and arithmetic uses](slope-uses.csv) support seven constituent comparisons around G31. [The source checks](period-history.md) preserve the sign and normalization issues.
* [Two moment uses](prime-uses.csv) share one source family. The [uncredited nonsquare estimate](prime-input.md#earlier-human-applications-and-limits) remains uncredited when summed over the larger range.
* [Nine placements at J18 and J20](peer-history.md) give seven pairs, two shared. Seven forwarding bodies add no independent derivations. [One earlier constituent](peer-uses.csv) concerns J20.
* [C13](c13.md) loses one address in the selected optimum. Its smooth descent argument survives with matching lines under another namespace. [The additional application](c13-uses.csv) uses twisted coinvariants. The open stabilizer check in this special case is our calculation.

The **15 comparisons** thus include two whole local operations and 13 constituent uses. Their tables record the target, the consuming span, the earlier step and application, version, date convention, preserved inference, limits and provenance. The [range hashes](receipts/statement-pins.csv) include the table addresses. Five linked PDF hashes are checked separately. Earlier use is distinct from independent invention or evidence of what a person or model read. Keep later simplifications and private discovery records separate from historical credit.

## Can we replace one proof per statement?

**Inputs.** Use the [exact expression classification](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/tools/structure/rs/src/bin/dupes.rs#L1-L9), restricted to the [source theorem's own constant](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/tools/structure/duplicates.py#L1-L12). The external exporter identifies types up to binder names and binder information, retaining level-parameter names. We check the supplied table hash, names, source positions, singleton blocks, level counts and exact sets of type references. Those checks cannot establish term equality independently. The original full expression export was unavailable for a fresh extraction. Renamed statements and definitions are outside this test.

There are 167,248 members of 69,708 classes. [38 have no corresponding declaration](receipts/peer-omissions.csv) under the earlier same-file name matching. Keep them visible. For each unordered pair the later block is the only possible consumer. Two searches agree on all **236,736** pairs.

| Dependency in the unchanged graph | Pairs |
|---|---:|
| Direct | 46,262 |
| Through intermediate constants, up to six links | 2,915 |
| Neither member reaches the other | 187,559 |

The first search uses block order, height and traversal intervals only to rule out paths before or during breadth-first search. For the second, link every class in both directions through a member. Any original path between members lies inside one enlarged strongly connected component, because the endpoints now have a return path. Search inside it using **only original links**. The searches also agree when restricted to value references between theorems. That restriction loses one path through a subgroup definition, [408774 to 410323](character-cycle.md). Absence of a path cannot certify independent authorship.

**One class at a time.** Charge a retained proof and any members of its own class that it reaches. Positive costs and block order imply a cheapest choice can be taken among those reaching no other member. Any other choice already pays for one of these plus itself. There are multiple such choices in 27,528 classes. Applying this rule with direct links only reproduces [606,362 source-span lines](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/README.md#L189-L203) of potential savings, class by class. Paths leaving the class and returning change [82 classes](receipts/price-differences.csv), reducing the total to **604,980**. These are overlapping span weights. Neither figure measures deletable source lines.

**Simultaneous choices.** Fix the 4,642 members with level parameters. For each of the remaining 67,726 classes choose one representative among 162,606 theorems in total. Keep names and signatures. Replace each of the other 94,880 bodies' value references by a value link to its representative. Retain the other reference flags, including literal and block links. Require acyclicity after contracting the original mutual blocks. Minimize the sum of representative spans, including representatives that cease to be reachable. This abstracts from module visibility, imports, elaboration and rewriting effort.

| Rule, with ties broken by earliest block | [Cyclic components](receipts/substitution.json) |
|---|---:|
| Cheapest member | 41,036 |
| Exclude direct uses of another member | 72 |
| Exclude all original paths to another member | [9](receipts/cheap_rep-cycles.csv) |
| First member in block order | 0 |

**Exact solution.** Enlarge the graph as above for the eligible classes only. Every allowed alias has a path in this enlarged graph, so a cycle cannot cross components. The 67,578 regions containing choices include [84 with multiple classes](receipts/mixed-regions.csv), at most 13 in one region. The code checks that blocks here are singletons and all internal links leaving eligible theorems are pure value references.

For each candidate $u$ follow internal original links through fixed constants, stopping on first contact with any eligible member. Record its class in $N(u)$. This suffices because contact with an unchosen member continues directly to its representative. A cycle using no representative is impossible. Any other cycle projects to a cycle of these requirements. Conversely a cycle of requirements expands to a closed walk of retained paths and aliases. Thus a feasible assignment is exactly one admitting a prerequisite-first order of its chosen classes.

Start at cost zero for the empty set. From a set $S$ already scheduled, add a class outside $S$ using any member $u$ with $N(u)\subseteq S$ and add its span to the cost. Keep the least cost for each resulting set. A backward computation gives the best completion. A candidate occurs in a minimum exactly when some transition through it has prefix, transition and suffix costs summing to the optimum. [144,448 states](receipts/solver.json) give **1,808,906** from 2,389,568 eligible span lines. The bound that excludes only immediate self-requirements is 1,808,404. Forty-one regions pay the additional 502.

The unchanged-path rule costs 1,808,905 on this subset and still has cycles. The near equality hides a difference. [Two selected proofs](receipts/chosen-routes.csv) would reach another member along the original paths 76743 → 279375 → 815003 and 561018 → 561825 → 561908, written input first. The middle proofs now point to 811351 and 560717 respectively. This breaks both old dependencies.

## What is forced?

Of the [eligible members](receipts/proof-options.csv), 116,709 occur in some feasible assignment and 85,069 in some optimum. There are 55,410 unique minimum representatives in their respective classes. The [counting proof](statement-forced.md) shows why one cannot combine all individually optimal options freely. The [certificate](receipts/forced.json) also forces three [new export memberships at the level of constants](receipts/mask-growth.csv) in every optimum. Keeping each export's new dependencies within its original set costs exactly seven additional span lines, by [two changes](receipts/changed-reps.csv).

For one optimum, 790 paid representatives are unreachable from all five exports. [The union](receipts/proof-reach.csv) loses 34,910 constants, including 17,540 with older declaration matches. The [position audit](receipts/statement-anchors.csv) retains all 224 release placements and 109 check placements in this selection. Of 200 placements covering 197 wider methods, only 14 have a direct kernel address in this crosswalk. C13 is the one lost site among those 14.

## Which sites survive every admissible choice?

**All ten endpoints of G08, G13, G14, G17 and G31 and all 41 placements of J09, J12, J14, J16, J18 and J20 remain reachable from every export in every feasible assignment.** These are 36 distinct constants after overlaps. This result locates the work. It does not prove that no other argument could replace it.

[The full certificate](receipts/universal.csv) covers 347 placements on 183 distinct constants. First remove the value links of every changeable proof unless its representative is forced, adding only forced aliases. Any path left survives every plan in the family. For the remaining undecided sites mark the target and work backward. Mark a fixed predecessor if it links to a marked constant. Mark an entire class when every candidate representative has an original link to a marked constant. Every member will then reach the target through whichever representative is chosen. This is valid by induction even if the candidate choices across classes are correlated.

The resulting lower masks agree exactly with one feasible witness (first member per class) and one minimum witness (the solver selection) respectively. Each missing bit has a counterexample. Hence the following counts are exact for these addresses. The lower-bound procedure alone need not decide arbitrary targets.

| Always reached by all five exports | All feasible plans | All minimum plans |
|---|---:|---:|
| Release placements | 208/224 | 212/224 |
| Compatibility placements | 102/109 | 102/109 |
| Direct wider placements | 13/14 | 13/14 |
| Distinct constants | 171/183 | 173/183 |

The difference consists of two endpoints each shared between A18 and A19. A site can appear in every plan for one export without appearing in all five. For the more expensive containment policy the displayed [contained witness](receipts/statement-anchors.csv) agrees with the first-member witness on these addresses. Consequently the universal masks across contained optima coincide with those across all feasible plans.

## Progress and limits

* The [structural queue](receipts/statement-review.json) falls from 358,314 to **331,881 of 803,528** declarations pending. Among pending rows every optimum keeps 12,757 bodies and excludes 13,676. The 12,342 affected by ties remain pending. These are roles under the stated objective.
* A pure value reference cannot survive if the consumer is never optimal and its supplier cannot become its representative. We preserve all prior assignments. After removing 1,929 overlaps with the preceding entrance test, 1,723 newly classified pairs meet that condition and nine more join equal statements. [All 1,732 pairs](receipts/new-proof-pairs.csv) bring the classified total to 618,051, leaving **7,579,594 of 8,197,645**. No new archival edge is inferred.
* Across the fixed 65, the broad historical gap is zero. Through 2019 the split is 30 whole, 33 constituent and two trade-offs, leaving 35 without a whole match. Across all fixed dates the split is 32, 31 and two, leaving **33**. The separate [G16 and G35 additions](../trace/) give 33, 31 and one, leaving 32. The [supplemental search](second-uses.csv) has two broad addresses for 65 and two whole addresses for 11. Requiring distinct source addresses across operations permits at most 49 broad pairs. Independence remains unverified. The wider 197 retain 98 provisional whole and 99 constituent grades. Keep the C16 proposal separate.
* Local derivations remain **60/65** and **28/34**. All 34 joint uses still need whole historical certification. The [68 leads](receipts/junction-review.csv), overlapping targets and withdrawn G07 remain in their own registers. The number of substantive operations on the full paths is unknown. A second inventory must segment and compare the actual arguments, including the fixed constants and the alternative proofs, before a universal assertion is testable.

## Replay

Follow [the lattice replay](lattice.md) first, keeping its shell variables. Use the same pinned environments on Linux with g++ supporting C++17 and Python assertions enabled. If the [Shore source tree](priority-replay.md) is already checked out, the revision test below suffices. The historical source checker needs network access on its first run.

~~~sh
set -eu
if [ ! -d "$work/shore/.git" ]
then
  git init -q "$work/shore"
  git -C "$work/shore" fetch --depth 1 https://github.com/james-shore/rh-proof-dependencies.git 70fbb2fc21fed8de3c02d9f6df0b6067bf22e879
  git -C "$work/shore" checkout --detach FETCH_HEAD
fi
test "$(git -C "$work/shore" rev-parse HEAD)" = 70fbb2fc21fed8de3c02d9f6df0b6067bf22e879
stat="$work/statements"
python -B "$p/statement-paths.py" "$work" "$out" "$work/shore" "$stat"
python -B "$p/statement-solve.py" "$work" "$out" "$stat"
python -B "$p/statement-forced.py" "$work" "$out" "$stat"
python -B "$p/statement-review.py" "$out" "$lat" "$stat"
python -B "$p/statement-anchors.py" "$work" "$out" "$stat"
for f in changed-reps.csv cheap_rep-cycles.csv direct_rep-cycles.csv first_rep-cycles.csv forced.json mask-growth.csv mixed-regions.csv new-proof-pairs.csv peer-omissions.csv price-differences.csv proof-options.csv proof-reach.csv solver.json statement-anchors.csv statement-review.json substitution.json chosen-routes.csv universal.csv
do
  cmp "$stat/$f" "$p/receipts/$f"
done
python -B "$p/statement-pins.py" "$work/lean" "$later" "$work/statement-sources"
for f in character-cycle period-input prime-input
do
  python -B "$p/$f.py"
done
~~~

Join `peers.parquet`, `plan.csv`, `reach.parquet` and `plan-reach.parquet` by raw ID. In `distances.parquet`, h and t denote unrestricted and theorem-value distances from consumer c to prerequisite p, with −1 for absence. The indirect paths in `peer-routes.csv` run in the other direction, input first. In `plan.csv`, needs lists the internal requirements, admitted indicates feasibility in at least one plan, optimal indicates inclusion in at least one minimum, and rep identifies one joint choice. The next review can use `queue.parquet` with statement_scope and `credits.parquet` with phase. These two use archived IDs. Consult `assignments.parquet` and `proof-pairs.parquet` for the underlying joins.

Two runs were compared by file contents for CSV and JSON, by arrays for the NPZ and by multiset differences in both directions for Parquet. Finite controls test the deductions on specified instances. Source ranges and hashes fix the passages for independent reading.
