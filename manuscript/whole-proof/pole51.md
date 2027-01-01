# Choosing a center with just one nearest pole

[The released lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauNearest.lean#L36-L109) avoids an exceptional set formed from every ordered pair, including pairs irrelevant to the minimum. There is a sharper finite test. **With $n$ poles in the retained disk, any $n$ distinct heights in the allowed interval include a valid center.** One can replace $n$ by the number of distinct pole heights. The bound is optimal for arbitrary choices of probes. A prescribed grid also gives a quantitative margin.

## Where the lemma is needed

[The dichotomy](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauDichotomy.lean#L24-L61) starts from a pole to the right of the proposed boundary. In the shifted branch, the open disk centered at the real point $\sigma$ with radius $D\le\sigma-\theta$ is pole-free, but some pole $\rho_1$ has horizontal distance $a_1=\sigma-\Re\rho_1<D$. All poles lie strictly to the left of $\sigma$. The actual hypotheses for selecting the center require only $D<\sigma$, the pole and horizontal inequalities, and local isolation at every point of positive real part. Isolation only at members of the pole set would allow accumulation at another point.

Keep exactly the released choices
$$
 b_1=\Im\rho_1,\quad
 \varepsilon=\tfrac12\min(D-a_1,\sigma-D),\quad
 I=(b_1-\varepsilon,b_1+\varepsilon),\quad
 F=Z\cap\overline B(\sigma+i b_1,D+\varepsilon).
$$
Since $D+\varepsilon<\sigma$, [compactness and isolation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauFinite.lean#L9-L26) give a finite set containing $\rho_1$. At any $y\in I$, put $c=\sigma+i y$. Then $|c-\rho_1|<D$ and every pole outside $F$ has distance greater than $D$ from $c$.

## Counting ties at the minimum

For a pole with horizontal distance $a>0$ and height $b$, subtract $y^2$ from the squared distance. What remains is the affine function $a^2+b^2-2by$. At any common height $b$ only the smallest $a$ can win. It is unique because all horizontal distances are positive and the poles are distinct. Write $m$ for the number of remaining lines.

Order the heights $b$ increasingly and label them from 1 to $m$. If $y<y'$ and indices $i,j$ minimize at $y,y'$ respectively, adding their two optimality inequalities gives $(b_j-b_i)(y'-y)\ge0$. Thus $i\le j$. At a tie the smallest winning index is strictly less than the largest. Charge the gap immediately after the smallest winning index to that height. Every later tie starts at or beyond the earlier largest index, so the charges are distinct. There are at most $m-1$ tie heights, even when several poles tie together. A tie between two farther poles does not matter.

At a height with a unique nearest pole $p$, put $d=|c-p|$ and let $r$ be the minimum of $D$ and all distances to other poles in $F$, taking $D$ when there are none. Then $0<d<r\le D$ and the **open** ball of radius $r$ contains only $p$ among the poles. This supplies exactly the conclusion at [lines 38–39](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauNearest.lean#L36-L39). The selected height need not avoid the larger exceptional set in the implementation.

**Sharpness.** Take $\sigma=2$, $D=3/2$, $\theta=1/2$, and the finite set
$$
 Z=\{1+i(2+j/(4n)):0\le j<n\},
$$
with $j=0$ distinguished and $n\ge1$. Here $\varepsilon=1/4$, $F=Z$, all poles lie outside the real-center disk and every adjacent midpoint $2+(2j+1)/(8n)$ is a tie in $I$. These $n-1$ heights defeat that many probes. This example meets the geometric hypotheses including the extra free disk in the shifted branch. No realization of the entire transform and window assumptions is asserted.

## A center with a margin

Partition $I$ into $m$ equal intervals, with half-length $h=\varepsilon/m$. At least one open subinterval contains no minimum tie. At its midpoint $y$ the same pole $p$ minimizes throughout that open interval, since a change would require a tie. It still minimizes weakly at the endpoints by continuity. For each competitor $q$ in $F$ let
$$
 L_q=\begin{cases}
  2h|b_q-b_p| & b_q\ne b_p,\\
  a_q^2-a_p^2 & b_q=b_p .
 \end{cases}
$$
The affine difference of squared distances is nonnegative at both endpoints, so its midpoint value is at least $L_q>0$. Also $d\le a_1+\varepsilon-h\le D-\varepsilon-h$. If another pole sets $r$, divide its squared gap by $r+d\le 2D$. Thus
$$
 r-d\ge \min\left(\varepsilon+h,\min_{q\in F\setminus\{p\}}L_q/(2D)\right)
$$
with empty minimum interpreted as infinity. Testing the midpoint gaps and selecting the largest $r-d$ gives at least this guarantee for the certified subinterval. There is no positive lower bound depending on $n,D,\varepsilon$ alone. For two poles of equal real part separated by an arbitrarily small vertical offset, the difference of their distances is at most that offset at every center.

[The consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83-L135) at lines 92–114 uses $e=(d+r)/2$ as a common Cauchy radius. It is strictly above $d$, strictly inside both relevant disks and at most $\sigma-\theta$. The shifted disk has one simple pole. The real disk has none. [The window estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L39-L58) works for every height after selecting its moment, so the finite center choice preserves the quantifier order. [The separate real-pole branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L136-L166) uses a real residue sign. [The final consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13-L22) transfers the resulting bound to the character family.

[The exact tests](pole51.py) enumerate pairwise crossings and check the minimum directly, using rational squared distances. For 1,471 sets, 2,844 safe grid midpoints passed the isolation and margin tests. In 1,085 sets some poles are discarded by the initial disk. In 1,085 sets a minimum tie occurs, including 381 with several distinct tie heights. The tests also check 32 sharp families, a triple tie and a tie above the minimum. These are geometric checks. The proof of the bound uses the affine comparison.

## What the earlier application establishes

The [two comparisons](pole51-uses.csv) refer to one earlier application. Nyandwi, Hägg, Kurujyibwami and Uwimbabazi, [arXiv:2604.05189v1](https://arxiv.org/abs/2604.05189v1), study rational functions with simple poles and iterates of a monic constant-coefficient differential operator. The [archived version](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/provenance.json#L1-L10) was retrieved on 5 October 2026.

**A12, constituent.** [Lemma lem_growth_m](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/source0.tex#L398-L407) takes uniqueness as an input. Its [proof](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/source0.tex#L437-L442) selects a strictly larger closed disk with no competing pole. In [Step 1 of Theorem thr5:mainm](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/source0.tex#L529-L538), the point already lies off the Voronoi diagram and the pole set. There is no movement along a prescribed line or common cap for two disks. The new finite selection argument earns no historical credit.

**A13, comparable method.** The same proof subtracts the nearest simple principal part, applies [Cauchy’s estimate](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/source0.tex#L409-L432) to the regular remainder at the larger radius, and [differentiates the pole](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/source0.tex#L443-L451). The [strictly smaller remainder rate](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/source0.tex#L472-L482) makes the leading term survive. The consumer uses this to obtain a positive root limit and eventual nonvanishing. The target [patches the remainder across the pole](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauPoleAsym.lean#L19-L79), uses [an inner circle](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauCauchy.lean#L9-L35), and subtracts the explicit contribution after factorial normalization. The historical proof uses a general operator, with nonzero constant coefficient in the actual application. Its termwise Cauchy bound supplies the comparison at every derivative order. The root limit alone would be too weak.

This is a third application alongside [Flajolet and Sedgewick and Wilf](receipts/whole44.csv), with no change to the number of first or second gaps. [The authors acknowledge earlier work](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197937/source0.tex#L65-L68) by Bøgvad and Hägg, also represented in [the initial A12 evidence](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/f4e4b8c4e46dea22ffbf537ac2527086d1cc5613/data/historical-evidence.csv#L24-L26). One author overlaps. No independence claim follows, and the enclosing comparison J07 still requires the full combination.
