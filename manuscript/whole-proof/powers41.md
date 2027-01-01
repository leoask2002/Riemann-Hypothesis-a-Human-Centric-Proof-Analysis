# Which part of the Hodge–Tate estimate has two earlier uses?

The [source table](methods41-uses.csv) distinguishes the integrality argument, a norm estimate, lattice recovery and the final tensor lift. Only the last has two earlier applications at the method level. Both depend on the same proof. The broader theorem remains unmatched. The deductions below are mathematical checks on the target arguments, without independent priority or Lean verification.

## Characters and powers

At [1161371](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/IsIntegralOfDivisibleCharacters.lean#L22-L116) an integral algebra $B_0$ maps by $j$ to an algebra over an algebraically closed field $C$. Write $u=j(x)$. For each distinct root $\alpha$ of the minimal polynomial of $u$, $u-\alpha$ cannot be a unit in $C[j(B_0)]$. Otherwise removing that factor gives a lower-degree annihilator. A maximal ideal containing it has residue field $C$ by integrality. Its character restricts to an $O$-valued character of $B_0$ by the closure hypothesis. Thus testing divisibility of $x$ by $q$ at **one character per distinct root** suffices to put every $\alpha/q$ in $O$, using the embedding of $O$ into $C$. Taking the product over the roots **with multiplicities** gives a monic annihilator of $u/q$. The distinction matters already for $u=\epsilon$ in $C[\epsilon]/(\epsilon^2)$, where the single character sees zero but the linear factor alone does not annihilate $u/q$. The two Mathlib comparisons use maximal ideals and root values, respectively. Neither makes this scaled annihilator in a possibly nonreduced algebra.

At [1199747](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/HodgeTatePoints/FarsharpA.lean#L132-L186) the closure assumption follows from the unit ball description of $O$. In a monic relation a root of norm greater than one would have a leading term strictly larger than every other term. Keep all the bialgebra, projectivity, finiteness, character and defect hypotheses there. Write $y=D/q$ in the convolution algebra after scalar extension, identify $O$ with its image, and normalize $|p|=p^{-1}$. If $s_p(n)$ is the base-$p$ digit sum, then for every $n\ge1$
$$
 N_1(y^n)\le p^{s_p(n)/(p-1)},\qquad
 |c|\le p^{-s_p(n)/(p-1)}\ \Longrightarrow\
 q^n\mid c\,D^{*n}(a)\quad(a\in A,\ c\in O).
$$
In particular **the original multiplier works for every convolution power of index $p^h$**. Iterating the first-power conclusion alone would multiply the valuation loss by $p^h$.

**Derivation.** Use [the exact norm assumptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/NormSmulLeOneOfPrimitiveBoundedPowers.lean#L121-L255). The character step yields integrality and hence bounded powers, and the approximate product rule gives $N_2(e)\le1$ for $e=\Delta y-i(y)-j(y)$. Here $\Delta,i,j$ are algebra maps, $\Delta$ contracts, and $N_2(i(u)j(v))=N_1(u)N_1(v)$. The second norm is ultrametric and submultiplicative. Use a **real** weight $0<r<p^{-1/(p-1)}$ and put $t_n=r^n N_1(y^n)/|n!|$. The sequence tends to zero since $v_p(n!)\le n/(p-1)$ and powers are bounded. Also $N_1(1)^2=N_2(1)\le N_1(1)$.

If some $t_n>1$, take the last index $k$ attaining the maximum $M$. Expand $(\Delta y)^{2k}/(2k)!$ as the sum of
$$
 i(y^a/a!)j(y^b/b!)e^\ell/\ell!,\qquad a+b+\ell=2k.
$$
Weight the norms by $r^{2k}$. For $\ell=0$ the norm is $t_a t_b$, equal to $M^2$ at $(k,k)$ and strictly smaller elsewhere since one index exceeds $k$. For $\ell>0$ it is at most $t_a t_b r^\ell/|\ell!|<M^2$. The unique largest term forces the sum to have weighted norm $M^2$, contradicting contraction and $t_{2k}\le M$. For each $n$ let $r$ increase to the endpoint. Legendre's identity $v_p(n!)=(n-s_p(n))/(p-1)$ gives the result, by evaluation in the supremum norm. This reuses the last-maximum proof in the release at every coefficient. The Gauss norm comparisons isolate dominant products but do not handle the primitive error.

**Removing the character condition fails.** Take $A=O[C_{p^2}]$, $q=p^2$ and $D(g^a)=a$ on group elements represented by $0\le a<p^2$. The product defect is divisible by $q$ on the basis and hence everywhere. But $D(g)=1$, so $c=p$ passes the stated norm cutoff and $q\nmid cD(g)$. Powers of $y$ are unbounded on $g$.

## A test that keeps the character condition

Work in the valuation ring of an algebraically closed extension of $\mathbb Q_p$ with $v(p)=1$. Choose $\lambda^p=p$, set $q=\lambda$, and take
$$
 A=O[x]\big/\left(\frac{(1+\lambda x)^p-1}{\lambda^p}\right),\quad
 g=1+\lambda x,\quad
 \Delta_A x=x\otimes1+1\otimes x+\lambda x\otimes x,\quad
 \varepsilon(x)=0 .
$$
Every coefficient of $x^k$ for $1\le k<p$ in the relation has valuation $k/p$. The relation is monic, so the algebra is free of rank $p$. After passing to the field this is the cyclic group algebra with $g$ group-like. The formulas are integral and descend since all tensor powers are torsion-free. Over the field a group-like element must be a single $g^j$ by comparing mixed coefficients and the counit. All those elements already lie in $A$.

Let $D$ extract the coefficient of $x$ in the reduced representative. Modulo $\lambda$ the relation is $x^p=0$, so $D$ obeys the product rule at zero modulo $q$. Also $D(g^j)=j\lambda$ for $0\le j<p$. This time **all original hypotheses hold**. For $n\ge1$ the least valuation of a multiplier valid on all of $A$ for $q^n\mid cD^{*n}$ is precisely
$$
 \frac{b}{p},\qquad 1\le b\le p-1,\quad b\equiv n\bmod (p-1).
$$
Indeed, on $x^k$ for $0\le k<p$ the value of $y^n$ is
$$
 \lambda^{-k}\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}j^n.
$$
This follows by expanding $(g-1)^k$ and evaluating on group-like powers. Modulo $p$ the sum is the $k$th forward difference of $X^b$ at zero. At $k=b$ it is $b!$, a unit. For $k>b$ it vanishes modulo $p$, so even after division by $\lambda^k$ the valuation is positive. Smaller $k$ cannot give a worse valuation. Thus $\lambda^b$ suffices and the basis element $x^b$ forces the loss. At $n=p^h$ this produces a necessary valuation $1/p$ versus the sufficient $1/(p-1)$. It leaves a genuine interval for the uniform optimum over all examples.

## Lattice recovery and the last tensor

At [1199750](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/HodgeTatePoints/Farsharp.lean#L16-L67) the module $N$ is generated by the group-like elements, products in the augmentation ideal and $qA$. The cotangent differential takes these into the required submodule. In [the divisibility test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/HodgeTatePoints/FarsharpB.lean#L11-L42) finite generation and torsion-freeness over the valuation ring give a finite basis of $N$. Only the coordinate functionals $b_i^*\circ(q\,\mathrm{id}:A\to N)$ are needed. Their values on $N$ are divisible by $q$. Divisibility at $x$ gives $qx=qz$ for some $z\in N$ and cancellation gives $x=z$. Without $qA\subseteq N$, take $A=O$, $N=p^2O$, $q=p$. Every linear functional passes at $x=p$, which is outside $N$. The trace-dual lattice and annihilator precedents in the table leave the augmentation and divisibility steps unresolved.

At [1199762](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/HodgeTatePoints/Farsharp.lean#L103-L113) the scaled logarithm preimage is already supplied by [the preceding argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/HodgeTatePoints/Farsharp.lean#L69-L101). For a surjection $u:E\to F$ and a map $T$ out of $R\otimes F$, a known preimage under $T$ gives one under $T(1\otimes u)$. Lift the second component on each pure tensor, then add. Here $u$ comes from the Tate bidual and the composite agrees on pure tensors. [Polynomial laws](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/PolynomialLaw/Basic.lean#L428-L455) and [the module Chinese remainder map](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/Ideal/Quotient/ChineseRemainder.lean#L28-L44) each use this argument with the factor order exchanged. Both invoke [the same tensor proof](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/LinearAlgebra/TensorProduct/RightExactness.lean#L147-L159). They provide two uses of the lifting method, no independent derivations and no whole precedent for the scaled Hodge–Tate conclusion.

## A removable estimate in the projective defect

At [1207673](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/ReciprocityTheory/GeometryOfNumbers/AsymptoticSequences/ClosingHS.lean#L102-L113) write $f$ for the real defect and $d=D+1$. In [the auxiliary recurrence](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/ReciprocityTheory/GeometryOfNumbers/AsymptoticSequences/ClosingHS.lean#L8-L113), retain $f(2n)-2^D f(n)=o(n^d)$ and only the increments $f(2n+1)-f(2n)=o((2n)^d)$. The global polynomial bound can be dropped.

Fix $\delta>0$ and choose $N\ge1$ so the two absolute errors are at most $\delta n^d$ and $\delta(2n)^d$ for $n\ge N$. Then $g(n)=|f(n)|/n^d$ satisfies
$$
 g(2n+r)\le \tfrac12g(n)+(2^{-d}+1)\delta,\quad r=0,1 .
$$
After $k$ halvings with integer parts, stopping in $[N,2N)$, this gives at most $2^{-k}\max_{N\le j<2N}g(j)+2(2^{-d}+1)\delta$. The first term tends to zero and $\delta$ is arbitrary. The doubling identity alone fails even with the original bound. For $n=2^a u$, $u$ odd, take $f(n)=2^{aD}u^d$ and $f(0)=0$. Doubling is exact, yet $g$ equals one at every odd index. The Akra–Bazzi example controls a different nonnegative recurrence and lacks this defect comparison.

[Exact checks](powers41.py) exercise the factorial identity, the convolution example by two calculations, divisibility, and signed doubling recursions. They supplement the arguments and do not certify historical attribution.
