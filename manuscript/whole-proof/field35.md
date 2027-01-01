# A field for every requested size

**G17.** [The released selection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13-L135) supplies one host satisfying both EAtH and VVle. [Its consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostOfField.lean#L17-L23) supplies hostOfField and retains their conjunction. The [Edition 16 comparison](../v2/methods/06-matching.md) allows the earlier estimates to have different numerical content and integral scale. It requires an actual choice throughout a size range, the correct direction of control, and an application of both estimates on that choice. The [earlier note](../v2/notes/common-field-pages.md) also records a weaker reading that accepted an opposite sign. We retain the stricter sign test.

## A second use at that scope

Guo, Raj, Shangguan and Zhang, [Explicit Rank Extractors and Subspace Designs via Function Fields, v2](https://arxiv.org/abs/2604.13431v2), give a particularly useful control because they [separate a result for infinitely many sizes from a uniform one](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L311-L315). The references here use theorem labels and exact lines of [the dated author source](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/provenance.json#L1-L10). We have no verified PDF pagination for this version.

1. Fix $r$ and a sufficiently large square prime power $q=\ell^2$ as in [thm:fullrankbound](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1420-L1436). For each integer $k\ge2r$ take the **first** layer $i\ge1$ of the Garcia–Stichtenoth tower with $B=\ell^i\ge k/r$. Thus $B<\ell k/r$. The [tower lemma](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L926-L943) supplies $|S|\ge B(\ell-1)$ and genus $g_i\le B$ on that field, with [one distinguished place removed](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1160-L1165).
2. [thm:bound-bad-ones-2](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1394-L1404) applies on this field. For every full-column-rank test matrix $M$, the sum over $P\in S$ of $r-\operatorname{rank}(E(P)M)$ is at most

$$
L_i=A(k)+c g_i,\qquad A(k)=r(k-r)+\tfrac{r(r-1)}2\left\lceil \tfrac{k}{q-1}\right\rceil,\qquad c=\tfrac{r(r+1)}2.
$$

3. [lem:reduced](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L637-L654) permits deletion of all indices with deficient $E(P)$. Test against **any one** full-rank $M$ to bound their number. The deletion set depends on $E(P)$ alone. Every remaining test sum can only decrease, so the same surviving indices work simultaneously for every $M$. [The application](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1438-L1461) gives $n\ge |S|-L_i$ and $L_i/n\le q^{-1/4}$. [The design construction](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1840-L1845) uses both the size and the loss. We compare indexed families. No assertion of distinctness after forgetting the indices enters this reading.

The upper bound here actually controls the aggregate loss at the selected places. For example the product of additive cokernels of the reduced square matrices has order at most $q^{L_i}$. That reformulation is ours. Merely citing two tower invariants would miss the specialization and the shared surviving set. Requiring a torsion bound as in the earlier multiplication paper removes this new W. Requiring the original RH hypotheses leaves both historical applications insufficient.

The [2012 preprint, v2 of 28 April 2014](https://arxiv.org/pdf/1207.2936v2#page=21), Theorems 5.16 and 5.18 with Lemma 5.17 on pp. 21–22, retains its [prior reading](priority26.md). Direct PDF retrieval returned HTTP 403 in this review. The new authors [thank Chaoping Xing for discussions](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L2199), a coauthor of that earlier paper. Neither the topic of the discussions nor a transmission of this step is specified. Two applications are documented. Independent derivation remains unverified.

## Testing the selection itself

Here is a separate calculation from the two reported caps. It does not count as a historical source. Put $z=\sqrt\ell=q^{1/4}$. Ask what is certified solely by $n\ge B(\ell-1)-L_i$ and the displayed loss. Since $L_i>0$, guaranteeing $n\ge zL_i$ from the bound as written is equivalent to

$$
A(k)\le R_i=(z-1)B-cg_i.
$$

A stronger lower bound on size or a smaller actual loss can succeed outside this test. For instance, at $q=256,\ r=1,\ i=1$ the cap allows $k=49$ exactly, with loss 48, supply 240 and remaining size at least 192. At 50 this certificate needs another layer.

The formula in [lem:GS](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L926-L943) gives
$B-g_i=\ell^{\lfloor i/2\rfloor}+\ell^{\lceil i/2\rceil}-1$.
Both $g_i$ and $B-g_i$ increase strictly. This gives three cases.

- For $z>1+c$, $R_i$ increases to infinity like $(z-1-c)B$. The first eligible layer minimizes the reported loss. Since $A(k)$ is increasing, each layer covers a contiguous interval of sizes beginning at $2r$ or none.
- At equality, $R_i=c(B-g_i)$ still tends to infinity, now of order $\sqrt B$ for fixed $\ell$. Arbitrarily large requests remain possible with loss of order $k^2$ at the first eligible layer. Indeed $A(k)$ grows linearly and consecutive square roots differ by a fixed factor.
- Below that threshold $R_i\to-\infty$, so even the maximum available capacity is finite. This is a failure of the two-bound test alone. The original theorem assumes sufficiently large $q$.

In the first case write $a=r+r(r-1)/(2(q-1))$ and $d=z-1-c>0$. Since $A(k)=ak+O(1)$, the last eligible size $K_i$ at layer $i$ is $R_i/a+O(1)$. At the chosen layer, $K_{i-1}<k\le K_i$. This gives exact limiting extremes of its reported loss per dimension.

$$
\liminf L_{i(k)}/k=a(1+c/d),\qquad
\limsup L_{i(k)}/k=a(1+c\ell/d).
$$

Indeed $g_i/B\to1$ and $K_i/B\to d/a$. The sequences $K_i$ and $K_{i-1}+1$ eventually choose layer $i$ and attain the two extremes in the limit. The distinction between a favorable subsequence and every size survives even after optimizing the certificate.

For an explicit sufficient rule, assume $z\ge4r^2$. Choose the first $B\ge4rk/z$. Then $rk/B\le z/4$ and $\lceil k/(q-1)\rceil\le1+k/(q-1)$ gives $A(k)/B\le 3z/8$ since $r\le q$. Also $c\le z/4$, so $L_i/B\le5z/8\le z-1$. For $i>1$, $B<4rkz$ and for $i=1$ the genus vanishes. Thus the selector gives $L_i=O(rk+r^3kq^{1/4})$ under these caps. This is an estimate in the square case, conditional on the cited tower and determinant inputs. [The integer tests](field35.py) compare both sides before and after deletion and enumerate earlier layers. They do not establish the cited inputs.

## Two comparisons that stay below whole credit

**G13.** In [propGK](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110-L172) and [its consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49-L54), singleton nonvanishing precedes a simultaneous valuation bound across an orbit. Here [lem:FS-deg](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1364-L1392) first isolates a unique least valuation term. [The reduction lemma](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L862-L890) pays for each corank with local determinant valuation. [The first proof](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1143-L1148) sums via degree, and [the second](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/198473/source0.tex#L1394-L1404) explicitly substitutes the improved pole bound. This is a constituent. The determinant changes with $M$ and gives no common integer over the original character and coefficient data.

**G17.** Alon and coauthors, [arXiv 2605.20695v1](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201010/provenance.json#L1-L10), [credit Will Sawin](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201010/source0.tex#L506-L508) with using primes above a single rational prime after reading a GPT proof. [The application](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201010/source0.tex#L531-L543) uses splitting and a root-discriminant bound to obtain prime pairs, control the class number and estimate covolume. The lookup credit on line 538 is separate. The stated sequence has degrees tending to infinity. The displayed use requires no selector at each prescribed degree. Keep this mixed-origin case excluded, alongside [the earlier dyadic failure and repair](frame31.md).

The square-layer calculation cannot supply the progression, admission, twist, design or lengths on the RH field. The [connection requirements](priority26.md) at J12 and J16 remain unchanged.
