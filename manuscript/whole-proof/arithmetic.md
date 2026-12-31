# The arithmetic comparison on the actual window

[Common reading A](common-a.md) follows the term. [Common reading B](common-b.md) starts with the obligations. Both analyses concern the original [20 November release](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005/src). This is an explicit extension into the common core. We do not classify every named input of a record as an essential mathematical inference.

## Where the two readings meet

| Project ID and span | Actual use | Consequence for the inventory |
|---|---|---|
| 514599 L13–14 and 1063436 L7 | The common type and the proof supplied by 514633 L10–11 | The consumer asserts nonvanishing for every nonzero level, retaining the principal exception. |
| 533517 L6 and 514632 L7–8 | The row is a consequence of the theta-lift supplier. The very same proof h enters the first and third fields of the literature record and the window proof 502037 L4–5. | Reuse the quantified existence statement. Do not demand that different instantiations choose identical representations. |
| 556496 L810–813 | Seven immediate inputs, with the two projections of a single theta conjunction and fifteen premises in the covolume argument | Retain the two projections and their common source. A count of seven distinct inventions would be unwarranted. |
| 557713 L18–21 to 556334 L283–284 | `llOf_alt` returns its first proof unchanged. The other eleven supplied proofs do not enter the result through this function. | Check their other uses independently. Keep the local reciprocity choice and its compatibility separate. |
| 554525 L7 and 556445 L505–506 to 556493 L718 | `siegelEisensteinSimplePole` in this record is an alias for `True`, filled by `trivial`. | This field alone has no simple-pole content. It cannot supply historical evidence for such a theorem. Other analytic inputs remain to be checked. |

The last observation in reading B was separately confirmed at the alias, constructor and consumer. This is a reason to inspect the exact term whenever a field carries a strong mathematical name. It has no adverse implication for the theorem at its actual type.

## The window supplied to the comparison

[ExistsPageN, 514602–514608, lines 12–49](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L49) specifies the following order. Fix a primitive character, $0<\epsilon<1/52$, and a function $e$ on real scales satisfying $x^{2+8\epsilon}\le 2^{e(x)}\le 2x^{2+8\epsilon}$ for $x\ge1$. Then choose $J\ge1$ and a threshold. For every sufficiently large $X$ and every pair satisfying `WinPair` at $X^{1/J}$ there is a $Y\ge X^{1/J}$ with $Y^2\le X$. At every $x\in[Y,Y^2]$ and for every eligible field take
$$
t=\lfloor x^{401}\rfloor,\qquad B=\sqrt{\exp(x^\epsilon)}.
$$
This implication supplies no existence of a prime pair. The [host consumer, 552922 lines 13–23](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13-L23) needs the estimate on its own field along with the prime estimates. The change to exponent 400, coefficient $c$ and shorter interval in the downstream test uses a separate transport. Using 400 in the earlier assertion would weaken it.

## G08, J12 and J14 · One integer for all choices of local data

Fix one eligible field $E$, one algebraic closure $\Omega$ and an inhabited family of the [specified local data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L54-L78). For a datum $D$ at $p$ put
$$
a_p(D)=\sum_{1\le h<t}\operatorname{length}_{\mathbb Z_p}\operatorname{Sha}(D,h).
$$
Keep the original requirement that every summand is finite. For this closure the remaining assertion in `VVle` is **equivalent** to the existence of a positive integer $N$ with $\log N\le B$ and
$$
a_p(D)\le v_p(N)\quad\text{for every prime and every permitted local datum at that prime.}
$$

**Proof.** Fix one default family. Replacing any one component by $D$ and testing the singleton shows $a_p(D)\le B/\log p$. Each set of possible values is a bounded nonempty subset of the natural numbers, hence has an attained maximum $b_p$. If $b_p>0$ then $p\le e^B$, so the support is finite. On this finite support choose an attaining datum separately at each prime. These replacements form a legal family because the type of the datum at $p$ depends on $E,\Omega,p$ and has no cross-prime constraint. Testing the support gives $N=\prod_p p^{b_p}$ with the required log bound. Conversely any such integer bounds every finite sum by its log. This $N$ is minimal under divisibility. If there is no full family for the chosen closure the original universal conditional is vacuous there. The equivalence is applied only once a default family is given.

**Scope correction.** [The signed transport check](g08-signed.md) shows that all permitted local data actually have the same lengths here. The following is an abstract warning for a general family only. One may maximize over local data **after summing the weights**. Maximizing separately at every weight can overcharge. Two possible length vectors $(1,0)$ and $(0,1)$ at the same prime give maximum total one and sum of maxima two. This is a counterexample to a relaxation at the numerical interface, without asserting that these are realizable cohomology groups. An infinite module length must stay excluded before conversion to a natural number. The integer constructed here depends on a bound already proved. It cannot serve as the independently constructed trace integer in G13.

## G14 · A divisibility bound for the exceptional prime and weight pairs

[482731, lines 73–84](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L73-L84) extracts $p-1\mid2h$ in the complementary exterior case. For $t\ge2$ set $n=2(t-1)$. Charge each eligible **odd prime and weight pair once**. An upper bound for the product of the charged primes, even with no other restrictions on the primes, is furnished by
$$
D_n=\prod_{p\text{ odd prime}}p^{\lfloor n/(p-1)\rfloor}
\quad\mid\quad n!\,\operatorname{lcm}(1,2,\ldots,n+1).
$$

Indeed $h$ must be a multiple of $(p-1)/2$, giving exactly the displayed exponent before any other restrictions. Writing $s_p(n)$ for the base-$p$ digit sum and summing $\lfloor n/p^i\rfloor$ over $i\ge1$ gives $v_p(n!)=(n-s_p(n))/(p-1)$. The deficit is $\lfloor s_p(n)/(p-1)\rfloor$. If there are $k$ digits, this is at most $k-1$ unless every digit is $p-1$. In that case $n+1=p^k$. In either case the deficit is at most $\lfloor\log_p(n+1)\rfloor$, exactly the valuation of the least common multiple. This proves the divisibility. In particular the sum of log charges is bounded by $\log(n!)+\log((n+1)!)$, hence $O(t\log t)$.

If all characters and depths combined at one such pair have total length at most $M$, the log budget for this branch is at most $M\log D_n$. For fixed positive $\epsilon$ and $t=\lfloor x^{401}\rfloor$ even any **fixed polynomial** upper bound on $M$ would make this contribution $o(B)$. No such polynomial bound is assumed or established. Already $p=3,t=2$ gives one charged pair. A length of two requires $3^2$ although $D_2=3$. Thus support control alone cannot pay for depth. This calculation addresses only the exceptional branch. The odd sign, the dyadic case and the uniform estimates on the same interval still matter.

The [finite checks](arithmetic.py) compare two enumerations at all 512 cutoffs through 512 and test all 4,096 binary length tables with three primes, two choices and two weights. They exercise the numerical implications. The proofs above give the general statements. The [original historical tests](../assessment/review.md) and [remaining depth estimates](../v2/notes/remaining-prime-depths.md) remain in force. No new whole historical match or proof of the target bound follows.
