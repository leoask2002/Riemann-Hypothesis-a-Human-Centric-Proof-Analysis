# LemmaK with an explicit exponent on the original field

**Result.** In the [statement of LemmaK](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GeneratorCountTuples/LemmaK.lean#L9-L17), the exponent $C_K=16$ suffices. Keeping just the stated size bounds on the auxiliary field gives $18$. The improvement uses the auxiliary degree actually selected in the proof. Both estimates use the full integral torsion orders, including small primes. These are mathematical deductions conditional on the inputs of [the original assembly](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/LemmaKOfLitN.lean#L28-L31). They give no historical credit or new Lean verification.

## The inequalities before the numerical simplifications

Take the stated totally complex number field $L$, prime $\ell$, positive integer $E$, algebraic closure and local data. Keep the primitive $\ell$th root hypothesis for odd primes and the fourth root hypothesis at two. Use natural logarithms. Put $n=[L:\mathbf Q]$, $D=|\operatorname{disc}L|$, $Y=\log(2D)$ and $p=En/2$. By [the signature](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/NumberField/InfinitePlace/TotallyRealComplex.lean#L237-L239) and [the discriminant bound](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/NumberField/Discriminant/Basic.lean#L274-L283), $n$ is even and at least two, $D\ge3$, $Y\ge\log6>1$ and $p$ is a positive **integer**. In particular $E\le p$ and $n\le2p$. Here $p$ is a size parameter.

1. The [auxiliary field and count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/NumThree.lean#L218-L250) give finite strict lengths $s_0\le s$ over $L,L'$ respectively. Write $n',D',Y'$ for the corresponding data on $L'$. The [layer conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/LemmaKOfSteps.lean#L149-L155) give
$$
 n'=dn,\qquad 1\le d\le(n+1)(4E+4),\qquad D'\le D^d w^{n'},\qquad w=\ell^c\le2n'.
$$
The [two torsion orders and logarithmic inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/NumThree.lean#L251-L283) and [the bound on the remaining term](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/NumThree.lean#L298-L359) give
$$
 s_0\log\ell\le\log T_1+\log T_2+P,\qquad
 P\le (2En')^9Y'.
$$
Here $T_1,T_2$ are the orders at size $N=4E+6$ and indices $m=2E+1,2E$ over $L'$. Use this inequality before the [generic descent in the exponent](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/NumThree.lean#L360-L375).
2. Keep Poitou–Tate duality, local finiteness and local Tate duality. [The local estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SFinal.lean#L65-L98) and [the length argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/SFinal.lean#L107-L136) give finiteness and
$$
 \log|H^2(G_S,\mathbf Z_\ell(E+1))|
 \le s_0\log\ell+n(2+\lfloor\log_\ell n\rfloor+E)\log\ell.
$$
The last term is at most $20p^3$ since [the root condition gives $\ell\le n+1$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GeneratorCountTuples/PrimeLe.lean#L5-L18), $\log\ell\le n$ and $\lfloor\log_\ell n\rfloor\le n$.
3. For each $T_i$, put $M=n'N$. Use the [integral torsion estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HermiteNormalForms/Assembly.lean#L25-L30) with [its exponential bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/TorsionBoundsChains/LogLeExp.lean#L91-L118) and $\log3\le2$. With the [original dimension](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HermiteNormalForms/SmulStrictMono.lean#L17-L19) and [orbit expression](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HermiteNormalForms/SmulStrictMono.lean#L244-L249) this gives
$$
 I=(D')^N M^M,\quad R=N^N I^2,\quad A=I^{1+MN}((2R+1)^M+1)^{MN(m+1)},
 \qquad \log T_i\le\exp(\log A+2(m+1)MN+2m).
$$
This is the input used in [the torsion analysis](orbit40.md). Retaining $D'$ and $M$ separately makes it possible to bound the result in terms of $L$ directly. The proof uses the construction of the torsion bound, since [STors](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/LemmaKOfSteps.lean#L157-L159) by itself specifies no exponent.

## Uniform calculation

Take $a=24$ in general, since $(n+1)(4E+4)\le(3n/2)8E=24p$. The calculation also applies with $a=9$ whenever $d\le9p$. Write $j=6$ for $a=24$ and $j=5$ for $a=9$, so $(4a)(20a)\le6^j$. Since $d\le ap$,
$$
 n'\le 2ap^2/E,\qquad N\le10E,\qquad M\le20ap^2,\qquad MN\le200ap^3,\qquad m+1\le4p.
$$
Use $\log(Cp^2)\le p\log C$ for $C\ge10$, from $2\log p\le 2(p-1)$. First,
$$
 Y'\le dY+n'\log w\le 7ap^3Y,
$$
since $w\le4ap^2$ and $4a\le6^3$. Next use $Nn'=M$ to keep a common factor in the two logarithms,
$$
 \log I\le Nd\log D+M(\log w+\log M)
 \le (10a+20aj)p^3Y=:Jp^3Y.
$$
As $N\log N\le20p^2Y$, $\log R\le(20+2J)p^3Y$. Bound $(2R+1)^M+1\le(4R)^M$ since $R,M\ge1$. Thus the exponent for each torsion order is at most $X=Kp^9Y$, where
$$
 K=(1+200a)J+200a\cdot4\cdot20a(21+2J)+1600a+6.
$$
The terms come respectively from $I^{1+MN}$, the second factor of $A$ and the stabilizer and degree costs.

| $a$ | $j$ | $J$ | $K$ |
|---|---|---|---|
| 24 | 6 | 3120 | 57,716,393,526 |
| 9 | 5 | 990 | 2,595,093,396 |

For both rows $P\le 96^9\cdot168p^{21}Y\le X^3/6$ since $K>2\cdot10^9$ and $p,Y\ge1$. Also $20p^3\le X$. The logarithm of the final group order is therefore at most $4\exp X\le\exp((K+2)p^9Y)$. Taking the first row and $K+2<4^{18}$ proves the exponent **18** for all the stated layers.

## Using the chosen field

If $p\ge2$, even the first row has $K+2<4^{16}2^7$, so $(K+2)p^9\le(4p)^{16}$. Otherwise $E=1,n=2$. Follow the [layer alias](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/EtaleCohomology/CyclotomicDiscriminants/FinSLayer.lean#L4-L6) to [the actual degree choice](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/EtaleCohomology/CyclotomicDiscriminants/SLayerCut.lean#L55-L94). It takes $d$ equal to the least power of $\ell$ at least $4E+4=8$. Here $\ell\le3$, so $d=8$ or $9$. The second row now applies and $K+2<4^{16}$. This proves the asserted bound $\exp((2En)^{16}\log(2D))$.

**A limit of this calculation.** Take $L=\mathbf Q(\zeta_3)$, $E=1,\ell=3$ and $m=3$. Then $n=2,D=3,d=9,M=180,N=10$. Even discarding the discriminant factor in $I$, one has $R\ge180^{360}$ and $A>R^{1800\cdot4\cdot180}$. Since $180^2>6^5$, this gives $\log A/\log6>1,166,400,000>4^{15}$. Thus 16 is the least integer exponent absorbing this retained orbit expression with this field choice. This test supplies no lower bound on the actual torsion or cohomology. [Finite checks](global40.py) verify the integer margins, the degree split and examples of the logarithmic inequalities.
