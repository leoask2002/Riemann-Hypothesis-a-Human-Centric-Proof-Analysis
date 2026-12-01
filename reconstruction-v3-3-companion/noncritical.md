# The noncritical all-prime bound

At scale \(x\), write \(j\) for the original dyadic page, \(E\) for its field, \(D=[E:\mathbb Q]\), \(f\) for an admissible conductor, and \(H=\lfloor x^{401}\rfloor\). G14 requires a bound for every finite sum of \(\log\ell\) times the **complete** strict-kernel lengths over \(1\le h<H\). Its allowance is \(\exp(x^\varepsilon/2)\). On the chosen field \(2^j\ge x^{2+8\varepsilon}\), \(D=O_\psi(2^j)\) and \(\log f=O_{\psi,\varepsilon}(x^{\varepsilon/5}\log^2(2x))\). These inequalities persist throughout the required interval. [Pinned field and sum, lines 12–48](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12) · [Field estimates and previously covered finite layers](../reconstruction-v3-3/moving-classes.md)

## An actual residue-degree obstruction to the direct logarithm estimate

Every page contains \(D_j=\mathbb Q(\zeta_{2^{j+2}})^+\). For \(j\ge1\), 3 is unramified and inert in \(D_j\). Indeed, \(v_2(3^{2^r}-1)=r+2\) for \(r\ge1\), by factoring each successive difference of squares. No power of 3 is \(-1\bmod8\). Thus the image of 3 in \((\mathbb Z/2^{j+2})^\times/\{\pm1\}\) has order \(2^j\). In any number field \(K_0\) containing \(D_j\), every prime over 3 consequently has residue degree \(f_0\ge2^j\). This is independent of how the odd auxiliary primes \(q,d\) are chosen.

