# When the strict kernel descends the dyadic tower

Put \(D_n=\mathbb Q(\zeta_{2^{n+2}})^+\), of degree \(2^n\), and let \(p\) be any odd prime. For \(p\equiv1\bmod4\) set \(c=v_2(p-1)\), and for \(p\equiv3\bmod4\) set \(c=v_2(p^2-1)\). Define
\[
 m_p=2c-3+\lfloor\log_2 p\rfloor.
\]
For every \(j\ge m_p\) and \(h\ge1\) with \(p-1\mid h\), restriction is an isomorphism of the **entire** strict groups
\[
 Z_{p,h}(D_{m_p})\ \xrightarrow{\ \sim\ }\ Z_{p,h}(D_j). \tag{1}
\]
Here \(Z\) has the discrete coefficient \(A=(\mathbb Q_p/\mathbb Z_p)(-h)\), allows ramification only above \(p\) at finite places, and tests for vanishing at every place above \(p\). If the lower group is nonzero, (1) retains it. Fukuda and Komatsu's Theorem 1.1 concerns the ratio of ordinary class numbers in the same real fields, with exactly this \(m_p\). The passage from that ratio to local conditions and full twisted kernels is the deduction below. [Fukuda–Komatsu, 2010, Theorem 1.1, pp. 360–361](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.720.pdf#page=3) · [Pinned coefficient and local conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L46)

## Two modules on which the relative group acts trivially

Write \(F=D_j,\ K=D_{m_p},\ H=\operatorname{Gal}(F/K)\). The class-number theorem gives \(v_p(h_F)=v_p(h_K)\). Extension of ideals is injective on the \(p\)-part since its composite with norm is multiplication by \([F:K]\), a power of two. Equal finite orders make extension an isomorphism on \(p\)-parts, with inverse the norm multiplied by \([F:K]^{-1}\) in \(\mathbb Z_p\). In particular \(H\) fixes \(\operatorname{Cl}(F)\{p\}\). This argument uses only the valuation of the ratio and remains valid if \(p\mid h_K\).

Choose the signed representative \(u=\pm p\equiv1\bmod4\) and put \(t=v_2(u-1)\). The image of \(p\) in the real dyadic Galois group is represented by \(u\). Since \(v_2(u^{2^a}-1)=t+a\), the decomposition subgroup of \(p\) has index \(2^{\min(n,t-2)}\) in \(\operatorname{Gal}(D_n/\mathbb Q)\). For \(p\equiv1\bmod4\) one has \(t=c\), and for \(p\equiv3\bmod4\) one has \(t=c-1\). In both cases \(m_p\ge t-2\). Thus above each \(v\mid p\) of \(K\) there is a single \(w\mid v\) in \(F\), and the extension at this prime is unramified. Each \(w\) is fixed by \(H\).

The local-boundary term associated to the coefficient sequence at \(w\) is \(A^{G_{F_w}}/pA^{G_{F_w}}\). The completions \(F_w\) and \(K_v\) are unramified over \(\mathbb Q_p\), so both are disjoint from each totally ramified \(\mathbb Q_p(\mu_{p^b})\). Consequently \(A^{G_{F_w}}=A^{G_{K_v}}\). Every local lift of \(H=\operatorname{Gal}(F_w/K_v)\) lies in \(G_{K_v}\) and fixes this group pointwise. The direct sum of the boundary terms therefore carries the trivial \(H\)-action. Multiple places above \(p\) are allowed; a single global boundary need not cancel all their components.

## From the residual lift to all depths

