# What the invariant calculation determines about torsion

**1271328 · A deduction at the class count.** The [original proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SelmerOrderCounts.lean#L51-L78) uses the size of SelInv to bound the number of elements of $W$ killed by $\ell$. In fact the two groups are isomorphic. In the notation of [the exact descent calculation](selmer38.md), let $T$ be the set of ramified finite primes of $L$ in this layer, $S$ all primes over $\ell$, $r=r_2(L)$ and $\rho_D=\dim_{\mathbf F_\ell}\mathrm{Cl}(\mathcal O_{L,D})[\ell]$ for a finite set $D$ of finite primes. Then
$$
 \dim_{\mathbf F_\ell} W[\ell]= r-1+|T|+\rho_T.
$$
For fixed $L,\ell,c$ with [TopRoot](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/LemmaKOfSteps.lean#L140-L147) the maximum over the layers is $r-1+|S|+\rho_S$. Every sufficiently high layer attains it. This gives the minimum number of generators of the $\ell$-primary part of $W$. The size of that entire part and the kernel of the later map are separate questions.

## Inverting the injection on the original quotient

Start with [Dat](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SelmerOrderCounts/TwoLe.lean#L9-L28). Write $B$ for the torsion subgroup of $Y$, $A=Y/B$, $\delta=g-a$ and $\delta_I=g_I-a$. The map $d$ kills $B$ because $I$ is torsion-free. Also $gB\subseteq B$ and $d\delta=\delta_I d$. Hence $d$ descends to $A$ and $\delta$ acts on $A$. This quotient is torsion-free, since a nonzero multiple of $y$ can be torsion only if $y$ is torsion. Both $\delta$ on $A$ and $\delta_I$ on $I$ are injective. Their kernels are killed by $a^n-1\ne0$ since $g^n=g_I^n=1$, $n>0$ and $a\ge2$.

In [the definition of W](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SelmerOrderCounts/TwoLe.lean#L34-L50), $U=d^{-1}(\delta_I I)$ contains both $\delta Y$ and $B$. Thus the submodule restricted to $U$ is exactly $\delta Y+B$. Its image in $U/B$ is $\delta A$. For any $m>0$, the quotient by $\mathrm{mt}(Y,m)=mY+B$ similarly gives $A/mA$. Consequently
$$
 W=\{u\in A:du\in\delta_I I\}/\delta A,\qquad
 W[m]\simeq\{y\bmod mA:\delta y\in mA,\ dy\in mI\}.
$$
Indeed given $y$ on the right, solve $mu=\delta y$ uniquely in $A$. If $dy=mi$ then $mdu=m\delta_I i$, so $du=\delta_I i$. Changing $y$ by $mz$ changes $u$ by $\delta z$. This gives a homomorphism to $W[m]$. If $u=\delta z$, then $\delta(y-mz)=0$, giving injectivity. Conversely, if $[u]\in W[m]$, write $mu=\delta y$ and $du=\delta_I i$. Then $\delta_I(dy-mi)=0$, hence $dy=mi$. This proves surjectivity.

When $m\mid a-1$ the right side is exactly SelInv at $m$, since $\delta y\equiv gy-y\pmod{mA}$. The [original map](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SelmerOrderCounts/SelInj.lean#L68-L114) chooses $mu=\delta y+t$ in $Y$ with $t\in B$. Passing to $A$ gives the inverse just proved. No splitting of $Y$ was used. The congruence matters. For $Y=\mathbf Z$, $I=0$, $g=1$, $a=3$ and $m=4$, the group $W[4]$ has order two whereas SelInv at four has order four.

## Descent for higher powers

Use [the actual layer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/HasVal.lean#L120-L128), [the counting assumptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/LemmaKOfSteps.lean#L123-L129) and [IsDat](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SelmerOrderCounts/TwoLe.lean#L56-L61). Here $A=A_F$ where $A_K=K^\times/\mu(K)$ for the full roots of unity. The operator $g$ acts by $\gamma^{-1}$ and $d$ takes valuations at **every** finite prime. Write $f=v_\ell(E)$ and $h=v_\ell(a-1)=c+f$ for $a=(1+\ell^c)^E$ by the binomial valuation calculation with $c\ge2$ at two. We can use the untwisted fixed classes for $m=\ell^k$ whenever $1\le k\le h$.

Here is a descent proof that also works when $k>c$. Use the ordinary field norm $N$, distinct from the [weighted product](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/HasVal.lean#L130-L136). We have $N\mu(F)=\mu(L)$. This is immediate if $F=L$. Otherwise $n=[F:L]=\ell^{\nu-c}>1$. As in [the root calculation](selmer38.md), the generator acts on $\zeta$ by $x=1+\ell^c$, so $N\zeta=\zeta^{(x^n-1)/(x-1)}$ has order $\ell^c$. This accounts for the entire $\ell$-part in $L$ since roots of order $\ell^{c+1}$ in $F$ are moved. On the prime-to-$\ell$ part of $\mu(L)$ the norm acts by the invertible power $n$. It follows that $\ker(N|_{\mu(F)})$ equals the image of $t\mapsto\gamma t/t$ on $\mu(F)$, by inclusion and the common size $|\mu(F)|/|\mu(L)|$.

Write $G=\langle\gamma\rangle$. Two consequences on $A_F$ suffice.

1. $A_F^G=A_L$ under the natural inclusion. A fixed class has representative $z$ with $\gamma z/z$ a root of norm one. The preceding equality lets us divide $z$ by a root to obtain a representative in $L$.
2. $\ker(N:A_F\to A_L)=(\gamma-1)A_F$ in additive notation. A representative with torsion norm can be divided by a root having that same norm. Apply cyclic Hilbert 90 to the resulting element of norm one. The reverse inclusion follows by telescoping.

For a fixed class modulo $mA_F$ write $(\gamma-1)z=mu$. Applying the norm gives $Nu=0$ by torsion-freeness. Thus $u=(\gamma-1)w$ and $z-mw\in A_L$. Conversely if $mw\in A_L$ then $m(\gamma-1)w=0$, hence $w\in A_L$. Therefore $A_L/mA_L\simeq(A_F/mA_F)^G$ for every $m>0$. The restriction $k\le h$ enters when identifying these fixed classes with the congruence for $\delta$.

For each prime $\mathfrak p$ of $L$ let $e_{\mathfrak p}$ denote its ramification index in $F$. The exact answer for $1\le k\le h$ is consequently
$$
 W[\ell^k]\simeq
 \{b\bmod\ell^k A_L:\ell^k\mid e_{\mathfrak p} v_{\mathfrak p}(b)\text{ for every finite }\mathfrak p\}.
$$
Valuations are well defined on $A_L$. At $k=1$ this ignores precisely $T$ since the indices are powers of $\ell$. At higher powers a ramified prime can still impose a condition.

## Attaining the uniform bound

Let $B_k(D)$ denote the classes in $A_L/\ell^k A_L$ with valuations divisible by $\ell^k$ outside $D$. Write $C_D=\mathrm{Cl}(\mathcal O_{L,D})$. Dividing the outside divisor by $\ell^k$ and taking its class maps $B_k(D)$ onto $C_D[\ell^k]$. Every such ideal class has a principal $\ell^k$-multiple. The kernel consists of $D$-units modulo roots and $\ell^k$th powers. Indeed a principal divided divisor allows us to remove an $\ell^k$th power, and an element whose $\ell^k$th power is a $D$-unit is already a $D$-unit. The unit theorem gives
$$
 |B_k(D)|=\ell^{k(r-1+|D|)} |C_D[\ell^k]|.
$$
Taking $k=1$ and $D=T$ gives the first formula. Since [there is no ramification away from $\ell$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SelmerOrderCounts/PowEqOneOfDvd.lean#L54-L117), the exact group for each $k\le h$ is a subgroup of $B_k(S)$.

For $\mathfrak p\mid\ell$ and $P$ above it, $F_P$ contains $\mathbf Q_\ell(\zeta_{\ell^\nu})$, totally ramified of degree $\varphi(\ell^\nu)$ by the shifted cyclotomic Eisenstein polynomial. Its reduction modulo $\ell$ is a monomial and its constant term is $\ell$. Multiplicativity of ramification indices gives
$$
 \varphi(\ell^\nu)\mid e_{\mathfrak p}\,e(\mathfrak p/\ell).
$$
Thus $\nu\ge k+1+\max_{\mathfrak p\mid\ell}v_\ell(e(\mathfrak p/\ell))$ ensures $\ell^k\mid e_{\mathfrak p}$ for all $\mathfrak p\mid\ell$. We obtain equality with $B_k(S)$, simultaneously through $h$ if the bound holds at $k=h$. For TopRoot, [the quantified construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/RingEquivalences/OrderOfOneAddPrimePowZmodPrimePow.lean#L26-L30) [supplies all such levels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/RingEquivalences/OrderOfOneAddPrimePowZmodPrimePow.lean#L108-L200).

## Effect on the numerical consumer

Put $B_0(S)=0$ as a group and $d_k=\log_\ell(|B_k(S)|/|B_{k-1}(S)|)$ for $k\ge1$. This is the dimension of the image of $B_k(S)$ under reduction modulo $\ell$. The kernel is $\ell B_{k-1}(S)$ in $A_L/\ell^k A_L$, with multiplication by $\ell$ injective from the preceding quotient. Equivalently
$$
 d_k=r-1+|S|+\#\{i:\lambda_i\ge k\}
$$
where $\ell^{\lambda_i}$ are the orders of the cyclic factors of the $\ell$-primary part of $C_S$.

Under the isomorphisms above multiplication by $\ell^{k-1}$ from $W[\ell^k]$ to $W[\ell]$ is reduction of the class $y$ modulo $\ell$, since $\ell^k u=\delta y$. The images therefore have dimensions at most $d_k$ through $h$. Beyond $h$ the images are nested in the preceding images, so the bound $d_h$ persists. Their dimensions add to $\log_\ell|W[\ell^s]|$ for $1\le k\le s$ by the kernels $W[\ell^{k-1}]$. Hence at [the original kernel estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SelmerOrderCounts/PCount.lean#L73-L92) for $s=b+f$ one may replace $s\,d_1$ in [the sharpened calculation](middle38.md) by
$$
 \sum_{k=1}^{\min(s,h)}d_k+\max(0,s-h)d_h .
$$
The bound is uniform in the layer. There is also a layer-dependent ceiling. In $A/\delta A$ the action of $g$ is multiplication by $a$, so $a^n-1$ kills this quotient and its subgroup $W$. The same valuation calculation gives $v_\ell(a^n-1)=\nu+f$, so the bound at $s$ may use $\min(s,\nu+f)$ instead. This also justifies finiteness of the primary subgroup from the finite first kernel by induction. For $n=1$ the range through $h$ gives the entire primary subgroup. It improves when a cyclic class group factor has exponent index below $\min(s,h)$. For $k>h$ no untwisted identification or attainment is asserted. [Finite checks](torsion38.py) exercise the quotient, descent arithmetic and counting inequalities. These are audit deductions with no historical credit.
