# The actual flag coefficients at every intermediate stage

Fix one source host, its selected parameters and the same real $PP$ throughout the comparison. Write $i=0,\ldots,m-2$ for the intermediate stages,

$$
\ell=k-1,\qquad a=i+1,\qquad p=\ell+a,\qquad q=m-a,\qquad N=p+q .
$$

Here $\ell$ counts the initial entries of the weight. Write $C$ for a connected component. There are $f$ representatives $\tau$ of conjugate embedding pairs. For a vector $y$ of length $s>1$ the flag coefficient is
$t(y)=\sum_j(y_j-\bar y)^2/(s^2-1)$; set $t=0$ for a line, whose centered discriminant vanishes. Denote the coefficients of the first $p$ and last $q$ entries by $t_{+,\tau}$ and $t_{-,\tau}$.
[Ranks at each stage](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/NumbersLemmas.lean#L376-L377);
[root order and conjugation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ChernRootSubstitutionWeightLineBundleEqLinRoot.lean#L10-L44).

**One sequence computes every stage.** 
Let $d=f\binom N2$, $T=\lceil PP^2d^2k/m\rceil$ and $J=T+d+1$. All three are independent of $i$. Put $\lambda_{\tau,n}=\mathtt{lamAt}(D.\mathtt{hc}\,\tau,n)$ for $0\le n<N$. Define the integers

$$
g_{\tau,n}=\left\lfloor\frac{\lambda_{\tau,n}-\lambda_{\tau,n+1}+1}{J}\right\rfloor,\qquad
 y_{\tau,0}=0,\qquad y_{\tau,n+1}=y_{\tau,n}-g_{\tau,n}.
 \tag{C1}
$$

Under the source's parameter-choice and step hypotheses, the exact coefficients are the variance coefficients of $y_{\tau,0:p}$ and $y_{\tau,p:N}$, with the right endpoint excluded. This works even when the consecutive parameters have unequal gaps.

Indeed consecutive $\lambda$'s have integral difference. On the positive block the undivided entry is, up to a common constant, the floor of $\lambda_{\tau,n}+e_i+n+\text{constant}$. On the negative block the source reverses the conjugate index and negates a floor. In increasing global index this gives a ceiling of $\lambda_{\tau,n}+e_i+n+\text{constant}$. The source proves that its intermediate natural-number truncations retain these entries. Taking consecutive differences in either block gives $\lambda_{\tau,n}-\lambda_{\tau,n+1}-1$ exactly. The integral quotient adds $2$ and divides by $J$ at every internal gap. The separate correction on the cut between $p-1$ and $p$ changes only the relative translation of the two blocks. The later shift by $3N$ on the tail, a common determinant shift, and reversing or negating a complete block all preserve its variance. Thus the same $y_\tau$ works for every cut. If $V_s$ is the centered square sum of its first $s$ entries, then $V_{s+1}=V_s+s(y_s-\bar y_{0:s})^2/(s+1)$. Running the same update backwards gives all suffix values.
[Divided weight and length](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean#L26-L49);
[dimension and chosen quotient](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/QuoIff.lean#L33-L56);
[head gaps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/AnchoredWeightIndefiniteLiftGaps.lean#L194-L242);
[tail gaps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/AnchoredWeightIndefiniteLiftGaps.lean#L268-L281);
[the two quotient rules](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/DividedWeightUnique.lean#L44-L67).

**Exact formula on the explicitly constructed family.** 
The source's explicit validity condition *Val.hc* gives Harish--Chandra parameters with first $\ell$ entries $\lambda_{\tau,n}=4\Delta(\ell-1-n)$, followed by $\lambda_{\tau,\ell+j}=-(B_\tau+2hj)$. Here $\Delta=\mathtt{Delv}$ and $2h=\mathtt{h0v}$ are common. The integer $B_\tau$ varies with the place and is independent of the binary code word in the simultaneous construction. This specializes (C1) to every host satisfying *HCVal*. The abstract gap inequalities alone do not force arithmetic progressions. Set

$$
A=\left\lfloor(4\Delta+1)/J\right\rfloor,\quad
 B=\left\lfloor(2h+1)/J\right\rfloor,\quad
 U_\tau=\left\lfloor(B_\tau+1)/J\right\rfloor,\quad
 s_a=\tfrac12\bigl((\ell-1)A+(a-1)B\bigr).
$$

Then

$$
\begin{aligned}
 (p^2-1)t_{+,\tau}
    &=\frac{\ell(\ell^2-1)A^2+a(a^2-1)B^2}{12}
       +\frac{\ell a}{p}(U_\tau+s_a)^2,\\
 t_{-,\tau}&=\begin{cases}qB^2/12,&q\ge2,\\0,&q=1.\end{cases}
 \end{aligned}                                                    \tag{C2}
$$

To see this, translate the head so that its last cloud entry is zero. Its two progressions have entries $(\ell-1)A,\ldots,0$ and $-U_\tau,\ldots,-U_\tau-(a-1)B$. An arithmetic progression of length $n$ and step $h'$ has centered square sum $n(n^2-1){h'}^2/12$. Combining two samples adds to their within-sample sums the square of their mean difference times $\ell a/p$. Their mean difference here is $U_\tau+s_a$. The tail is one progression. In particular the tail coefficient agrees at every place. The ordering of the head coefficients by $U_\tau$ is the same at every stage.
[The explicit host contract](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L93-L115);
[two progressions and their common spacings](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsHcParamOfCode.lean#L12-L39);
[simultaneous realization for the code words](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsHcParamOfCode.lean#L204-L236).

Before division the thin places share $\lceil w''\rceil$, a top place indexed by $t$ has $B_\tau=b_t+\lfloor b'/x\rfloor$, and all thick initial nodes lie in $[\lceil b\rceil,\lceil b\rceil+u)$, where $u$ is the number of roots of unity of the host field. In fact the thick nodes give at most two adjacent values after division. The cyclotomic inclusion gives $\varphi(u)\le 2f$. The product formula $u/\varphi(u)^2=\prod_{\ell^\nu\Vert u}\ell^{2-\nu}/(\ell-1)^2\le2$ gives $u\le8f^2$. The source budget has $PP\ge f^2N^5$, hence $J>u$. The entire host therefore has at most $\#\mathrm{TT}+3$ distinct $U_\tau$. In the explicitly constructed witness only one thick place can carry the extra unit after division.
[Initial nodes and the single thick-place shift](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsHcParamOfCode.lean#L144-L174);
[the budget lower bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/BudgetOfSizeAndWeight.lean#L136-L147).

**Which signed degrees remain.** 
At a given stage and on a given compact test let $x_{+,\tau},x_{-,\tau}$ be the second arithmetic Chern character degrees of the corresponding blocks. Put $X=\sum_\tau(x_{+,\tau}+x_{-,\tau})$ and $H_j=\sum_\tau U_\tau^j x_{+,\tau}$ for $j=0,1,2$, with $U_\tau^0=1$. Write

$$
\alpha_a=\frac{\ell a}{p(p^2-1)},\qquad
 \beta_a=\frac{\ell(\ell^2-1)A^2+a(a^2-1)B^2}{12(p^2-1)},\qquad v_a=t_- .
$$

The entire signed second-character sum is exactly

$$
\sum_\tau(t_{+,\tau}x_{+,\tau}+t_{-,\tau}x_{-,\tau})
 =v_aX+(\beta_a+\alpha_a s_a^2-v_a)H_0
          +2\alpha_a s_a H_1+\alpha_a H_2 .                       \tag{C3}
$$

Thus across all intermediate stages the coefficient rows span at most four directions, with at most three further moments once the scalar is known. No averaging of arithmetic degrees is required for (C3). On corrected integral blocks, the established one-sided comparison for $X$ can be used with $v_a\ge0$ when bounding the negative of (C3). If $q=1$ one may alternatively assign each tail its own head coefficient before treating the full centered discriminant, because the centered discriminant of a line is zero. Such a reassignment changes the separated determinant-square and second-character sums equally.

The coefficients in (C1)--(C3) do not involve $C$. In the pinned component sum the component index enters the intersection functional and its roots. Therefore (C3) holds on each component and remains valid after summing the corresponding moments. The classes, tests and degrees can change between components and between stages. The rank bound on the coefficient rows gives no sign or bound on $H_0,H_1,H_2$ and needs no assertion that a fixed terminal cycle descends.
[Component dependence of the intersection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/AmpleOnAbelianBase.lean#L140-L162);
[individual arithmetic model](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/IsHtFunGenericIff.lean#L112-L131).
