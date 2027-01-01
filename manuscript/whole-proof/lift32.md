# G31 · The cost of repeating an operator

**Three earlier arguments, no whole transfer.** Dockery gains a factor of five at each pair of modular operators while the necessary denominator exponent grows by a factor of at least 25. We verify the gain by a separate calculation and show that the pole cost is exact. Anamby and Das optimize two parameters in a Jacobi estimate. Pham and coauthors choose a vanishing multiplicity against a degree penalty. Only the first argument carries an arithmetic gain through successive changing spaces. Neither of the two parameter choices occurs there.

The distinction matters at [SizeData₂](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) and [ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L114). At [the scalar estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507-L542) used by [ch_core](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L440-L442), the [normalized costs](../v2/notes/multiplicity-and-two.md) are $A/m+Bm+Am/k+Ck$. The same length $m$ must already work for the [composed maps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L55-L71) and their [signed lattice, operator and period comparisons](g31.md). These applications cannot be combined into one historical use.

All three versions below are author-attributed TeX. The archive lists 5 October 2026 as retrieval and the [commit](https://github.com/AlexenderSokolov/cross-theory-formal-database/commit/3b9207c03d9dc146f393f68bcb683bbc4583979a) is dated 16 November 2026. This dates access to these versions. It neither proves exclusively human authorship nor establishes independent discovery. The calculations explicitly marked here are ours.

## Dockery · A prime power and two growing poles

In [arXiv 2508.05833v1, definition and encoding](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L193-L220), $U$ retains every fifth series coefficient, dividing its index by five. Write $F_d=\prod_{j\ge1}(1-q^{dj})$ and
$$
 x=q F_2F_{10}^3/(F_1^3 F_5),\qquad z=1+5x,\qquad
 \Phi=q^5F_{25}F_{50}^2/(F_1 F_2^2).
$$
Use $T_0(f)=U(\Phi f)$, $T_1(f)=U(f)$ and $L_0=1$, $L_{j+1}=T_{j\bmod 2}L_j$. The [weighted spaces](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L291-L306) have denominator $z^n$. The [normalized pair](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L506-L531) takes the odd space at $n$ to the odd space at $25n+5$ for $5\mid n$. Dockery [iterates](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L599-L613) to obtain
$$
 5^{-\lfloor j/2\rfloor}z^{\psi_j}L_j\in\mathbb Z[x],\qquad
 \psi_j=\lfloor5^{j+2}/24\rfloor+1-\gcd(j,2)
 \quad(j\ge1).
$$
Since $z$ is a series unit, [the final use](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L282-L288) gives the [partition congruence](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L70-L81) on the progression encoded by $L_{2a}$. The author [credits Banerjee and Smoot](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L189-L192) and [reports computer algebra](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L593-L596). This is a trade-off comparison. The pole cost is essential to the representation but drops out of the final congruence. There is no choice of $a$ optimizing a competing height loss.

### Our pole calculation

Use the [eta-quotient and cusp formulas](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L157-L175) and [the identity for z](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L251-L269). On $X_0(10)$, $x$ has just one simple pole at cusp $0$, so it is a coordinate. The unique zero of $z$ is at $1/2$. On $X_0(50)$ the orders by cusp denominator are

| Function | 1 | 2 | 5 | 10 | 25 | 50 |
|---|---:|---:|---:|---:|---:|---:|
| $x$ | −5 | 0 | 0 | 1 | 0 | 1 |
| $x(5\tau)$ | −1 | 0 | −1 | 0 | 0 | 5 |
| $z(5\tau)$ | −1 | 1 | −1 | 1 | 0 | 0 |
| $\Phi$ | −4 | −5 | 0 | 0 | 4 | 5 |

Here $U$ is the trace divided by five for $\tau\mapsto5\tau$. Indeed the map has degree five by the total pole order of $x(5\tau)$, and the five branches over a generic parameter $w$ are $(w+j)/5$ for $0\le j<5$. Averaging their series gives $U$. The poles above cusp $0$ can only come from denominator 1. At denominator 5 the original $x$ and $z$ are units and $\Phi$ is regular. Likewise only denominator 2 can contribute a pole above $1/2$. Denominator 10 has $x=0$ and $z=1$. In each case the contributing cusp is unique and unramified, by the simple orders in the table. Its leading coefficient survives the trace.

Thus an input with poles of orders $h,n$ at $0,1/2$ and regular elsewhere goes to orders $(5h+4,5n+5)$ under $T_0$ and $(5h,5n)$ under $T_1$ for positive orders. The first step from 1 gives $(4,5)$. In particular $n=\psi_j$ is necessary at every stage, even after division by powers of five. This proves a sharp cost in pole order, with no estimate yet of an archimedean height.

### Our verification of the gain

There are issues with using the printed equations verbatim. In [the initial numerator](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L273-L278) the coefficient of $x^7$ should be $780000$, as follows by expanding through $q^{35}$ before $U$. The [strict negative-exponent filter](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L536-L543) omits exponent zero. Such terms can matter modulo five. For example $m=3,r=3,w=2$ in [the sum](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L528-L531) has exponent zero and the coefficients of $U(x^3)$ at $x^3$ and $T_0(x^3)$ at $x^2$ are $2836265$ and $64$, respectively. Their product divided by five is $2\bmod5$. The stated [periodicity modulo five](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L429-L436) also does not by itself justify replacing a numerator before division by five. This omission affects individual coefficients. The two row congruences can still hold by cancellation, which we check separately.

Work directly in $\mathbb Z[[x]]=\mathbb Z[[q]]$. Put $\theta_i(m)=\max(0,\lfloor(5m-1-i)/7\rfloor-c_i)$ with $(c_0,c_1)=(2,5)$. Impose the coefficient divisibilities $5^{\theta_i(m)}$ for $m\ge1$ and zero constant term. For $i=1$ also impose two rows on the first eight coefficients modulo five,
$$
 R=(1,1,1,2,1,0,0,0),\qquad S=(0,0,0,4,0,1,1,1).
$$
All eight weights have exponent zero. The initial numerator above and $z\equiv1\bmod5$ give both rows for $L_1$. Multiplication by $z^{\pm n}$ preserves either weight condition since the exponents increase by at most one per degree.

For $T_i(x^m)$ the coefficient at $x^r$ is divisible by $5^{\pi_i(m,r)}$ for [the printed exponents](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L349-L355) on $m\le5r$. Higher $m$ cannot contribute. To verify this use only [the five polynomials $a_j$](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L308-L315) and [the first modular equation](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182899/source0.tex#L326-L329). The equation follows by checking through $q^{45}$, since the displayed difference can have poles of order at most 25 at denominator 1 and 5 at each of four cusps of denominator 5. For $0\le m<5$, the same trace calculation bounds the degrees of $T_1(x^m)$ and $z^5T_0(x^m)$ by $5m$ and $5m+9$. Their finite coefficients satisfy the divisibilities by expansion. Division by $z^5$ preserves them. For $m\ge5$,
$$
 T_i(x^m)=-\sum_{j=0}^4 a_j(x)T_i(x^{m-5+j}).
$$
The coefficient at degree $\ell$ of $a_j$ is divisible by $5^{\lceil(5\ell-5+j)/7\rceil}$. Substitution in the floors proves the induction.

It follows that $T_0$ carries weight 0 into weight 1, and $T_1/5$ carries weight 1 into weight 0 except possibly at $r=1,2$. Indeed
$$
 \theta_0(m)\ge\lceil(m-4)/7\rceil,\qquad
 \theta_1(m)+1\ge\lceil(m-1)/7\rceil .
$$
These suffice by subtracting the floors for positive target weights. They follow by checking through $m=15$, after which increasing $m$ by seven adds five on the left and one on the right. For the second map and $r\le4$, direct checking leaves just the first two coefficients, given modulo five before division by $R,S$.

Finally take the first eight coefficients of $T_0T_1$ on inputs $5^{\theta_1(m)}x^m$, $1\le m\le10$, as columns of $B$. Larger $m$ vanish modulo 25. The exact series calculation through $q^{200}$ gives, padding only the right-hand rows by two zeros,
$$
 RB=5(R+3S),\qquad SB=10S\pmod{25}.
$$
Thus both rows survive division by five on the constrained subspace. Applying this to the already normalized odd input gives the gain at every pair. With the exact pole orders, the normalized expression cleared by $z^{\psi_j}$ is a polynomial over $\mathbb Q$ and its expansion in $x$ is integral, proving the assertion. This alternative verification uses standard modular-curve facts and the stated eta criteria. It gives no historical credit for our corrections.

### How much divisibility survives?

A second verification gives the exact gain, where the order of a series is the minimum 5-adic valuation of its coefficients. In the odd space only the first eight degrees can have weight zero. The images under $T_0$ of $1,x,x^2,x^3,x^4$ reduce respectively to $x-x^3$ and the multiples $1,0,-1,3$ of $x^2-x^3$. These are series identities modulo five by the weight bounds. Each satisfies both rows. Higher inputs in weight zero already have their coefficients divisible by five. This proves stability directly, including from 1.

Write $E_j=L_{2j}/5^j$ and use $P=T_1T_0/5$. Keep the first five coefficients in coordinates $x,x^2,x^3,x^4,5x^5$, reducing the coordinates modulo five. For the weighted monomials $5^{\theta_0(m)}x^m$, $0\le m\le7$, the columns of $P$ have last two entries zero and first three entries
$
 (0,3,2),(3,0,2),(3,2,0),(1,1,3),(1,3,1),(4,1,0),0,0.
$
These use only the series through $q^{125}$. For $m\ge8$ the input exponent is at least three and at most two factors of five are lost in normalization and the last coordinate. Thus for $j\ge1$ the first three coordinates of $E_j$ start at $(0,3,2)$ with update
$
 (u,v,w)\longmapsto(3u+3v+w,\ 2v+w,\ 2u+3w)\pmod5.
$
The next two states are $(1,3,1),(3,2,0)$ and the third iterate is three times the initial state. These nonzero states repeat with period twelve, proving that the order of $L_{2j}$ is exactly $j$. Moreover $T_0 E_j$ reduces to $(u-w)(x^2-x^3)$ since the fourth coordinate vanishes. The order of $L_{2j+1}$ is exactly $j$ except for $j\equiv2\bmod3$, when it is $j+1$. A higher order would survive $T_1$ and contradict the next even order. At $j=0$ the first step from 1 gives the same conclusion directly. The pole cost is still absent from the final congruence estimate. This is an additional inference on the published construction, with no additional historical credit.

## Anamby and Das · An actual two-parameter optimum

In [arXiv 2403.17401v3](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/156649/source0.tex#L421-L427), a Jacobi eigenform of odd square-free level $N$ leads to [a weighted half-integral estimate](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/156649/source0.tex#L1560-L1573). Assume the two [quoted inequalities](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/156649/source0.tex#L1574-L1584) for normalized $H$. They are external inputs here. The authors take amplifier length $N^\beta$ and split at imaginary part $v=N^{-\alpha}$. After multiplication by $N^{1/4}$, three of the exponents, omitting epsilon losses, are
$$
 (\alpha-1)/4,\qquad (1-\alpha)/4-\beta/2,\qquad
 3/4-5\alpha/4+3\beta .
$$
The [authors balance](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/156649/source0.tex#L1586-L1597) them at $(8/9,1/9)$ to give $-1/36$. Our check of optimality within these bounds is immediate. The weighted mean with weights $11,6,1$ always equals $-1/36$, and the two omitted amplifier terms are smaller at the stated choice. Thus a real two-scale optimization is present. Amplifier length does not count repeated theta lifts with cumulative prime gain. This is a constituent only.

## Pham, Pinamonti, Tran and Xue · Multiplicity selected after covering

In [arXiv 2608.14059v1](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207631/source0.tex#L2102-L2136), let $r=2n$, $n\ge2$, over an odd finite field of size $q$. With nonnegative integral point weights $\nu$, put $E=\sum\nu^r>0$. [Horizontal interpolation](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207631/source0.tex#L2140-L2203) imposes order $m\nu(p)$ at each point for $O_n(m^r E)$ conditions. A polynomial in $r+1$ variables can therefore be chosen nonzero with degree $D\ll_n E^{1/(r+1)}m^{r/(r+1)}$. Increasing $m$ lowers the bound for $D/(m\lambda)$ and raises the bound for $D$. The authors take a sufficiently large constant times $\max(1,E/\lambda^{r+1})$, rounded up, so that $D<m\lambda$. [Restriction to a line](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207631/source0.tex#L1404-L1445) preserves the required order. The same $D$ then [charges the direction count](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207631/source0.tex#L2217-L2245) at most $Dq^{r-1}$.

The weighted proposition assumes $\lambda\ge1$, and the covering application uses $1\le\lambda\le q$. The order of choices is important. They [combine translated weights](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207631/source0.tex#L2270-L2302) at cost at most $2^r J E$ for $J$ transformations and [apply the estimate to that combination](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207631/source0.tex#L2320-L2361). The multiplicity is chosen for the resulting energy. These are concurrent copies on a fixed group followed by one interpolation, without a sequence of varying lattices. The two versions in the paper count once.

Our finite check takes $r=4$, 100 unit weights and $\lambda=3$, for example over $\mathbb F_{17}$. For the strict dimension test $\binom{D+5}5>100\binom{m+3}4$ with $D<3m$, the minimum degree is 11 at $m=4$. Smaller orders fail even at $D=3m-1$. At order four the dimensions at degrees 10 and 11 are 3003 and 4368 against 3500 conditions. Higher orders require at least 7000 conditions in this test. Failure of the test alone does not determine the actual rank.

Run [lift32.py](lift32.py) with Python 3 for the exact series, cusp orders, divisibility checks and parameter tests.
