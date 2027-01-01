# D28 · How a shared definition affects a frequency

[Method in the project](../../analysis/clustering/higher_order_strategies.py#L56-L93) · [New calculation](families27.py) · [Counts](receipts/families27-summary.csv) · [Changes](receipts/families27-changes.csv)

**The G14 pair has perfect completion in both directions in one graph and is still not closed.** Its two divisibility statements always appear with two more. Reading the source explains both the high frequency and its limits.

## One subgroup, four reductions

Fix the host in the [level definition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L164-L181). Its level is the least common multiple of a power of two and $q$, multiplied by $q_1 d$. All four factors divide the level, without needing them to be pairwise coprime. The subgroup $H$ intersects four inverse images. Each reduction from the common modulus requires a proof of divisibility. Consider the middle pair $q∣N$ (1334146) and $q_1∣N$ (1334147).

* In [hostIndex](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/HostIndex.lean#L100-L110) the two proofs are used explicitly to compare the indices of inverse images.
* In [hostTh1](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/OrdProjNDvd.lean#L95-L99) the first divisor appears directly. The second is reached through the [character premise](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/OrdProjNDvd.lean#L37-L40), [IsChar and the subgroup](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L179-L183).
* In [mem_X](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L188-L192) the proof is membership in a finite set. The references to the reductions come through $H$. The [outside sum in G14](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L137-L147) also uses $H$ at this same level.

Following theorem helpers alone, five heads have both statements. Nine have the first and five the second, giving directional rates $5/9$ and $1$. The intersection of the five complete contexts is exactly the pair. The prefix rule gives the same results here.

With arbitrary intermediate vertices, each statement occurs at the same 125 heads, with 124 distinct contexts. The closure gains exactly the two other divisibility statements, IDs 1334145 and 1334148. On the [selected shortest paths](receipts/families27-paths.csv), five heads have two direct references, four use the first directly and reach the other through $H$, and **116 reach both through $H$**. This is evidence of a common construction. A frequency of one is insufficient to infer that one divisibility would imply the other if the level construction were dropped. For example, $3∣6$ while $5∤6$.

## What is counted

Fix the 5,735 distinct supplier pairs in the [first 5,016 readings](receipts/nesting-register.csv) and [next 790](receipts/scope-readings.csv). They involve 917 distinct theorem IDs. For each graph independently, a head is a theorem using the indicated suppliers under that rule. Its complete context is the set of **all** retained supplier IDs there. Equal contexts are counted once for diversity and once per member theorem for head support.

For a pair $a,b$, intersect their head sets. The number of members is $s(a,b)$. Intersect all the complete contexts of these members to obtain the closure. The pair is closed exactly when that intersection contains only $a,b$. The directional completion from $a$ to $b$ is $s(a,b)/s(a)$, where the denominator counts every head with $a$. The reverse rate uses $s(b)$. No rate is weighted by how often a reader selected the pair.

| Rule | Head occurrences of selected pairs | Closed among 5,735 | With ≥2 contexts | With ≥2 contexts and ≥20 heads | Closed among those |
|---|---:|---:|---:|---:|---:|
| Theorem helpers | 12,372 | 171 | 1,136 | 28 | 28 |
| Also prefix definitions | 12,372 | 171 | 1,136 | 28 | 28 |
| All intermediate vertices | 46,775 | 89 | 1,204 | 40 | 22 |

The first two rows are taken from the original and prefix arc lists. The third uses [the first named theorem reached along each branch](bridges27.md) in the value-reachable union. Excluding the type-only consumer 333844 from the last graph keeps its extra pair outside the calculation. It had only a single input, outside the sample, on the earlier rules. No occurrence in the first column confers a new reading. This is a fixed-pair sensitivity test of D28, with a different universe from its original direct-premise study.

## Two checks against misleading conclusions

**Restricting the intersection to the 917 selected IDs** would falsely label 53 more pairs closed in the last graph, including 16 of the 40 frequent pairs. Both additional divisors in G14 are outside those IDs. D28's original frequent-partner pruning has a different justification. If an item were present in every context of a qualifying pair, each pair formed with it and one of the original items would meet the same lower bounds in the full search. Membership in a reading sample has no such guarantee.

**Comparing rates without their denominators** can conceal changes. The first two rows agree on the number of heads for every selected pair. Nevertheless, 45 left-to-right and four right-to-left rates decrease. For example, 392764 and 395406 have a single joint witness, 396315. The [recursive helper](helpers26.md) adds head 395408 to 395406 alone. The rate starting at 395406 falls from 1 to 1/2. Moving from prefix to all intermediates, 86 pairs cease to be closed and four become closed. A growing context can add a universal companion, while a new head can lack an earlier companion. The [examples](receipts/families27-examples.csv) preserve both changes.

The largest recurrence in the last graph is the pair [cT_mul and cT_one](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SatakeDualWeyl/Statement.lean#L13-L25). They reverse the order of products under a transpose after applying a ring homomorphism and preserve the identity. Both laws enter the [subgroup UJ](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SatakeDualWeyl/Statement.lean#L27-L46). Joint support rises from 225 to 31,531 heads. In **31,123** of those heads both selected paths pass through UJ, including [this topology instance](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/OfInfProjInfMulOfFinProjFin.lean#L20-L23). [Path counts](receipts/families27-focus.csv) refer to the deterministic shortest witnesses, without a claim of uniqueness. These counts do not establish additional historical applications or independently discovered methods.

## Replay

Run `python -B families27.py "$z" "$w" "$out"` with the directories of the Review 25 arcs, the [Review 27 projections](bridges27.md) and a fresh output directory respectively. Compare the six generated files matching `families27-*.csv` with the corresponding files under `receipts`. The [digest](receipts/families27-digest.csv) identifies the larger `families.csv` of 17,205 graph and pair records. The program checks exact fractions, support by SQL and set intersection, and closure by intersections and a separate count of shared items. Additional thresholds at 40 and 80 retain the two-context requirement.
