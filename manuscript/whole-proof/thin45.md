# Which scales does the character argument actually need?

**N2 · Review 45** · [All nine comparisons](thin45-uses.csv) · [Companion estimates](balance45.md) · [Finite checks](thin45.py)

## What enters and what survives

[035, 036 and 037](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L55-L74) enter the [same set of hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L38-L51). ThinScales bounds **all** characters throughout the ray $y\ge X'/3$. ValuesAtX only asks about three signs at one point, and also controls their linear coefficients. NodeSizes controls the positive weights on $\Phi$ and separates translated thick places from the remainder. There is a separate cutoff.

[The primitive branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelGmLeOnFamilyScales.lean#L13-L30) identifies the top set, preserves the top proximity and restricts positivity, both weight bounds and the cutoff to translations in $A_0$. It retains ThinScales and drops ValuesAtX here. The last step proves $T_2\subseteq A_0$ separately. [145, SizesA](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/SplitInertia.lean#L42-L52) does not imply this inclusion. Even with $H=C_2$, $A_0=\{0\}$, $T_2=\{1\}$, $TT=\{0\}$, $m=b=b'=X'=1$, $x=a(0)=N=3$, $\eta=\theta=0$ and all weights one, SizesA holds. Nor does SizesA guarantee global positivity. One can change any weight at the excluded translation to zero.

[144](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/hostFactsS.lean#L127-L136) uses $QS\ne0$ and $q$ prime to replace the prime support of $QS\,q$ by the insertion of $q$ into the support of $QS$. [The ramification proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/hostFactsS.lean#L44-L125) has already produced the packet. [The consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L55-L57) takes the transported packet. The [support identities](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/Data/Nat/PrimeFin.lean#L94-L100) need no disjointness. Zero would fail, since the support of zero is empty. A repeated prime is inserted just once. [The host assumptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ConjEMemHostFIff.lean#L12-L21) and [their consequences](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/HostFacts.lean#L61-L101) also give the coprimality used in the two earlier products.

* [Cyclotomic discriminants](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/NumberField/Cyclotomic/Basic.lean#L714-L735) and [multiplicativity](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/ArithmeticFunction/Misc.lean#L71-L80) both transport an indexed quantity along that support equality. The specialization of one factor to a prime is ours. The equality can be used in either direction. Both then split a disjoint product and both use the same lemma. These count only at the scope of prime support reindexing. Requiring the earlier author to transport a ramification assertion leaves 144 open. [Adjoining a prime power to allowed factors](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/SmoothNumbers.lean#L164-L175) gives only inclusion.
* [Guo](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/208139/source0.tex#L477-L537) gets uniformity from the lower endpoint before integrating a prime-counting estimate. The displayed partial summation counts the upper endpoint. Subtract $1/X$ if $X$ itself is an eligible prime to recover the strict inequality. This fits inside the stated error. [Bazin's printed lemma](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/205361/source0.tex#L284-L296) permits conductor one, $k=1$, $\lambda=0$, $\varepsilon=1/8$. A positive decay constant would imply $\pi(x)\ll x\exp(-c\sqrt{\log x})$, contradicting the prime number theorem. This tests the unrestricted wording. [The subsequent primitive sum](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/205361/source0.tex#L399-L404) has a different range.
* [Bates and coauthors](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/196908/source0.tex#L938-L956) use the same value $-1$ for both nonprincipal coefficients at every divisor argument. The two phases sum to $2$ or $-1$ independently of the divisor, so the Möbius sum vanishes for $N>1$, $3\nmid N$. The pair has order three and there is no analogue of the simultaneous log bound.
* [Shvets's two-level kernel](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/196668/source0.tex#L3115-L3158) on $d=f$ coordinates can be restricted to the high sets $T_2+u$ on the thick slice, when $s=|T_2|>0$. Rescale the high value to $b$, taking $\lambda>1$ with $\lambda\ge b/(2b')$ so the low value $b/\lambda$ meets the cap. This constructs a special case. It supplies neither the general bands nor a cutoff. [The extreme-point proof](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/196923/source0.tex#L2193-L2223) restricts pairwise inequalities and keeps a global sum. The translation subgroup, the top set and the reciprocal bound are absent. Both comparisons are constituents.

## A sharp finite test for the averaged conclusion

This is a deduction from the definitions, separate from the historical grades. It concerns exactly [core](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283-L338), where the bound is required **for each translation**. It does not replace any upstream existence theorem.

Fix a finite abelian group $H$, $G=(\mathbb Z/2)^2\times H$, $f=|\Phi|=2|H|$ and $A_0\le H$. Take [HostFactsS](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/SplitInertia.lean#L14-L26), the fixed scalar and top conditions of SizesA, $b>0$, $x\ge3$, $T_2\subseteq A_0$, and at least one feasible set of weights. Write $s=|T_2|$, $A_t=a(t)$ for $t\in TT$. In this section test what happens if ThinScales is withheld. Neither the finite formula nor its optimality requires CostWindows.

If $TT$ is empty or $m=0$, all weighted sums vanish and the optimal additive allowance is zero by the gap hypothesis. Otherwise $(x-1)b\le A_t\le(x+1)b$, so $N>0$. For each $u\in A_0$, $j\in\mathrm{Fin}(m)$ and $\rho\in\Phi$ one weight is shared by **every** $t$. Write

$$
L=\max_t A_t/N,\qquad I_l=[L,2b'],\quad I_h=[\max(L,b),b+\eta+1].
$$

These are precisely the feasible intervals for thin and thick slots. Ignore any unused interval throughout. By [the thick translate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/ThickAverageLoss/PartnersToFactorsAt.lean#L97-L100), the thick set $J_u$ consists of $(0,1,k+u)$ for $k\in T_2$. For $\rho=(0,1,h)$ with $h\in A_0$ the fraction of thick translations is $p_\rho=s/|A_0|$, and it is zero otherwise. Indeed each $k$ forces exactly one $u=h-k$. There are always thin places.

### Eliminating the weights

Use [the partner map](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FirstPrimeNeSecondPrime.lean#L17-L22) and [coordinates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/ThickAverageLoss/PartnersToFactorsAt.lean#L17-L30). Put $g_{\rho,t}=\rho-(1,1,0)-(0,0,t)$, the unique outside partner. For $z>0$ write $h_\chi(z)=z\,\mathrm{GPsi}(D,\ell,\chi,1/z)$ and
$$
 P_g(z)=\sum_\chi\Re(\overline{\chi(g)}h_\chi(z)),\qquad
 F_\rho(w)=\frac1f\sum_t A_t P_{g_{\rho,t}}(w/A_t).
$$

For $n=p^k$ let $\mu_n$ be the uniform probability on $k\,\mathrm{frob}(p)+\mathrm{inertia}(p)$. By [primVal and GPsi](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FirstPrimeNeSecondPrime.lean#L61-L70), [the principal term](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/StatementOC.lean#L10-L13) and character orthogonality,

$$
 P_g(z)=1+\gamma+\log z+
 \sum_{\chi\ne0}\Re(\overline{\chi(g)}\ell_\chi)
 +2f\sum_{n=p^k}\log p\ \mu_n(g)(1/n-z)_+.
$$

Only prime powers have nonzero von Mangoldt weight. Their principal coefficient is one. Summing all character coefficients at $-g$ gives $|G|\mu_n(g)$, including for nontrivial inertia. [De](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FirstPrimeNeSecondPrime.lean#L93-L96) therefore contributes $F_\rho(w)$ after summing over $t$ and taking real parts. [Th](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L16-L20) contributes $F_\rho(b)$ on $J_u$ and zero elsewhere.

Let $M_{\rho,c}=\min_{w\in I_c}F_\rho(w)$ for each active branch $c$. Check just the two endpoints and the internal $A_t/n$ with $n=p^k\le N$ and $\mu_n(g_{\rho,t})>0$. Between those points the second derivative is $-\sum_t A_t/(fw^2)<0$. The function is continuous, so no strict interior minimum is lost. The separate reference $F_\rho(b)$ must use the **full** ramp through $\lfloor A_t/b\rfloor$ even when $b<L$. For example with $H=0$, $TT=T_2=\{0\}$, $m=1$, $x=A=4$, $b=b'=X'=1$, $\eta=\theta=0$, $N=2$ and both weights two, SizesA holds. For the host below with trivial $H$, $n=3$ contributes at $b$ despite $3>N$.

Set
$$
 B=m\sum_\rho p_\rho F_\rho(b),\qquad
 D_u=m\left(\sum_{\rho\in J_u}M_{\rho,h}+
             \sum_{\rho\notin J_u}M_{\rho,l}\right).
$$
The second sum is over $\Phi\setminus J_u$. With $\langle\cdot\rangle$ denoting the uniform mean on $A_0$, two different answers result.

1. The maximum **mean loss** $\langle\Re(\mathrm{Th}-\mathrm{De})\rangle$, summed over $t,j$, equals $\mathcal E=B-\langle D\rangle$. Each slot can simultaneously attain its own minimum. Thus the mean minimized gap is $m\sum_\rho[p_\rho M_{\rho,h}+(1-p_\rho)M_{\rho,l}]$, omitting zero terms.
2. The least signed allowance uniform in admissible weights, $\mathrm{Err}$ and $Y$ in **core** is
$$
 \mathcal E_* = B-\max_{u\in A_0}D_u\ \le\ \mathcal E.
$$
Indeed [ch_balance](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L200-L260) identifies the actual gap at $u$ with the sum of $F_\rho$ over its slots. Thus $\mathrm{Err}\ge\max D_u$. By [sum_Th](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L56-L73) and the lower bound on the projected sum in core,
$$
 |TT|mb\,(\delta_2/2)Y\le B\le \mathrm{Err}+\mathcal E_* .
$$
Equality is attained by the minimizing weights, $\mathrm{Err}=\max D_u$ and $Y$ equal to the projected sum divided by $|TT|$. If an allowance must be nonnegative, truncate at zero. Consequently $\mathcal E_*\le 2|TT|mb/x$ is **necessary and sufficient** for the original conclusion uniformly at this interface with ThinScales removed. Additional geometric requirements on the weights or fixed external $\mathrm{Err},Y$ can remove the extremizer. The test remains sufficient there.

With the original ThinScales and CostWindows, [the direct bound](balance45.md) gives
$$
 \mathcal E_*\le\mathcal E\le (|TT|mb/x)(f-s+s/|A_0|)/f .
$$
The upper estimate holds for every feasible weight vector, including the minimizers. It uses the separate thin and thick counts. There is no additional saving to add to the exact optimum.

### Which coefficients can matter?

Changing $\ell_\chi$ for $\chi\ne0$ shifts $F_\rho$ by a constant independent of the weight. Thus every $D_u$ shifts by the **same** sum of constants. Summing phases on the outside coset of $\Phi$ leaves only the first-bit sign $\mathrm{chC}$ among nonprincipal characters. Averaging over the thick translations leaves only $\Psi_A$, the annihilator of the embedded $A_0$. For either allowance the exact change is
$$
 m\left[(\sum_t A_t)\Re\Delta\ell_{\mathrm{chC}}
 +\frac{s}{f}\sum_{0\ne\chi\in\Psi_A}
 \Re\left(\Delta\ell_\chi\sum_t A_t\chi(1,0,t)\right)\right].
$$
In particular all offsets outside $\Psi_A$ are invisible to the two tests, even though an individual slot can change. This cancellation is local to this comparison. It confers no freedom to change a compatible arithmetic logarithmic derivative.

### Strict separation at the released tolerance

Take $H=A_0=C_2$, $TT=T_2=\{0\}$, $m=1$, $f=4$, $x=N=4$, $b=480$, $A=4b$, $b'=b/2$, $\eta=\theta=0$, $X'=1$. Set $q_1=5,d=3,S=\{2,5\}$, all Frobenius elements zero, inertia trivial except $I_3=\langle(1,0,0)\rangle$. These satisfy every HostFactsS clause. The thin interval is $\{b\}$ and the thick interval $[b,b+1]$. Both CostWindows hold, the second at equality. Initially take $\ell=0$.

For $\rho=(0,1,0)$ the only active outside mass is $1/2$ at $n=3$. At $b+v$, $0\le v\le1$, the change is $b\log(1+v/b)-v\log3$, strictly decreasing because $\log3>1$. For $\rho=(0,1,1)$ the change is $b\log(1+v/b)$, strictly increasing. Hence
$$
 D_1-D_0=\log 3-b\log(1+1/b)>0,\qquad
 \mathcal E-\mathcal E_*=(D_1-D_0)/2 .
$$
Adding the real number $(2b/x-\mathcal E_*^{\,0})/(3b)$ to $\ell_{\mathrm{chC}}$ moves both allowances equally by the preceding formula. The sharp test now passes at equality while the mean test fails. ThinScales with $\theta=0$ fails already at $y=1$ for the principal term. This separates the tests on the remaining hypotheses of core, with no claim that a geometric host realizes the chosen offsets.

[The executable checks](thin45.py) compare the direct character sums with the coset formula and test the extrema numerically. The identities and sharpness above rest on the arguments, independent of rounding.