Let \(e=|H|^{-1}\sum_{\sigma\in H}\sigma\in\mathbb Z_p[H]\) and \(e'=1-e\). The residual coefficient \(A[p]\) is trivial over \(\mathbb Q\) because \(p-1\mid h\). For \(z\in e'Z_{p,h}(F)[p]\), lift \(z\) through the global coefficient sequence to \(H^1(G_{F,S_p},A[p])\), and apply \(e'\) to the lift. The resulting character \(\tilde z\) still maps to \(z\). Its local restrictions lie in the images of the boundary terms just computed. The restriction map to the sum over \(w\mid p\) respects \(H\); the connecting maps do too. Hence \(e'\) annihilates those restrictions. The character \(\tilde z\) is now unramified at every finite place and split above \(p\). As \(p\) is odd it belongs to \(\operatorname{Hom}(\operatorname{Cl}(F),\mathbb F_p)\) by class field theory. The triviality of \(H\) on the \(p\)-class group kills its \(e'\)-part. This proves \(e'Z_{p,h}(F)[p]=0\), and hence \(e'Z_{p,h}(F)=0\) by \(p\)-primary torsion.

Restriction embeds \(Z_{p,h}(K)\) by corestriction after restriction. Corestriction of a strict class remains strict by the local Mackey formula, both on decomposition groups at \(p\) and on inertia at every other finite prime, including 2. Restriction after corestriction is \(\sum_{\sigma\in H}\sigma\); this now acts on all of \(Z_{p,h}(F)\) by \(|H|\). Division by \(|H|\) gives surjectivity and the stated inverse \(|H|^{-1}\operatorname{cor}\) to (1).

## Consequences at the release scale

In both congruence cases \(2^c\le2(p+1)\). Thus \(2^{m_p}\le p(p+1)^2/2\). Since \(2^j\ge x^{2+8\varepsilon}\), every odd \(p\le x^{2/3}\) has \(m_p<j\) uniformly for sufficiently large \(x\). At **every** requested weight divisible by \(p-1\), all the dyadic-core classes then come from degree at most \(p(p+1)^2/2\), and the relative summand is zero to all depths. The upper weight cutoff \(x^{401}\) does not enter this descent.

For the actual page \(E\supset F\), let \(V=\operatorname{Gal}(E/F)\) and \(s=|V|\le4\operatorname{ord}(\psi)\). Corestricting from \(E\) first and using (1) shows that the norm image in \(Z_{p,h}(E)\) is contained in \(\operatorname{res}_{E/K} Z_{p,h}(K)\). Therefore
\[
 s\,Z_{p,h}(E)^V\ \subseteq\ \operatorname{res}_{E/K}Z_{p,h}(K)
   \ \subseteq\ Z_{p,h}(E)^V .
\]
For \(p\nmid s\), equality follows and restriction from \(K\) is injective. For the remaining \(p\), the quotient is killed by \(p^{v_p(s)}\), so its logarithmic order is at most \(v_p(s)\log|Z_{p,h}(E)[p]|\). Indeed every subquotient of a finite abelian \(p\)-group has at most as many elementary divisors as the original group. The residual estimate bounds the sum of these errors over \(h<H\) by \(O_\psi(HD\log(2f))\), where \(D=[E:\mathbb Q]\) and \(f\) is a conductor bound. This controls the invariant quotient only. Additional isotypic parts under \(V\) may persist even when \(p\nmid s\). [Residual estimate on the actual host](../reconstruction-v3-3/moving-classes.md)

There is also a range where the descended groups themselves fit the G14 budget. At odd \(p\), restriction to the CM extension \(D_{m_p}(i)\) is injective, by restriction–corestriction of degree two. Its degree and conductor are \(O(p^3)\). The integral estimate on this field gives \(\log|Z_{p,h}(D_{m_p})|\le\exp(C p^3h^2\log(2ph))\) with an absolute \(C\). If \(p-1\mid h\) then \(p\le h+1\). Consequently for any fixed \(0<b<1/5\), all such primes and \(1\le h\le x^{b\varepsilon}\) contribute at most \(\exp(o(x^\varepsilon))\) to the summed log orders of the invariant pieces on \(E\), uniformly in the admissible page. There are polynomially many pairs and the above bounded-exponent error is also absorbed. The low-degree field here has only dyadic conductor. The other weights in (1) still have the exact descent without this last bound. [Integral transfer estimate](integral-transfer.md)
