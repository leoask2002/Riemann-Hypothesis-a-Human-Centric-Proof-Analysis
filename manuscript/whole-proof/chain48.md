# What vanishes after a shifted substitution?

The [four comparisons](chain48-uses.csv) use two primary TeX versions archived on 5 October 2026. One earlier calculation earns local credit for body 203032. The same calculation pays a denominator on a tree. A different paper gives a close comparison with the Frobenius minor. Neither work supplies [G31](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) or the [J20 meeting](j20-review.md).

## What must be applied

[The local theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132-L155) works over any commutative ring with $w^2=p$. Write $q=p^e$, $U=uM$ and $V=u'N'$ with $M_{ij}^q\equiv N'_{ij}\pmod p$. Both input rows vanish away from index zero modulo $w$. For each column $c$, this implies

$$
 w\mid D=V_c U_0^q - V_0 U_c^q.
$$

Indeed modulo $w$ both products reduce to $u'_0 u_0^q N'_{0c} N'_{00}$. This argument uses neither cancellation of $w$ nor invertibility. [The caller](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L157-L220) supplies weighted polynomial rows and the Witt congruence, then applies divisibility to each coefficient. See [the original test and earlier failures](minor32.md).

## One mixed-characteristic use at the local method level

Shalini Bhattacharya and Arathy Venugopal, arXiv:2605.03424v1, [Lemma T](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L411-L425), use two outward substitutions on the Bruhat–Tits tree. Their [polynomial and Lemma F](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L758-L807) give $F(X,Y)=Y^r-X^{r-1}Y$. They [apply part (b) to discard shifted branches of the image of the radius-two term](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L1243-L1250). The [theorem and trial function](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L1003-L1025) require $k=r+2\ge4$ and $0<\nu=v_2(a_2)<1$, with $r>3$ in this portion of the proof. Thus $p=2$, $q=2^e$, $r=1+q$ for every $e\ge2$ are in range.

Put $L=2Y-X$. The two actual terms in the shifted polynomial are $L L^q$ and $L X^q$. The following identification is ours. It fixes the matrices by the substitution and its entrywise powers before the subtraction. In $\mathbf Z_2[\sqrt2][X,Y]$ use $w=\sqrt2$, $c=1$ and

$$
 u=(X,2Y),\qquad M=\begin{pmatrix}1&-1\\0&1\end{pmatrix},\qquad
 u'=(L,0),\qquad N'=M^{[q]}=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

Thus $U=(X,L)$ and $V=(L,L)$. The off-axis entries are divisible by $w$ and the congruence holds exactly. We have $D=-F(X,L)$. Each summand reduces to the **nonzero** polynomial $X^{q+1}$ modulo $w$. On lines 800–807 the authors expand the shifted power, cancel the pure terms $(-X)^r$ and $X^r$, and isolate the higher terms containing powers of 2. That cancellation is necessary. If the second coefficient $V_1$ is replaced by zero, the shifted term alone survives modulo $w$.

**Credit boundary.** The authors apply the weighted substitution, cancellation of the leading row and deduction of coefficient divisibility. Their computation permits a stronger lower bound. The column coefficients outside the powers coincide and the second input row is supported at zero already. This is **W for that method**. Requiring two independently varying rows, a general coefficient matrix or a proof on the actual Witt family with $p\ge5$ withholds it. The prime restriction on the surrounding construction is absent from body 203032. The source does not formulate a general matrix theorem.

### Independent check of the exact cost

For $1\le j\le q$, the binomial coefficient $\binom qj$ has valuation $e-v_2(j)$ since $\binom{q-1}{j-1}$ is odd. This follows from $(1+z)^{q-1}\equiv 1+z+\dots+z^{q-1}$ modulo 2. In $L^q-X^q$ the constant in $Y$ cancels, leaving coefficients of valuation $e+j-v_2(j)\ge e+1$. Multiplication by $L$ keeps the coefficient of $X^q Y$ at valuation exactly $e+1$, since the coefficient there is $2q$ in $F(X,L)$. In contrast, $F(X,2Y)$ has minimum coefficient valuation one.

Use the source's [choice of denominator](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L957-L983). Set $b=v_2(\beta)=\min\{e,v_2((a_2^2-2r^2)/(2a_2))\}$ with the usual infinite valuation at zero. The shifted term multiplied by $r/(a_2\beta)$ has valuation $e+1-\nu-b>0$. At $a_2=\sqrt2$, $v_2(1-r^2)=e+1$ so $b=e$. The valuation after division is exactly $1/2$, **one uniformizer**, while the unshifted term has valuation $1/2-e<0$. The weaker one-power conclusion by itself would not justify division at this cost.

### J20 · Radius and denominator on the same functions

This earns **T** for a trade-off. In the trial function above the factor $(2r/a_2)^{n-2}$ increases the valuation by $1-\nu$ per step. The authors [combine three contributions on a common radius](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L1252-L1272). Their method belongs to a [line of work they trace to Breuil](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L135-L144).

