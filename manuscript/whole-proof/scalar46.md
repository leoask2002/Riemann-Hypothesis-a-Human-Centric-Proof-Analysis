# J20 · The sharp scalar coefficient at the original cutoff

Keep every hypothesis of [SizeWindows and GrowthSizeBound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L122), in particular the integer cardinalities and $x^{3\varepsilon/8}\ge26$. Put
$$
 t=x^{\varepsilon/8},\qquad c=\sqrt[3]{26},\qquad
 B(t)=8+\frac4{t^{17}}+\frac4{t^{12}}+\frac4{t^{13}}.
$$
Then
$$
 G_x < \left(B(c)+\frac4{134^3c}\right)x^{1/2+(C+21/8)\varepsilon}.
$$
The coefficient $8.0000123073851377685\ldots$ is the **least possible** for this implication. At large $t$ the sharp leading constant drops to 8. These conclusions concern the scalar statement used in [the released comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507-L592). They do not assert that an arithmetic family realizes the scalar inputs. The [other use of 26](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L76-L83) is unchanged.

## Upper and lower bounds

As in [Review 19](scale-nineteen.md), set $s=\sqrt x$, $P=x^{C\varepsilon}$, $n_2=nT2$ and
$$
 R=G_x/(Pst^{21}),\quad M=m/(st^4),\quad D=n/(n_2t^8),\quad N=n/(2tn_T),
 \quad U=xm/k,\quad V=kt^8/(n^2s).
$$
All five ratios are positive and at most one. Dividing by the positive multiplier in the weighted inequality, using $a_E\le 2xb$, gives
$$
 R\le\frac4{Pt^{13}}(1+D/s^3)
 +\frac{4D}{Mt^{17}}+\frac{4DU}{st^{13}}
 +8MND+\frac{4NV}{t^{12}}. \tag{1}
$$
The loss from $M<1$ in $8M+4/(Mt^{17})$ is at least $(63/8)(1-M)$ since $M\ge t^{-12}$ and $t\ge2$. Consequently
$$
 R\le H(t,s)-\Delta,\quad H=B(t)+4(s^{-1}+s^{-3})/t^{13},
 \quad\Delta=(63/8)(1-M)+8M(1-ND).
$$
We also have
$$
 R\le B(t)+4/(m^3t)+4m/(n^2t^5)-\Delta. \tag{2}
$$
Indeed $s\ge m/t^4$, and $aU+b_1V\le b_1+aUV$ for $a=4/(st^{13})\le b_1=4/t^{12}$. The last product is exactly $4m/(n^2t^5)$.

Write $F(t)=B(t)+4/(134^3t)$. Suppose $R\ge F(c)$. The decreasing upper envelope satisfies $H(3,\sqrt3)<F(c)$ and $H(c,\sqrt3)<8.000015$. Thus $c\le t<3$, $M,D>0.999$, $m\ge134$ and $n\ge5900$ using $n_2\ge1$. The windows also give $m\le n/t^2$ since $n^2\ge smt^8\ge m^2t^4$. The two terms after $B$ in (2) are convex together in $m$. At the upper endpoint their sum is
$$
 4t^5/n^3+4/(nt^7)<4/(134^3\cdot3).
$$
Thus the lower endpoint dominates. As $536/c^5<2.4$ and $-F'(t)\ge48/3^{13}+52/3^{14}>0.00004$,
$$
 F(c)-F(t)+\Delta<2.4/n^2,\qquad
 t-c<60000/n^2,\qquad 1-D,\,1-N<0.31/n^2. \tag{3}
$$

**A cubic obstruction.** Put $\alpha=c^{-8}=c/26^3$ and $\beta=1/(2c)=c^2/52$. Since $n_2/n=t^{-8}/D$ and $n_T/n=(2t)^{-1}/N$, comparison with the two endpoints gives
$$
 |n_2/n-\alpha|<30/n^2,\qquad |n_T/n-\beta|<4000/n^2.
$$
For the lower deviations use the respective derivative bounds $8/c^9$ and $1/(2c^2)$ times (3). For the upper ones use $D,N>0.999$. The algebraic integer
$$
 Z=nc^2+26^3 n_2 c+52n_T
$$
is positive and at most $27n$ since $26^3n_2/n\le c/0.999$ and $52n_T/n\le c^2/0.999$, with $c<2.963$. At either nonreal conjugate replace $c$ by $\omega c$ for a primitive cube root $\omega$. The approximating terms sum to $nc^2(\omega^2+\omega+1)=0$, leaving absolute value at most
$(3\cdot26^3\cdot30+52\cdot4000)/n<1800000/n$.
The polynomial $X^3-26$ is Eisenstein at 2. Hence $1\le|\mathrm{Norm}(Z)|<27\cdot1800000^2/n$, giving $n<10^{15}$.

**Finite exclusion.** [The certificate](scalar46.py) generates adjacent fractions $p_j/q_j$ for $\alpha$ with increasing denominators, determinants of magnitude one and opposite signs of $q_j\alpha-p_j$. The signs are verified with rational bounds from integer cubing. The determinant then gives $|q_j\alpha-p_j|<1/q_{j+1}$. Choose $q_j\le n<q_{j+1}$. Write
$$
 (n_2,n)=u(p_j,q_j)+v(p_{j+1},q_{j+1}).
