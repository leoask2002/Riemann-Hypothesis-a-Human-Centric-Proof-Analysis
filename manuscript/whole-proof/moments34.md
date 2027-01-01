# G14 · How much do the even weights contribute?

The [separated exterior sum](g14-signed.md#exact-exterior-reduction) and [the best uniform powers for that estimate](exterior-eighteen.md#what-is-sharp) leave open the relative size of the three numerical charges. Keeping parity gives their constants and a first correction. These formulas concern upper bounds. The lengths need not attain them.

## Two different estimates

First consider [the local inequality final_le](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L31-L47). It only assumes real $M\ge2$, $t\le M$ and natural $a,b$. The least real exponent with coefficient one for
$$
 t(M^a+2M^{b+1})\le M^\lambda
$$
is $\lambda=\log_2(2^{a+1}+2^{b+3})$. Indeed the left side is largest at $t=M$. Divide then by $M^\lambda$. Both powers in the ratio have negative exponents, so its maximum is at $M=2$, with equality. The least integer exponent is $\max(a+1,b+3)+1$. This holds even when $t$ is negative. [The last line of sumOut](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L222-L231) takes $a=C_1$, $b=3K$. Its earlier steps use more information than this scalar inequality allows. The two [historical comparisons](scales34-uses.csv) absorb an additive term but lack the full varying multiplier and two exponents.

The following calculation instead retains the actual prime and weight at the [case split](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L49-L231). Fix the original character and finite excluded set $P$ from the [host reduction](g14-signed.md). Write $u=t-1$, $M=Nt$. For each fixed integer $j\ge0$ set
$$
 S_j(u)=\sum_{\substack{p\notin P\ \mathrm{odd\ prime}\\1\le h\le u,\ p-1\mid 2h}}(ph)^j,
 \qquad E_j(u)=\sum_{\text{same pairs},\ 2\mid h}(ph)^j.
$$
Each pair is counted once. The factor $\log p$ already belongs to the [local estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L114-L121). No further logarithm is multiplied into these moments.

## A parity identity

Let $T_{j,c}$ be $S_j$ restricted to $p\equiv c\bmod 4$. Put $v=(p-1)/2$, $h=kv$. For $c=1$ all $h$ are even. For $c=3$ precisely the even $k$ contribute. Hence, allowing real cutoffs with the usual floors,
$$
 S_j=T_{j,1}(u)+T_{j,3}(u),\qquad
 E_j=T_{j,1}(u)+2^jT_{j,3}(u/2).
$$
In particular the naive half of the total is wrong even asymptotically.

## Positive moments

Write $L=\log u$, $s=2j+1$, $Z_j=\zeta(j+1)$ and $B_j=(1/s-\log 2)Z_j-\zeta'(j+1)$. For either residue and $j\ge1$,
$$
 T_{j,c}(u)=\frac{2^j u^s}{s}
 \left(\frac{Z_j}{L}+\frac{B_j}{L^2}+O_{P,j}(L^{-3})\right).
$$
Consequently
$$
 \frac{E_j}{S_j}=\frac{1+2^{-j-1}}2+
 \frac{2^{-j-2}\log 2}{L}+O_{P,j}(L^{-2}).
$$

**Proof.** Use the classical prime number theorem for the two fixed reduced classes modulo 4 with remainder $O_A(y/\log^A y)$ for any fixed $A$. This quantitative form is an external mathematical input. It is stronger than a bare density statement. Partial summation with $p=2v+1$ gives, as $w$ grows,
$$
 \sum_{\substack{v\le w,\ 2v+1=p\notin P\\p\ \mathrm{prime},\ p\equiv c\bmod4}}
 [v(2v+1)]^j
 =\frac{2^j w^s}{s}
 \left(\frac1{\log w}+\frac{1/s-\log2}{\log^2 w}+O_{P,j}(\log^{-3}w)\right).
$$
The change of variables cancels the density $1/2$. Integrate $2^j v^{2j}/\log(2v)$ twice by parts starting at 2. The omitted lower powers and the shift by one cost $O_j(1+w^{2j})$ besides the fixed exclusions. Multiply by $k^j$ at $w=u/k$. For $k\le\sqrt u$ expand the reciprocal logarithms at $L$. The remainder is bounded after summation because $\sum k^{-j-1}(1+\log^2 k)$ converges. The sum of $\log k/k^{j+1}$ is $-\zeta'(j+1)$. The actual tail $k>\sqrt u$ costs $O_j(u^s u^{-j/2})$ by counting every integer $v$ instead of just primes. The extended main terms have negligible tails as well. The parity formula at $L-\log 2$ now gives the ratio.

## The zeroth moment needs another proof

Define
$$
 C_c=\lim_{y\to\infty}\left(\sum_{\substack{p\le y,\ p\notin P\\p\ \mathrm{prime},\ p\equiv c\bmod4}}\frac1{p-1}-\tfrac12\log\log y\right),
 \quad D_0=\log 2-1+\gamma ,
$$
with Euler's constant $\gamma$. Then
$$
 T_{0,c}(u)=u\log\log u+2C_c u+D_0 u/L+o_P(u/L).
$$
Indeed sum $\lfloor u/v\rfloor$ first. Removing the floors gives $2u$ times the prime sum through $2u+1$. Partial summation of the same prime number theorem gives the defining asymptotic with error $O_P(\log^{-2}y)$, since $1/(p-1)-1/p$ is summable with tail $O(1/y)$. Expanding $\log\log(2u+1)$ contributes $(\log2)u/L$. For the discarded fractional parts, the measures putting mass $L/u$ at each eligible $v/u\in(0,1]$ converge on every fixed interval to its length. The bounded integrand $\{1/x\}$ is Riemann integrable, with any value at zero. Thus the discarded sum divided by $u/L$ tends to
$$
 \int_0^1\{1/x\}\,dx=\sum_{k\ge1}\left(\log(1+1/k)-1/(k+1)\right)=1-\gamma.
$$
In particular
$$
 E_0=\tfrac32u\log\log u+(2C_1+C_3)u+
 \left(\tfrac32D_0-\tfrac12\log2\right)u/L+o_P(u/L).
$$
The limiting even share is $3/4$. The exclusions can affect the first correction to this ratio, unlike the positive moments.

## Return to the original host

Write $r$ for the odd part of the order, $n$ for the group index, and $A,D,G,Z$ for the four exponents I, II, III and Z. Retaining the [original four inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L73) gives the exact numerical cap
$$
 uM^A + N^D((n/2)S_D-rE_D) + (r-1)N^G E_G + N^Z E_Z .
$$
Remove the last term only when using the separate zero proof. Put $\beta_j=(1+2^{-j-1})/2$, $F_0=2u\log\log u$ and $F_j=2^{j+1}Z_j u^{2j+1}/((2j+1)L)$ for $j\ge1$. Substituting $F_j,\beta_jF_j$ for $S_j,E_j$ gives a relative error tending to zero uniformly over the admitted hosts for fixed character and exponents as $t$ grows. Indeed the II bracket is at least $(7n/16)S_D$ by $n\ge16r$, and the other terms are nonnegative. The same observation controls the errors when retaining the displayed corrections. This argument does not cover $t$ fixed with the dyadic degree growing. That family was essential to [the earlier optimal-power test](exterior-eighteen.md#what-is-sharp).

[Independent finite enumerations](moments34.py) compare summing over $h$, counting prime divisors of the shifted form and using polynomial power sums. They test the exact identities and sample the asymptotic approximations. A numerical sequence cannot certify the prime number theorem or replace the four arithmetic estimates.