**Our cutoff check.** In this odd family the polynomials $F,G$ have a unit coefficient. At $n\ge3$ the two tails separately have coefficient valuation $(n-2)(1-\nu)-\nu-b$ wherever prescribed. Thus the smallest integer cutoff at least two beyond which every further individual trial term has positive valuation is

$$
 N_* = \max\{2,1+\lfloor (1+b)/(1-\nu)\rfloor\}.
$$

This follows by solving the strict inequality. [The integral Hecke substitutions](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/199789/source0.tex#L225-L234) preserve positive valuation, so removing such terms also preserves the reduction of the image. Replacing $b$ by $e$ gives the paper's sufficient cutoff. At $a_2=\sqrt2$ this is sharp for this separate-term test, $N_*=2e+3$. If $\nu<1/2$ then $b=\nu-1$, and if $\nu>1/2$ then $b=-\nu$. Both give $N_*=2$. No claim of optimality is made after cancellations. This computation has no common period, height estimate or second cost of the kind required at J20.

## A twisted minor on a Frobenius orbit

[The TeX byline](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188400/source0.tex#L129-L130) reads Srijeet Bhattacharjee, Eknath Ghate, Shivansh Pandey and Sriram Veerapaneni. The archive metadata repeats one comma. Their arXiv:2511.02299v1 [credits Ghate and Jana](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188400/source0.tex#L188-L199) for the twisted Dickson forms $\theta_i=x_i y_{i-1}^p-y_i x_{i-1}^p$, indices cyclic modulo $f$. Over $K=\mathbf F_{p^f}$ the [proof of Proposition iso1](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188400/source0.tex#L1203-L1227) gives the product character $\det^{\sum j_i p^i}$ for $\prod_i\theta_i^{j_i}$. In [Theorem principal](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188400/source0.tex#L1512-L1518) they assume $r_i\ge m+mp^f+p^f$. They [differentiate the intersection identity](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188400/source0.tex#L1528-L1562) to show that the coefficient $Q$ vanishes on the orbit.

**A direct check and its limit.** Let $\alpha$ have rows $(a,b),(c,d)$ and be invertible over $K$. Substitute
$$
 (x_i,y_i)=(c,d)^{[p^i]}+t_i(a,b)^{[p^i]}.
$$
Bilinearity and $p^f$-periodicity give exactly
$$
 \theta_i=\det(\alpha)^{p^i}(t_i-t_{i-1}^p).
$$
With all $t_i=T$ in $K[T]/(T^2)$ and $w=T\ne0$, we have $w^2=p=0$. Take $M$ with rows $(c,d),(a,b)$ twisted by the preceding Frobenius index, $N'=M^{[p]}$ and $u=u'=(1,T)$. Body 203032 with $e=1$ gives $D=-\theta_i=-T\det(\alpha)^{p^i}$, divisible by $T$ but outside $(T^2)$. This reformulation is our own. The source uses evaluation and differentiation in characteristic $p$, so receives **C** for the minor and **C** for combining the powered factors at G31. It never supplies the weighted reduction in mixed characteristic or the required lift sequence.

### Why ordinary derivatives can fail and how to check the inference

At $m<p$ the product of derivatives of order $m$ yields the nonzero scalar $(m!)^f\prod_i\det(\alpha)^{mp^i}$ multiplying $Q$ at the point. At $m\ge p$ the scalar on line 1551 is zero. In particular nonvanishing of the determinant alone no longer implies the conclusion on line 1558. Naive coefficient extraction in the original $t$ variables also fails. For $f=2$, $m=p$, the coefficient of $t_0^p t_1^p$ in $(t_0-t_1^p)^{p+1}$ is $-(p+1)\ne0$ in $K$, although this term is a multiple of the forbidden power. It can be multiplied by a factor with constant value one without changing this example if the multiplier is identically one on the chart, using the linear coordinate dual to the base vector in each pair.

**Repair for this inference.** Set $s_i=t_i-t_{i-1}^p$. The formal inverse is $t_i=\sum_{j\ge0}s_{i-j}^{p^j}$. It converges in the power series topology and substitution telescopes in both directions. Extract the coefficient of $\prod_i s_i^m$ in the equality $Q\prod_i\theta_i^m=\sum_i A_i\theta_i^{m+1}$. Each right-hand summand contains a forbidden exponent and the left side gives $Q$ at the base point times a unit. This yields the required vanishing for every $m$ without a factorial. This check concerns only that implication. It does not certify the rest of the representation-theoretic argument.

[Exact tests](chain48.py) check nine shifted polynomial identities, 220 cutoff cases, all 374,400 invertible matrices over the field of 25 elements, 48 truncation settings and four coefficient obstructions. Neither pair of records from the same paper establishes independence.