Consider the direct use of Yu’s Theorem 1′. Its inputs are \(n\ge2\) nonzero algebraic numbers generating \(K_0\), integers \(b_i\) not all zero, and nonzero \(\Theta=\prod_i\alpha_i^{b_i}-1\). Let \(D_0=[K_0:\mathbb Q]\), let \(e_0,f_0\) be the local indices, and use \(B\ge\max(3,\max_i|b_i|)\). Up to the explicitly positive logarithmic factor
\(\log(4D_0^2 B)\max\{\log(2^{13}3n(n+1)D_0^3V), f_0\log p/n\}\),
the upper bound on \(\operatorname{ord}_{\mathfrak p}\Theta\) is
\[
 C'(n+1)^{2n+4}\frac{p^{f_0}-1}{(\log p)^{n+2}}
       (D_0/f_0)^{2n+2}\prod_{i=1}^n V_i .
\]
Here (0.21)* requires \(V_i\ge\max\{h(\alpha_i),|\log\alpha_i|/(10D_0),\frac12(f_0/D_0)^2\log p\}\); \(C'=9649\cdot80^n\) at \(p=3\). Substitution of just the last lower bounds leaves the factor \((D_0/f_0)^2/2^n\) times \((3^{f_0}-1)/(\log3)^2\). The other positive factors, including the maximum bounded below by \(f_0\log3/n\), give an overall right-hand side greater than \(3^{f_0}-1\), also after normalizing the valuation by \(e_0\), since \(D_0/f_0\ge e_0\). Thus a multiplicative form whose arguments generate a field containing the full dyadic page would receive, even at the single coefficient prime 3, an upper bound larger than \(3^{2^j}-1\), already above \(\exp(x^\varepsilon/2)\) for large \(x\). This comparison tests the theorem’s explicit right-hand side. It gives no lower bound for any actual Selmer group. Smaller argument fields or a different global argument could avoid that constant. [Yu, 1994, Theorem 1′, (0.14)* and (0.21)*, pp. 244–247](https://www.numdam.org/article/CM_1994__91_3_241_0.pdf#page=6)

## What would suffice simultaneously at all primes

Write \(z_{\ell,h}=\operatorname{length}_{\mathbb Z_\ell}Z_{\ell,h}(E)\). One sufficient reconstruction would produce, for each \(h\), a number field \(P_h\) and a nonzero \(\gamma_h-1\), with \(\gamma_h=\prod_i\alpha_{h,i}^{b_{h,i}}\in P_h\), such that
\[
  z_{\ell,h}\le\sum_{\mathfrak l\mid\ell}
       f_{\mathfrak l}\max\{0,v_{\mathfrak l}(\gamma_h-1)\}
      \quad\text{for every }\ell .
\]
This condition asks that the integer given by the norm of the numerator ideal pay for the complete local order. Using the ordinary absolute logarithmic Weil height, even for nonintegral \(\gamma_h\),
\[
 \sum_{\ell,h} z_{\ell,h}\log\ell
 \le \sum_h [P_h:\mathbb Q]\,h((\gamma_h-1)^{-1})
 \le \sum_h [P_h:\mathbb Q]\!
        \left(\log2+\sum_i |b_{h,i}|h(\alpha_{h,i})\right).
\]
The first inequality discards the nonnegative archimedean terms of the height of the inverse; the second uses invariance under inversion and the triangle and product inequalities for height. If the last expression is \(O_{\psi,\varepsilon}((2fD(H+1))^C)\) for a fixed \(C\), its logarithm is \(O_{\psi,\varepsilon,C}(x^{\varepsilon/5}\log^2(2x)+\log x)=o(x^\varepsilon)\). This would satisfy the original bound. The divisibility hypothesis for the actual noncritical sign is the missing inference.

Huber and Kings’ Theorems 1.3.1 and 1.4.1 give the leading-term determinant identity for abelian fields away from powers of 2. For \(k=h+1\ge2\), the regulator in 1.4.1 is the covolume of the image of \(K_{2k-1}(E)\) under the Beilinson regulator. Their Definitions 3.1.3 and 3.2.1 treat twisted cyclotomic classes and polylogarithms. The comparison gives no numerator-ideal domination of the displayed kind. Even a known explicit sublattice of regulator classes gives an upper bound on the full lattice covolume. To upper-bound the torsion from the leading term requires a lower bound for that covolume with the other factors accounted for. [Huber–Kings, first public 2001, revised 2002, Theorems 1.3.1 and 1.4.1, §§3.1–3.2](https://arxiv.org/pdf/math/0101071#page=12)

## Why a characteristic ideal can miss the actual positive length

This issue already occurs on an arithmetic component studied in the same audit. Let \(M\) be the certified real cubic field of conductor \(7\cdot19\cdot43\), and let \(M_n=M\mathbb Q_n\), with \(\mathbb Q_n\) the degree-\(19^n\) subfield of the cyclotomic \(\mathbb Z_{19}\)-extension of \(\mathbb Q\). The single prime over 19 in \(M\) has ramification index three, since its cubic Dirichlet character has nontrivial tame inertia there. The local degrees and ramification indices of \(\mathbb Q_n\) at 19 are \(19^n\). In the compositum, the ramification index is a multiple of both \(3\) and \(19^n\), and the total degree is \(3\cdot19^n\). This proves total ramification throughout the tower. Away from 19 the cyclotomic tower is unramified, including after base change to \(M\); all ramification hypotheses of Fukuda’s theorem hold at \(n_0=0\).

The certified 19-primary class groups \(A_0,A_1\) both have order 19. Fukuda’s Theorem 1(1) gives \(|A_n|=19\) for all \(n\). Its proof identifies the norm projections as surjections (indeed isomorphisms here), so \(X=\varprojlim_{\mathrm{Norm}} A_n\simeq\mathbb Z/19\). The pro-19 group \(\mathrm{Gal}(M_\infty/M)\) acts trivially on this cyclic group, because its automorphism group has order 18. For \(\Lambda=\mathbb Z_{19}[[T]]\), this module is \(\Lambda/(19,T)\); it localizes to zero at every height-one prime. Its characteristic ideal is therefore the unit ideal, and \(\mu=\lambda=0\). Nevertheless the audited strict 19-primary kernel on the corresponding positive orbit has length one. The 19-prime inverted in its class-group test introduces no change on this component: the unique prime over 19 in \(\mathbb Q_n\) is principal (norm of \(1-\zeta_{19^{n+1}}\)), and extending it to \(M_n\) gives the cube of the unique prime above 19. Its ideal class has order prime to 19. Thus a height-one characteristic ideal alone loses a genuine finite contribution. This verified example diagnoses the loss of information; it imposes no large lower bound on the moving G14 family. [Fukuda, 1994, Theorem 1(1) and the norm diagram, p. 264](https://doi.org/10.3792/pjaa.70.264) · [First-layer class-group and original Selmer certificate](../reconstruction-v3-3/positive-depth.md)

The all-prime inference remains open. The direct upper bound on the full dyadic argument field has the wrong scale, the sufficient numerator-ideal comparison is unproved, and a height-one Iwasawa formula alone omits finite modules.
