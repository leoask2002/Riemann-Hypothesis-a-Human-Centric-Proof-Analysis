# G13 to G14. The trace cost before summing characters

The two fixed marks in [the signed calculation](g14-signed.md) allow a smaller comparison **before** forming any orbit norm. With the trace lists used in the release the resulting upper bound is twice the logarithm of the order of a finite quotient, after removing irrelevant prime factors. Its local exponents are sums of characterwise minima. Even the minimum of two norms at a *single kernel* can charge arbitrarily more on scalar data satisfying the trace bounds.

This is a conditional mathematical reduction on the original hosts. It requires the one-character implication and, for the explicit quotient, the indicated trace classifiers. It supplies neither the deformation argument nor the automorphy and counting theorems. It does not change the Lean proof.

## Where the comparison can be made

[`UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49-L54) uses `HypothesesH'`, a witness to `LemmaK`, `KatoTwoW` and `AutomorphyUnramifiedCoefficientsAlt`. It passes two suppliers to [`propGK_of_numberU3U_of_oneCharU`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110-L172). The proof first uses singletons to separate all admissible traces, then calls the one-character implication and bounds its selected sets by the same uniform integer. [`PropGK`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean#L36-L52) has already summed a kernel orbit. [`corGK`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGSumLog.lean#L37-L73) uses the second mark at the excluded prime of the first and charges both integers. [`countI`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CountI.lean#L22-L41) selects primes before the host and [sums over kernels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CountI.lean#L58-L91). The target is [`CountI`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L58). [`sumOut`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L50-L59) uses the [finiteness conclusion on singletons](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L119-L132) and the [weighted inequality on a filtered set](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L167-L177).

Fix a primitive $\chi$ of modulus $m$ and order $o$. Use $K=K_*(p_K)=\mathbb Q(\sqrt{-p_K})$, $D=|\operatorname{disc}K|=p_K$ and $P=$[`Bchi`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L50-L67). Take a [host with `Big t`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L148-L192) at [primes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L26) $q,d$ and dyadic exponent $a$. Put
$$
 N=\operatorname{lcm}(2^{a+2},m)qd,\quad
 \Gamma=(\mathbb Z/N)^\times/H,\quad n=|\Gamma|,\quad \gamma=[-1].
$$
Here $H$ imposes $\pm1$ at $2^{a+2}$, the kernel of $\chi$ at $m$ and squares at $q,d$. Conjugation $\gamma$ has order two by reduction at $q$. For $1\le h<t$ let $X_h$ be all characters of $\Gamma$ of [parity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L104) $\epsilon=(-1)^h$ at $\gamma$. There are $r=n/2$ such characters over a splitting field. Set
$$
 I_h=\{\ell\text{ prime}\mid \ell\ne2,\ \ell\notin P,\ (\ell-1)\nmid 2h\}.
$$
These are the [Case I](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L208) primes used here. Since [`hostIndex`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/HostIndex.lean#L67-L71) gives $n\mid 2^{a+2}o$, they are prime to $n$, even when they divide $N$. Choose an embedding of $K$ into the given closure $\Omega$ of $\mathbb Q$ as in `countI`. [`gdOfHost`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/GdOfHost.lean#L37-L39) supplies **all** [`GD` conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L9-L22) for the coefficient characters, including the local component, field and kernel conditions.

Fix $b_1\mid(30mD)^2+1$ and $b_2\mid(30mDb_1)^2+1$ prime. They are distinct, $1\bmod4$, at least seven and avoid $30ND$ on every host since $q,d\equiv3\bmod4$. Fix $w_j\mid b_j$ with $Q_j=\operatorname{Nm}(w_j)=b_j^{f_j}$, $f_j\in\{1,2\}$. The congruences follow from the element of order four in each residue field. These choices depend only on $\chi$. The threshold witnesses of `CountI` may be $2,3$.

## What simultaneous separation is needed

At $\ell\in I_h$ and each $\theta\in X_h(c_\ell)$ over a given [coefficient DVR](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L10-L15), take any $j$ with $\ell\ne b_j$. Use a place of $\Omega$ above $w_j$, Frobenius $\sigma$ at $Q_j$ and $\iota:\overline{\mathbb Q}_\ell\simeq\mathbb C$. In [`OneCharU_s`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L49-L59) insert **$\sigma^{-1}$**. With $B_j=Q_j^h$ and $z=\theta(Q_j)^{-1}$ in the local algebraic closure, [the Frobenius computation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L34-L53) and [`t_eq`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L84-L93) give the [target](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L121)
$$
 T_j(z)=B_j^{-1}z+1+B_jz^{-1}.
$$
Write $g_\rho=\operatorname{tr}\rho(\sigma^{-1})-T_j(z)$ for the gaps over the union of [`Adm3U_s` at $N$ and `Adm2A` at $ND$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L27-L45). The implication needs $g_\rho\ne0$ for **every** admissible $\rho$ at this choice. It gives [finiteness of `Vlen` and an upper bound on `Vn`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L114-L120) by twice a sum of [normalized valuations](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/Rigid0.lean#L10) over **some** finite set, without repeated isomorphism classes. The set is supplied after separation. The [one-character proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FOneCharU.lean#L75-L95) includes reduction to unramified coefficients and still uses both rigidity inputs.

Consequently the following weaker scalar test suffices at this consumer. For each choice put
$$
 S=\sum_{[\rho]}\max(0,v_\ell(g_\rho)),\qquad v_\ell(\ell)=1,
$$
using suprema of finite sums and setting $S=+\infty$ if any gap vanishes. The latter is a separate convention, since the real logarithm in `vl` cannot detect a zero gap. Take $s_{\ell,\theta}$ to be the infimum over the available marks, places, Frobenii and isomorphisms. Keep $\Omega$, the embedding of $K$ and the coefficient data fixed. If the infimum is finite, some choice has finite $S$, giving finiteness first. Applying the implication at every finite choice gives $Vn\le 2s_{\ell,\theta}$, without needing attainment. Thus a uniform polynomial bound in $Nt$ on
$$
 2\sum_{\ell\in L}\log\ell\sum_{\theta\in X_h(c_\ell)}s_{\ell,\theta}
 \qquad(L\subset I_h\text{ finite})
$$
suffices. Choices can depend on the character. A different mark for every **representation** would not give the required common separation for that character. This test need not be necessary for `CountI`. It does not recover the [uniform integer for arbitrary indexed families](g13.md).

## Two Laurent polynomials supplied by the proof

The active [`UpperTheory.GalN.V.Win.TrData` and `Classifies`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/WinDefs.lean#L70-L90) give slots $s$ with traces $t_{js}$ permuted by all automorphisms of $\mathbb C$,
$$
 |t_{js}|\le\sqrt{Q_j}+2,\qquad B_j t_{js}\text{ integral over }\mathbb Z.
$$
A common slot implies isomorphism and the trace at $\sigma^{-1}$ is $\iota^{-1}(t_{js})$. Keep all multiplicities. [`KeepNumU`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/KeepNumU.lean#L23-L46) uses the [CM list](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FrobeniusTraceCountBoundOfCmEigensystemCount.lean#L409-L461) at $N$ and the [rational list](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FrobeniusTraceCountBoundOfCmEigensystemCount.lean#L348-L398) at $ND$ with power $f_j$. It [converts the admissibility predicates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/KeepNumU.lean#L74-L80) and uses [the disjoint sum of slots](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/WinDefs.lean#L92-L126). The combined list is fixed before the local choices. With $Y=N(h+1)$ its size satisfies
$$
 L_j\le c_1Y^{A_1}+c_2(DY)^{A_2}\le C Y^A,\qquad
 A=\max(A_1,A_2),\quad C=c_1+c_2D^{A_2}.
$$
This sharpens the [addition of exponents](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/KeepNumU.lean#L47-L73) by using $Y\ge1$.

Form
$$
 F_j(Z)=\prod_s \left(B_j(t_{js}-1)-Z-B_j^2Z^{-1}\right)
        \in\mathbb Z[Z,Z^{-1}].
$$
The coefficients are algebraic integers fixed by every automorphism of $\mathbb C$, hence integers. For $|Z|=1$ each factor has modulus between $B_j^2-B_j(\sqrt{Q_j}+3)-1>0$ and $2B_j^2$, since $B_j\ge Q_j\ge7$. This separates all slots simultaneously, also after transporting any root of unity by $\iota$. For $\ell\ne b_j$, $B_j$ is a unit and each factor is integral locally. Every finite set of distinct admissible isomorphism classes injects into the slots by choosing representatives. Therefore
$$
 s_{\ell,\theta}\le
 \min_{j:\ell\ne b_j} v_\ell F_j(\theta(Q_j)^{-1}).
 \tag{1}
$$
The right side no longer involves the choice of $\iota$ or Frobenius. The two lists require no matching of slots across the marks.

## One exact integer for the right side of (1)

Put $R=\mathbb Z[\Gamma]/([\gamma]-\epsilon)$, writing $[g]$ for a group basis element. It is free of rank $r$ by pairing elements differing by $\gamma$. Write $g_j$ for the image of $Q_j$ in $\Gamma$, $x_j=F_j([g_j]^{-1})$, and $\Delta_j=|\det(m_{x_j}:R\to R)|$. Splitting the characters over $\mathbb C$ gives
$$
 0<\Delta_j=\prod_{\theta\in X_h}|F_j(\theta(g_j)^{-1})|,\qquad
 \log\Delta_j\le r L_j(2h\log Q_j+\log2).
$$
Define
$$
 u_j=b_j^{v_{b_j}(\Delta_{3-j})}x_j,\quad
 M=|R/(u_1,u_2)|,\qquad M_I(h)=\prod_{\ell\in I_h}\ell^{v_\ell(M)}.
$$
Equivalently $M$ is the positive gcd of all maximal minors of the block matrix $[m_{u_1}\ m_{u_2}]$. Then
$$
 v_\ell(M)=\sum_{\theta\in X_h}
 \min_{j:\ell\ne b_j} v_\ell F_j(\theta(g_j)^{-1})
 \qquad (\ell\in I_h).
 \tag{2}
$$

**Proof.** At $b_j$, the factor $b_j^{v_{b_j}(\Delta_{3-j})}$ is a unit multiple of $\Delta_{3-j}$ locally. The adjugate gives $\Delta_{3-j}R\subseteq x_{3-j}R$, so $u_j$ is redundant and $u_{3-j}$ differs from $x_{3-j}$ by a unit. Away from both marks both rescalings are units. Extend $\mathbb Z_\ell$ to the integers of a finite unramified extension splitting $\mu_n$, possible since $\ell\nmid n$. The length is unchanged, as each residue-field factor extends to one residue-field factor. The integral character idempotents with denominator $n$ split the ring into the factors of parity $\epsilon$. In each DVR the quotient by the available entries has length equal to their minimum valuation. This proves (2). In particular, all these full-list costs are integers even if individual gaps have fractional valuation. At primes dividing $n$ no such splitting is asserted.

The index $M$ divides the gcd of $\Delta_1,\Delta_2$ corrected to take $\Delta_{3-j}$ at $b_j$, since locally the two-generator quotient is a quotient by either available generator followed by a further quotient. Thus $M\mid\Delta_1\Delta_2$. The index after filtering in (2) records the full-slot bounds exactly. Unused slots or a smaller selected set can make the true cost lower.

Every coefficient character injects into the split list by its values in the local algebraic closure. Thus for every allowed finite $L$ the required lengths are finite and
$$
 \sum_{\ell\in L}\log\ell\sum_{\theta\in X_h(c_\ell)}Vn_\ell(h,\theta)
 \le 2\log M_I(h)
 \le n C Y^A\big(2h\log(Q_1Q_2)+2\log2\big).
$$
Even **summed over all weights**, the cost has the bound
$$
 2\sum_{1\le h<t}\log M_I(h)
 \le \frac{o C}{4}N(Nt)^A\big(\log(Q_1Q_2)+\log2\big).
 \tag{3}
$$
Indeed $n\le 2^{a+2}o\le No/(qd)$, $qd>(2t+1)^2$, $\sum_{h<t}2h=t(t-1)$ for positive weights and $2(t-1)\le t^2$. The fixed multiplier can be absorbed into a further power of $Nt\ge16$. Equation (3) already pays for the whole Case I contribution. The remaining exterior and interior estimates and the other sign still require their own arguments.

## How much nonvanishing and height suffice

For a weaker list hypothesis keep classification, the integral factors and the integer Laurent polynomials, but drop the bounds on sizes and complex moduli. For the full-slot method it suffices that

* no complex character in $X_h$ gives a zero at both marks,
* $\Delta_{3-j}\ne0$ whenever $b_j\in I_h$,
* $\log M_I(h)$ has a uniform polynomial bound in $Nt$.

In this version set $u_j=x_j$ when $b_j\notin I_h$, using the correction above only at active marks. The first condition makes the two-generator quotient finite by splitting over $\mathbb C$. The second handles the marks where only one evaluation is available. With zero given infinite valuation in the minimum, the same proof gives (1) and (2). For a fixed character use any minimizing mark, where the product is nonzero. These conditions cover the **lists** even if an entire single-mark determinant can vanish. No determinant upper bound is implicit in the third condition.

For the actual bounded lists there is also a lower check on the cost of a single determinant. Drop $j$ from the notation, put $s=\operatorname{ord}(g\bmod\langle\gamma\rangle)$ and let $g^s=\gamma^\lambda$, $\lambda\in\{0,1\}$. Then
$$
 \Delta=\left|\prod_{z^s=\epsilon^\lambda}F(z)\right|^{r/s},\qquad
 |\log\Delta-2rL\log B|
 \le \frac{2rL}{s}\frac{\tau^s}{1-\tau^s},
 \quad \tau=(\sqrt Q+4)/B<1.
$$
Indeed the possible evaluations form a coset of $\mu_s$, each repeated $r/s$ times by restriction of characters. For each trace $T$, factor $Z^2-B(T-1)Z+B^2$ with roots $\alpha,\beta$. After scaling by $B$ the roots have product one, so the larger modulus is at most $|T-1|+1\le\sqrt Q+4$. Thus $|\alpha|,|\beta|\ge1/\tau$. In the product over the roots of $Z^s-\epsilon^\lambda$, each of $\alpha^s-\epsilon^\lambda$ and $\beta^s-\epsilon^\lambda$ contributes an error of at most $\tau^s/(1-\tau^s)$ in the logarithm after removing its leading power. Finally $Q^s\equiv\pm1\bmod 2^{a+2}$, necessarily $+1$ since $Q\equiv1\bmod4$. Successive squaring gives $v_2(Q^s-1)=v_2(Q-1)+v_2(s)$. Hence $s\ge 2^{\max(0,a+2-v_2(Q-1))}$. A large single determinant is therefore compatible with small joint cost.

## A failed comparison at the prescribed marks

Take [the primitive character of conductor one](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/PrimePairSizeCondition.lean#L7-L19), $a=2$, $q=11$, $d=23$, $h=2$, $t=3$. Here $K=\mathbb Q(\sqrt{-7})$ has class number one by the Minkowski bound $2\sqrt7/\pi<2$, $p_1=3$, $P=\{3,7\}$ and `Big t` holds. Both prescribed integers
$$
 b_1=44101,\qquad b_2=85770010664101
$$
are prime and split in $K$. Thus $Q_j=b_j$. The group $\Gamma=C_4\times C_2\times C_2$ has dyadic generator $5$ modulo $16$ up to sign, and $\gamma=(0,1,1)$ in additive notation. The images of the marks are $(1,1,1)$ and $(1,0,0)$, equal modulo $\gamma$. In even parity their inverse evaluations agree.

Take a single rational slot of value $22$ at each mark. These satisfy the scalar `TrData` conditions. At $\ell=73\in I_h$, on $z=1,-1,27,-27$ with $27^2=-1\bmod73$, the respective target rows modulo $73$ are
$$
 (0,2,53,22),\qquad (0,2,22,53).
$$
Each character thus has a unit gap at one mark. Even just the two faithful characters of the dyadic projection have a common kernel and yield a positive cost at each mark after summing. Indeed for a slot $t_j$ let $a_j=B_j(t_j-1)$. The faithful product is $a_j^2+(B_j^2-1)^2$, of valuation one at $73$ for each $j$. With $k$ copies the minimum of the two orbit valuations is $k$ and the sum of the minima is zero.

In fact $M_I(h)=1$ here. The parity quotient gives two copies of the regular $C_4$ action for these operators. On one copy the determinant for one slot is
$$
 (a_j^2-(1+B_j^2)^2)(a_j^2+(B_j^2-1)^2).
$$
The gcd of these two determinants is $32193=3^2\cdot7^2\cdot73$, and neither contains the other mark. The first two primes lie in $P$ and the local calculation eliminates $73$. Repeating the slots creates no new prime support. The same failure occurs even for $t_1=30/B_1$, $t_2=-52/B_2$, both of modulus below one and both $22\bmod73$, with determinant gcd $219=3\cdot73$.

[Exact controls](trace-cost.py) check both examples by integer arithmetic and maximal minors. A further control forces the second determinant to vanish modulo $b_1$ while the first is a unit there, so omitting the mark correction loses the required local contribution. These tests use the original host arithmetic and abstract slots. They assert no realization by automorphic representations and no strict improvement for the actual cohomological lengths.
