# G14 and J14 · Which representatives suffice for the actual length bound?

**Pointwise reduction.** Fix an original host, an odd interior prime $\ell$, weight one and the splitting coefficients used in [sumIn](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean#L86-L109). The [large branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L60-L71) requires a bound on every character there. One representative per **local Galois orbit** suffices for exactly the same bound. The number required on a page grows at most linearly with the page index. Counting only the kernels would generally give too few representatives for this argument.

## Why the strict local conditions survive

Use the original [coefficient structure](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L10-L15) and [length definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L116-L120). Write $O$ for the finite DVR inside $\overline{\mathbf Q}_\ell$. Fix $\sigma$ over $\mathbf Q_\ell$. The image $O'=\sigma O$ is another such DVR. Use **the ring isomorphism** $\sigma:O\to O'$ as structural map. It respects the scalar tower since it fixes $\mathbf Z_\ell$. Stability of $O$ is unnecessary.

For a character $\psi$ let $\psi'$ be obtained by applying $\sigma$ to the values. Keep $\Omega,N,e$ and the rational Galois group fixed. Apply the [first assertion of qoExt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/SelmerTransport/QoExt.lean#L17-L23) with $U$ the whole group and the family $\mathrm{shaFam}(\ell N)$. Just as in [the inclusion calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CoefIndep.lean#L47-L66), the character on that group is $\operatorname{dirG}(\psi)^{-1}\chi_\ell^{-e}$. Its first factor changes coefficientwise and the cyclotomic factor stays fixed. The family of local subgroups does not change. This yields
$$
 \mathrm{Vlen}_{O'}(\psi')\,e_O=\mathrm{Vlen}_{O}(\psi)\,e_{O'} .
$$
Both ramification indices are positive and finite. Thus infinitude is equivalent on the two sides. In the finite case the normalized lengths agree. Equivalently the coefficient isomorphism identifies the twisted quotient modules, carries continuous cocycles, coboundaries and every restriction map to their counterparts, and transports chains of submodules bijectively. This gives a direct check of the isomorphism case.

The image of $\psi$ is cyclic of order $m$, hence contains all $m$-th roots in the algebraic closure. Consequently the values of $\psi'$ already belong to $O$ as powers of the values of $\psi$. For this same valued character, now compare $O'$ and $O$ by [coefIndep](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CoefIndep.lean#L68-L77). Its equal-values hypothesis applies only **after** the first step. Combining the two equalities preserves the entire predicate `VLe`, including its non-infinity clause. This part works at other weights too. The count below uses weight one.

## Counting the local orbits in a kernel

Write $m=\ell^j M$ with $(\ell,M)=1$. The exponents of coefficient conjugation on the image are
$$
  (\mathbf Z/\ell^j)^\times \times \langle \ell\bmod M\rangle
       \ \subseteq\ (\mathbf Z/m)^\times .
$$
For the first factor, the shifted cyclotomic polynomial $\Phi_{\ell^j}(1+X)$ is Eisenstein when $j>0$. Its constant term is $\ell$, and modulo $\ell$ only its leading monomial remains. The extension is totally ramified of full totient degree. For the second, the $M$-th roots lift uniquely from the residue field by simple-root lifting. They lie in the unramified extension of degree $\operatorname{ord}_M\ell$, with Frobenius acting by the $\ell$-th power. A smaller degree would have too few roots in the residue field. The two Galois extensions intersect trivially since one is totally ramified and the other unramified. Hence their actions can be chosen independently. Use order one for the trivial factor.

By the [fixed-kernel calculation](lift37.md), coprime powers act freely and transitively on the characters with that kernel. They preserve the host subgroup condition, parity, order and conductor. They preserve the threshold in [the branch calculation](g37.md) since the order $b$ on the odd part of the original level $q$ is unchanged. Thus the number of local orbits in the kernel is exactly $\varphi(M)/\operatorname{ord}_M\ell$.

Use the notation $a,T,w,b,k(b),f_b$ of [the kernel count](g37.md). Write $s=b_{\rm odd}/\ell^{v_\ell(b)}$, $h_b=v_2(\ell^{f_b}-1)$ and $t=c-2$ at exact dyadic depth $c\ge k(b)$. Here $M=2^t s$. The definition of $k(b)$ gives $t\ge h_b$ and $h_b\ge\max(2,v_2(b))$. Therefore any exponent giving one modulo $M$ is a multiple of $f_b$. Since $\ell^{f_b}\equiv1\bmod4$, raising to an odd power preserves the valuation of its difference from one and each squaring increases it by exactly one. Hence
$$
 \operatorname{ord}_M\ell=f_b2^{t-h_b},\qquad
 J_b=\frac{\varphi(M)}{\operatorname{ord}_M\ell}
     =\frac{2^{h_b-1}\varphi(s)}{f_b}.
$$
In particular $J_b$ is independent of depth. The exact number of representatives on the full large branch is
$$
 \frac{2T}{w}\sum_{b\mid w}\frac{\varphi(b)}{\varphi(b_{\rm odd})}\,
       J_b\max(0,a+3-k(b)).
$$
After stabilization it is affine in $a$, uniformly after a common threshold for the fixed finite set of interior primes. For nonsplitting coefficients every realized kernel still contains its full family of coprime powers. Missing kernels only reduce the count. This is a bound for each host on each page, with no common list asserted across changing primes. It does not assert that explicitly enumerating the full character set first would be efficient.

There is a shorter expression for the eventual increment. Put $F_s=\operatorname{ord}_{4s}\ell$, $H_s=v_2(\ell^{F_s}-1)$ and $\rho_\ell(s)=2^{H_s-1}\varphi(s)/F_s$. The same valuation argument gives $f_b=F_s2^u$ and $h_b=H_s+u$ where $u=\max(0,v_2(b)-H_s)$. Thus $J_b=\rho_\ell(s)$. Write $r$ for the odd part of $w$ and $r'=r/\ell^{v_\ell(r)}$. Summing first over the power of two in $b$ contributes $2^{v_2(w)}$. Summing over the power of $\ell$ contributes $1+v_\ell(r)$. Each new depth after the largest threshold therefore adds exactly
$$
 \frac{2T}{r}\,(1+v_\ell(r))\sum_{s\mid r'}\rho_\ell(s)
$$
representatives in the splitting case. For $q=1,\ell=3$ this gives four per depth from two kernels.

**Example.** For $q=11$, an initial order-five character and $\ell=3$, the two component orders are 1 and 5. Their thresholds are 23 and 25. They give $J_1=2$ and $J_5=8$. With $T=w=5$ each new depth from 25 onward therefore contributes four kernels and twenty local orbits. The base-change argument gives no right to merge the eight orbits of a single kernel of the second kind.

## What remains at the consumer

At [the pointwise use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean#L157-L174) a uniform bound on those representatives propagates to all the original large-branch characters at weight one. When summing, restore each orbit's cardinality $\varphi(\ell^j)\operatorname{ord}_M\ell$. Indeed the orbit size times $J_b$ gives $\varphi(m)=2^{c-3}\varphi(b_{\rm odd})$ at level $c$. Multiplying by the kernel count at $b,c$ recovers exactly $(T/w)\varphi(b)2^{c-2}$ characters. Dropping that factor would change the estimate. This reduction proves no uniform bound for the representatives and does not furnish the other weights, the two signs or the dyadic estimate. [The replay](orbits37.py) counts cosets explicitly at small orders, verifies the stabilized order formula by modular tests at the original thresholds, and checks the example. It does not simulate infinite Galois cohomology.