$$
Then $|v|=|q_j n_2-np_j|<30q_j/n+n/q_{j+1}<31$. The script includes both boundary values and enumerates every $u$ giving the required denominator. The weaker filter $n|n_2-n\alpha_{\rm low}|\le31$ is safe since $n^2(\alpha-\alpha_{\rm low})<1$. For $n_T$ it suffices to test $\lfloor n\beta_{\rm low}\rfloor$ and the following integer since $4000/n+n(\beta-\beta_{\rm low})<1$. Finally (3) requires
$$
 \left|(n/n_2)^{1/8}-n/(2n_T)\right|=t|D^{1/8}-N|<1/n^2.
$$
The two positive endpoints around $n/(2n_T)$ can be raised to the eighth power exactly. Of 8,509 candidate pairs, 1,629 pass the first filter. **None** pass the last test. This excludes equality as well.

**Sharpness.** Fix $t=c$, $m=134$, $s=m/c^4$, $x=s^2$, $\varepsilon=8\log c/\log x$, $C=0$, $b=1$, $a_E=2x$. Take integers $n\to\infty$, $n_T=\lceil n/(2c)\rceil$, $n_2=\lceil n/c^8\rceil$, $k=n^2s/c^8$. Here $3c^8<134^2$ gives $x>3$, and $k\ge xm$ eventually. All other windows hold. Take equality in both error inequalities. Then (1) is exact with $M=V=1$, $D,N\to1$, $U\to0$. Its limit is $F(c)$.

## Large scales on the unchanged hypotheses

Uniformly as $t\to\infty$, the envelope gives $R\le8+4/t^{12}+O(t^{-13})$. Both coefficients and the exponent $21/8$ are sharp. For any positive integer $q$ fix $\varepsilon=1/q$ and let $t$ run over even integers at least four. Take
$$
 s=t^{4q},\quad x=s^2,\quad m=st^4,\quad n=st^6,\quad n_T=n/(2t),\quad n_2=s/t^2,\quad k=xm .
$$
These cardinalities are integers. Both bounds on $k$ agree. With $b=1$, $a_E=2x$ and both inequalities tight, $M=N=D=U=V=1$ and
$$
 R=8+4/t^{12}+4/t^{17}+4/(st^{13})+4(1+s^{-3})/(Pt^{13}).
$$
In particular any fixed coefficient at a smaller exponent fails even at arbitrarily small fixed positive $\varepsilon$. The constant 8 alone is not an eventual upper bound.

For every fixed $\varepsilon>0$ the leading constant can also be approached at every sufficiently large $x$. Take $m=\lfloor st^4\rfloor$, $n=\lceil st^{10}\rceil$, $n_T=\lceil n/(2t)\rceil$, $n_2=\lceil n/t^8\rceil$, $k=n^2s/t^8$. Then $m\ge s/t^8$ eventually, $n^2\ge smt^8$, and $1-M\le1/(st^4)$, $1-N\le2t/n$, $1-D\le t^8/n$. These tend to zero. At tight errors the single term $8MND$ already tends to 8.

## The modified cutoff from Review 19

This is a different optimization. Replace only the cutoff 26 by $z$ and keep the target $R\le t^3$. Let $t_*$ solve $t_*^3=B(t_*)+4/(28^3t_*)$ and $z_*=t_*^3$. The infimum of sufficient cutoffs lies in
$$
 [z_*,\ z_*+3.5\cdot10^{-8192}].
$$
The lower bound is [the rational family in Review 19](scale-nineteen.md). By (4) there, a violation with $t\ge t_*$ requires $n\ge400$, $t-t_*<0.3/n^2$, $1-D,1-N<0.45/n^2$ and $t^3-z_*<3.5/n^2$. The same derivative argument gives
$$
 |\alpha_*-n_2/n|<1/(200n^2),\qquad
 |\beta_*-n_T/n|<1/(8n^2),\qquad
 \alpha_*=t_*^{-8},\quad \beta_*=(2t_*)^{-1}.
$$
Form the same verified adjacent fractions for $\alpha_*$. This time choose $q_j\le2n<q_{j+1}$. Then $|q_jn_2-np_j|<2/200+1/2<1$, forcing $(n_2,n)=k(p_j,q_j)$ for an integer $k\ge1$. All possible multiples satisfy $k^2 q_j|q_j\alpha_*-p_j|<1/200$. Through $n=10^{4096}$, 7,964 fractions give 54 active fractions and 85 multiples, with largest multiplier nine. None meet the distance condition $\operatorname{dist}(n\beta_*,\mathbb Z)<1/(8n)$. Decimal iteration only suggests a root interval. Signs of the cleared degree-20 polynomial at its endpoints and all subsequent inequalities are checked by integer arithmetic. No conclusion about sufficiency at $z_*$ follows.

Run [scalar46.py](scalar46.py) with Python 3. The checks also substitute 36 exact extremizers into the unexpanded release inequalities. An [independent substitution test](scalarcheck46.py) varies the cardinalities, error bounds and endpoints on 1,152 additional rational inputs.
