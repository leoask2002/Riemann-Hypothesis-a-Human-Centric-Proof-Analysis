# Appendix E. Analytic proofs

We give the analytic deductions used in Chapters 4 and 5. The arithmetic premise enters at (A3). Everything from that premise to the public zero locations follows below using the classical analysis and finite-character facts specified at the end. Ordinary complex \(L\)-functions are understood meromorphically. The statement (A13) specifies the exceptional pair at a principal pole.

## E.1 The ramp, growth and centering

**Lemma E.1.** For each admissible character in Theorem 4.2, \(G_\chi\) is continuous on \([1,\infty)\), satisfies \(|G_\chi(x)|\le C_\chi x^2\), and has the Mellin transform (A6). Its meromorphic continuation is regular at \(s=1\).

**Proof.** On a compact interval the defining sum of positive-part ramps \((x/n-1)_+\) has only finitely many nonzero terms. Since \(\Lambda_{\rm vM}(n)\le\log n\le n\), \(|\chi(n)|\le1\), each summand has absolute value at most \(x\). There are at most \(\lfloor x\rfloor\) positive indices \(n\le x\). Also \(x\log x\le x^2\) there. The claimed bound and continuity follow, including at each integer where a new ramp has value zero. The finite real sum \(G_F\) inherits both estimates.

Let \(q=\Re s>1\). The integrals of the absolute values of all terms are bounded in total by
\[
 \frac{1}{q(q-1)}\sum_{n\ge2}\Lambda_{\rm vM}(n)n^{-q}<\infty .
 \tag{E1}
\]
Here the real ramp integral is (A5) with \(q\) in place of \(s\), and \(\sum (\log n)n^{-q}\) converges. This proves absolute interchange. On every closed half-plane \(q\ge1+\alpha,\ \alpha>0\), the Euler product can be logarithmically differentiated termwise. Expanding the geometric series gives
\[
 -D_\chi(s)=\sum_p\sum_{j\ge1}
       (\log p)\chi(p)^j p^{-js}
   =\sum_{n\ge2}\Lambda_{\rm vM}(n)\chi(n)n^{-s}. \tag{E2}
\]
Multiplying by (A5) proves the ramp formula. The Mellin transforms of \(x\) and \(x\log x\) on \([1,\infty)\) are \(1/(s-1)\) and \(1/(s-1)^2\), by integration or differentiation. This proves (A6) on \(q>1\).

For \(\chi\ne\mathbf1\), Lemma E.7 supplies \(L(1,\chi)\ne0\). Thus \(D_\chi\) is regular at one and \(-D_\chi(s)/s+D_\chi(1)\) vanishes there. To compute the conductor-one constant, subtract the integral from the series for \(\zeta\). In \(\Re s>1\),
\[
 \zeta(s)-\frac1{s-1}
 =\sum_{n\ge1}\left(n^{-s}-\int_n^{n+1}v^{-s}\,dv\right). \tag{E3}
\]
The summands are bounded by \(C_K n^{-1-\inf_K\Re s}\) on each compact set \(K\) in \(\Re s>0\), by integrating the derivative of \(v^{-s}\). At \(s=1\) their sum is \(\lim_{N\to\infty}(\sum_{n=1}^N n^{-1}-\log(N+1))=\gamma_E\). Setting \(h=s-1\) gives \(\zeta=h^{-1}(1+\gamma_E h+O(h^2))\). Hence \(\zeta'/\zeta=-h^{-1}+\gamma_E+O(h)\) and the uncentered ramp transform is \(h^{-2}-(1+\gamma_E)h^{-1}+O(1)\). The corrections (A1) remove both terms. [Formal coarse growth bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/GchiGrowth.lean#L9) · [Ramp interchange](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L65) · [Transform after centering](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiModOne.lean#L115)

## E.2 The poles of the real family transform

**Lemma E.2.** In the half-plane \(\Re s>0\), the only singularities of \(\Phi=\mathcal MG_F\) are simple poles at the zeros of retained characters or of their inverses. Their residues satisfy (A7), including its positivity at a real pole.

**Proof.** Character conjugation commutes with the defining Dirichlet series and, by continuation, gives \(L(s,\bar\chi)=\overline{L(\bar s,\chi)}\). The differentiated identity at real \(1\) gives the required conjugation law for \(D_\chi(1)\) when \(\chi\) is nonprincipal. Thus \(G_{\bar\chi}(x)=\overline{G_\chi(x)}\). Applying the transform to the sum \(2\Re G_\chi=G_\chi+G_{\bar\chi}\) gives two holomorphic transforms in their initial common half-plane. This also specifies their meromorphic continuation. In particular \(\Re(\mathcal MG_\chi(s))\) would in general be the wrong function of complex \(s\).

By Lemma E.1, the apparent singularity at one is removable. Zero is outside the working half-plane. Every remaining pole can only come from the logarithmic derivative. Analytic continuation of \(L\) is given in E.6 for primitive characters and by (A14) for induced characters. No such function is identically zero, by its Euler product for \(\Re s>1\). At \(\rho\ne1\), holomorphic factorization \(L(s)=(s-\rho)^mh(s)\), \(h(\rho)\ne0\), separates the term \(m/(s-\rho)\) of \(D(s)\). Hence the residue of (A6) is \(-m/[\rho(\rho-1)]\). Addition over the character and inverse with weights \(a_\chi/2\) gives (A7). If there is any zero, at least one positive weight multiplies a positive integer. The sum \(S_\rho\) is strictly positive. A real pole has \(0<\rho<1\) by E.7, whence \(c_\rho=S_\rho/[\rho(1-\rho)]>0\).

To obtain local finiteness, take any compact subset of the open positive half-plane. Infinitely many distinct zeros of this finite family there would give a convergent sequence of distinct zeros of one character or inverse. The local factorization forbids that at ordinary points. A neighborhood of the principal pole is zero-free by (E3). Thus each compact subset meets finitely many poles. [One-character continuation and local principal parts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L137) · [Positive family pole data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L248) · [Finiteness on a compact disk](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauFinite.lean#L9)

## E.3 Logarithmic windows and signed moments

**Lemma E.3.** Assume (A4) for every \(\eta>0\) at arbitrarily large \(Y\), with the nonnegative, locally weighted integrable majorant stated in Chapter 4. The interior contribution to the right-hand side of (A9) is at most \(2e^{\eta U}(\sigma-\theta)^{-k}\) when \(U=\log Y\) and \(k\ge0\).

**Proof.** Because \(g(u)=G_F(e^u)\) is real and \(|g(u)|\le C_0e^{2u}\), the Laplace integral converges absolutely for \(\Re s>2\). On any closed half-plane \(\Re s\ge2+h,\ h>0\), \(C_0u^j e^{-hu}\) dominates its \(j\)-th differentiated integrand for every fixed integer \(j\ge0\). Dominated differentiation gives (A8), including the factor \((-1)^k/k!\). The integrals of both \(g w_k\) and \(|g|w_k\) converge. Applying the norm inequality for integrals at \(\sigma+it\), then adding the signed integral at \(\sigma\), gives \(\int (|g|+g)w_k=2\int g_+w_k\), proving (A9). The factor \(g_+(u)=\max(g(u),0)\) follows pointwise for either sign.

Set \(V=(1+\delta)U\), \(\widetilde R(u)=R(e^u)\). Substitution \(y=e^u\) turns (A4) into \(\int_U^V\widetilde R(u)e^{-\theta u}\,du\le e^{\eta U}\). Since \(e^v\ge v^k/k!\) for \(v\ge0\),
\[
 w_k(u)\le(\sigma-\theta)^{-k}e^{-\theta u}
 \quad(u\ge0).
 \tag{E4}
\]
Multiplying by \(2g_+\le2\widetilde R\) on \([U,V]\) proves the bound. If (A3) was the initial hypothesis, \(|C|\delta\log Y\le Y^\eta\) eventually for every \(\eta>0\), so the \(Y\)'s can be chosen beyond both thresholds.

For a test of why interior control is needed, let \(u_*=(1+\delta/2)U\). On the log window choose a fixed smooth bump translated to \([u_*-1,u_*+1]\), between zero and one and equal to one on the middle unit interval, and give it height \(e^{2(u_*-1)}\). For large \(U\) it vanishes at both endpoints and respects the envelope \(e^{2u}\). Its weighted integral is at least a positive constant times \(e^{(2-\theta)u_*}\), which exceeds \(e^{\eta U}\) for small fixed \(\eta>0\). This example concerns arbitrary functions satisfying that envelope. It explains the need for an extra hypothesis on a whole interval when applying the comparison. [Logarithmic change of variables](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypUOfWindowHyp.lean#L29) · [Differentiation of Laplace integrals](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/IteratedDerivLaplace.lean#L84) · [Window and complement in the signed inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindowIneq.lean#L27)

## E.4 Explicit control of the two tails

**Lemma E.4.** For each \(\delta>0\) there are \(\sigma>2\) and \(C_\delta>0\) such that for every \(U\ge1\) the order in Chapter 4 satisfies \(k\ge U\), and the left side of (A10) is at most \(C_\delta\sigma^{-k}\).

**Proof.** For \(b>0\), integration by parts, starting at \(k=0\), gives \(\int_0^\infty u^ke^{-bu}\,du/k!=b^{-k-1}\). On \(u<U\) insert \(e^{\ell(U-u)}\ge1\), on \(u>V\) insert \(e^{\ell(u-V)}\ge1\). Both resulting integrands are positive. Extending each to the positive half-line and applying this integral gives (A10).

Write \(M=\ell(1+\delta)\), \(\sigma=M(2+\ell)\), \(K=(1+\delta/2)\sigma\), \(k=\lceil KU\rceil\), where \(\ell=2+6/\delta\). Then \(\ell>2,\ M>\ell,\ \sigma>\ell(\ell+2)>2+\ell\), and \(KU\le k<KU+1\). In particular \(k\ge U\). Set \(b_-=\sigma-2-\ell,\ b_+=\sigma-2+\ell\), both positive. For any \(b>0\) and real \(v\), the inequality \(\log t\le t-1\) gives
\[
 \frac{e^v}{b^{k+1}}
 \le \frac{\sigma^{-k}}{b}
      \exp\left(v+k\frac{\sigma-b}{b}\right).
 \tag{E5}
\]
For the right tail \(b=b_-\), \(v=-\ell V=-MU\). From \(\ell\delta=6+2\delta\) one obtains
\[
 \begin{aligned}
 (1+\delta/2)(2+\ell)&=M-1,\qquad K=M(M-1),\\
 (\sigma-b_-)/b_-&=1/(M-1).
 \end{aligned}
 \tag{E6}
\]
For example, subtracting the left of the first identity from its right gives \(\ell\delta/2-3-\delta=0\). Hence the exponent in (E5) is at most \(1/(M-1)\le1\). For the left tail use \(b=b_+,\ v=\ell U\). Now \((1+\delta/2)(\ell-2)=\ell+1\) and \(\ell(\ell-2)\le\sigma\). The latter is exactly \(\ell b_+\le(\ell+1)\sigma\). Therefore
\[
 k(\ell-2)\ \ge\ KU(\ell-2)
     =(\ell+1)\sigma U\ \ge\ \ell b_+ U .
 \tag{E7}
\]
The exponent in (E5) is \(\ell U-k(\ell-2)/b_+\le0\). Thus one may take \(C_\delta=e/b_-+1/b_+\). This proves the lemma with the constants in the release. Multiplication by \(2C_0\) covers \(2g_+\) outside the window. Inside, use Lemma E.3. Since \(e^{\eta U}\ge1\) and \(\sigma>\sigma-\theta>0\), the sum is bounded by (A11) with \(C_1=2+2C_0C_\delta\). This \(C_1\) is fixed before \(\eta,U,k,t\) are chosen. [Exponential tilts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L18) · [Choice of parameters and ceiling inequalities](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L80) · [Assembly of the uniform estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L40)


## E.5 Choosing the pole and keeping the same order

**Lemma E.5.** Let \(Z\) be the locally finite set of poles from E.2, lying strictly left of \(\sigma\), with some \(\rho_0\in Z\) satisfying \(\Re\rho_0>\theta>0\). Put \(E_0=\sigma-\theta\). There are \(t\in\mathbb R\), a pole \(\rho_*\) and constants \(0<d<r<E_0\), \(b>0,\ B\ge0\) such that for all \(k\ge0\),
\[
 |A_k(\sigma+it)|+\Re A_k(\sigma)
     \ge b d^{-k}-B r^{-k}. \tag{E8}
\]

**Proof.** First inspect the closed disk centered at \(\sigma\) of radius \(E_0\), entirely in \(\Re s>0\). There are finitely many poles in it. If the disk is empty, put \(D=E_0\). Otherwise let \(D\) be the distance to the closest pole. In either case \(B(\sigma,D)\), the **open** disk, is pole-free.

If no pole satisfies \(\sigma-\Re w<D\), the closed disk cannot have been empty, because \(\rho_0\) satisfies \(\sigma-\Re\rho_0<E_0\). For any pole at distance \(D\),
\[
 D=|w-\sigma|\ge\sigma-\Re w\ge D .
\]
Equality forces \(\Im w=0,\ w=\sigma-D\). Thus there is precisely one closest pole and it is real. Moreover \(D\le\sigma-\Re\rho_0<E_0\). Write \(\rho_*=\beta=\sigma-D\), \(d=D\), \(t=0\). By finiteness, choose \(r\) strictly between \(d\) and the lesser of \(E_0\) and the next pole distance in the original disk (use \(E_0\) alone if there is none). A neighborhood of the closed disk contains precisely this one singularity.

In the remaining case, choose a pole \(w_1\) with horizontal distance \(h=\sigma-\Re w_1<D\). Start at \(z_0=\sigma+i\Im w_1\). Choose \(\alpha>0\) smaller than both \((D-h)/2\) and \((\sigma-D)/2\). This is possible since \(D\le E_0<\sigma\). The closed disk \(\overline B(z_0,D+\alpha)\) contains only finitely many poles. For \(z=\sigma+it\) with \(|t-\Im w_1|<\alpha\), the point \(w_1\) stays within distance \(D\), and all poles within distance \(D\) of \(z\) belong to that finite list. Distinct sites \(p,q\) on the list can be equidistant at at most one height \(t\). Indeed,
\[
 \begin{aligned}
 |z-p|^2-|z-q|^2
 &=(\sigma-\Re p)^2-(\sigma-\Re q)^2\\
 &\quad+(\Im p)^2-(\Im q)^2-2t(\Im p-\Im q).
 \end{aligned}\tag{E9}
\]
For unequal imaginary parts this is a nonconstant affine function of \(t\). For equal imaginary parts, it cannot vanish, since both real parts are strictly less than \(\sigma\) and the points are distinct. Avoid these finitely many heights. The nearest pole \(\rho_*\) to \(z\) is unique and its distance \(d\) is strictly less than \(D\). Choose \(r\) strictly between \(d\) and the lesser of \(D\) and the distance to the next listed pole. The closed disk \(\overline B(z,r)\) meets only \(\rho_*\), and \(\overline B(\sigma,r)\) is pole-free.

In either case fill in the removable singularity of \(H(s)=\Phi(s)-c_{\rho_*}/(s-\rho_*)\) on the relevant disk. Its maximum modulus \(M\) on \(|s-z|=r\) is finite. Cauchy’s formula bounds the normalized \(k\)-th derivative of \(H\) at \(z\) by \(Mr^{-k}\). The normalized derivative of the principal part equals \(c_{\rho_*}/(z-\rho_*)^{k+1}\). In the displaced-center case a second application of Cauchy on \(|s-\sigma|=r\) bounds \(|A_k(\sigma)|\le M'r^{-k}\). The reverse triangle inequality now gives (E8) with \(b=|c_{\rho_*}|/d,\ B=M+M'\). In the real case \(\Re A_k(\sigma)\ge (c_\beta/d)d^{-k}-Mr^{-k}\), since \(c_\beta>0\) and \(\sigma-\beta=d>0\). Adding \(|A_k(\sigma)|\ge0\) proves (E8) with \(b=c_\beta/d,\ B=M\).

Finally, choose \(\eta=\frac12\log(r/d)\) and apply (A11) beyond any prescribed \(U_0\). Multiplication by \(r^k\) gives \(b e^{2\eta k}\le B+C_1e^{\eta U}\), using \(r<\sigma-\theta\). Its left side is at least \(b e^{2\eta U}\), impossible for sufficiently large \(U\). This completes the analytic zero exclusion. Each radius was chosen strictly inside the available open domain before applying Cauchy. [Selection at the real center](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauDichotomy.lean#L24) · [Breaking equidistance ties](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauNearest.lean#L36) · [Uniform error after subtracting the principal part](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauPoleAsym.lean#L19) · [Lower bound compared at the window order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83)

## E.6 Primitive completion and reflection

**Lemma E.6.** Let \(\psi\) be primitive of conductor \(f\), with parity \(\psi(-1)=(-1)^a\). Then (A15) holds meromorphically. A nonprincipal primitive \(L(s,\psi)\) is entire. In \(0<\Re s<1\), a zero at \(s\) gives a zero of the inverse character at \(1-s\).

**Proof.** First take \(f>1\), so \(\psi\) is nonprincipal. Put \(e(v)=e^{2\pi i v}\), \(\tau(\psi)=\sum_{r\bmod f}\psi(r)e(r/f)\). The finite Fourier transform is
\[
 \sum_{r\bmod f}\psi(r)e(mr/f)=\bar\psi(m)\tau(\psi).
 \tag{E10}
\]
For a unit \(m\), substitute \(mr\) for \(r\). If \(p\mid(m,f)\), primitivity gives a unit \(b\equiv1\bmod(f/p)\) with \(\psi(b)\ne1\), since otherwise the character descends under the surjection of unit groups to modulus \(f/p\). Multiplication of \(r\) by \(b\) leaves \(e(mr/f)\) unchanged and multiplies the sum by \(\psi(b)\). It is zero. This also covers \(m=0\). Orthogonality of exponentials gives the sum of the squares of the absolute values of the left side, over \(m\bmod f\), as \(f\sum_r|\psi(r)|^2=f\varphi(f)\). By (E10) this equals \(\varphi(f)|\tau(\psi)|^2\), so \(|\tau(\psi)|=\sqrt f\).

Form the theta series \(\Theta_{\psi,a}(y)=\sum_{n\in\mathbb Z}n^a\psi(n)e^{-\pi n^2y/f}\), \(y>0\). Use \(\widehat H(\xi)=\int H(x)e^{-2\pi i x\xi}dx\). The Fourier transform of \(x^ae^{-\pi yx^2/f}\) is \((f/y)^{1/2}(-if\xi/y)^a e^{-\pi f\xi^2/y}\) for \(a=0,1\), by the Gaussian Fourier integral and one differentiation. Apply Poisson summation on each residue class modulo \(f\). Its frequencies are \(m/f\), with coefficient \(f^{-1}e(mr/f)\). Formula (E10) and the normalization just computed give
\[
 \Theta_{\psi,a}(y)
   =\epsilon_\psi\, y^{-a-1/2}\Theta_{\bar\psi,a}(1/y),
 \qquad \epsilon_\psi=\tau(\psi)/(i^a\sqrt f).
 \tag{E11}
\]
There is no constant term in either series, so they decay exponentially at infinity, and (E11) gives the corresponding decay at zero after a fixed power of \(y\). The Mellin integral of \(\Theta_{\psi,a}(y)y^{(s+a)/2}/2\) against \(dy/y\) is entire. For \(\Re s>1\) the sum and integral interchange absolutely. Positive and negative indices double the sum by parity, and the gamma integral gives exactly \({\cal L}(s,\psi)\) in (A15). Substituting \(1/y\) into (E11) proves the functional equation everywhere. The reciprocal gamma function is entire, giving the continuation of \(L\). For imprimitive nonprincipal characters apply the finite Euler factors (A14), obtained in the Euler-product half-plane and continued. Their primitive inducer must also be nonprincipal.

For \(f=1\), use the even theta series \(\Theta(y)=\sum_{n\in\mathbb Z}e^{-\pi n^2 y}\), with constant term \(1\). Gaussian Poisson gives \(\Theta(y)=y^{-1/2}\Theta(1/y)\). The Mellin formula for the nonconstant terms on \(\Re s>1\), split at one, gives
\[
\begin{aligned}
 {\cal L}(s,\mathbf1)&=\frac1{s-1}-\frac1s\\
 &\quad+\frac12\int_1^\infty(\Theta(y)-1)
       \bigl(y^{s/2}+y^{(1-s)/2}\bigr)\,\frac{dy}{y}.
\end{aligned}\tag{E12}
\]
Indeed the elementary integrals of \(y^{-1/2}-1\) on \((0,1)\) give the first line. The second line is entire by exponential decay. This proves the symmetric conductor-one equation, the simple completed poles at \(0,1\), and the regularity of \(\zeta\) away from \(1\) after division by its gamma factor. For either parity, at the two arguments of an open-strip reflection the gamma arguments have positive real part. These factors are finite and nonzero. The conductor factors and \(\epsilon_\psi\) are nonzero as well. This proves the zero transfer. [Source use of the completed functional equation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L35) · [Kedlaya, theta derivation and primitive Gauss sums](https://kskedlaya.org/18.785/funceq2.pdf)

## E.7 Nonvanishing on the classical boundary

**Lemma E.7.** Each Dirichlet \(L\)-function is nonzero at every regular point of \(\Re s\ge1\). In particular, \(D_\chi(1)\) in (A1) exists for a nonprincipal character.

**Proof.** Absolute convergence of the logarithm of the Euler product proves nonvanishing for \(\Re s>1\). Take real \(q>1\) and \(t\in\mathbb R\). The logarithm of the following product of absolute values is nonnegative.
\[
 \zeta(q)^3\,|L(q+it,\chi)|^4\,|L(q+2it,\chi^2)|\ge1 . \tag{E13}
\]
Indeed a term belonging to \(p^j\) for \(p\) prime to the modulus has numerator \(3+4\cos v+\cos(2v)=2(1+\cos v)^2\ge0\), with phase \(\chi(p)^jp^{-ijt}=e^{iv}\), and denominator \(jp^{jq}>0\). For \(p\) dividing the modulus only the positive zeta term remains. If \(t\ne0\), the last \(L\)-value is bounded as \(q\downarrow1\), by E.6 and the finite-factor relation. A zero of \(L(1+it,\chi)\) of order at least one would force the product to be \(O((q-1)^{4-3})\), contradicting (E13). The same argument works at \(t=0\) for nonreal \(\chi\), since \(\chi^2\) is then nonprincipal and has no pole at one.

It remains to treat real nonprincipal \(\chi\) at \(s=1\). A zero there would make \(H(s)=\zeta(s)L(s,\chi)\) entire by E.6. In \(\Re s>1\), \(H(s)=\sum a_n n^{-s}\) with \(a_n=\sum_{d\mid n}\chi(d)\). The coefficients are multiplicative and
\[
 a_{p^j}=\sum_{h=0}^j\chi(p)^h,\qquad
 a_n\ge0,\qquad a_{m^2}\ge1 . \tag{E14}
\]
Indeed \(\chi(p)\) is \(0,1\) or \(-1\). The alternating geometric sum at even exponent equals one. The termwise derivatives at \(2\) are valid since \(a_n\le\sum_{d\mid n}1\) and its Dirichlet series \(\zeta(q)^2\) converges for \(q>1\), leaving room to absorb each fixed power of \(\log n\). Evaluate the Taylor series of the supposed entire \(H\) at \(2-3/2=1/2\). Nonnegative terms permit exchange of sums.
\[
 H(1/2)=\sum_{j\ge0}\frac{(3/2)^j}{j!}
            \sum_{n\ge1}a_n n^{-2}(\log n)^j
       =\sum_{n\ge1}a_n n^{-1/2}.
 \tag{E15}
\]
The last sum dominates \(\sum_{m\ge1}1/m\) from its squares, a contradiction. The remaining case at one is a principal pole. The release’s family wrapper also invokes Mathlib’s nonzero **totalized value** for conductor-one zeta at one. The public meromorphic statement (A13) expressly omits that pair, so its deduction uses only regular values. [Exact classical input called by the formal family lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/CharFamilyLFunctionNeZeroOfOneLeRe.lean#L9) · [Boundary case in the released proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13) · [Exception in the exported statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L6)

## E.8 The endpoint declarations and their inputs

**Lemma E.8.** Changing conductor introduces no zero in \(\Re s>0\). The reflected modulus-one argument excludes every remaining nontrivial zeta zero off the line.

**Proof.** For \(\chi\) induced from \(\psi\), comparison at each prime in the absolutely convergent Euler products gives (A14). It extends as a meromorphic identity. For \(p\mid N,\ p\nmid f\) we have \(|\psi(p)p^{-s}|=p^{-\Re s}<1\), which proves both directions of the zero transfer at ordinary points with positive real part. In the open strip apply the primitive reflection of E.6. The new real part is \(1-\Re s\) and the inverse of a primitive character is primitive, since inverting preserves the units on which the character is trivial and hence its conductor. Thus (A13) rules out all points left of the midline in that strip.

For zeta, the Laurent expansion (E12) at zero has residue \(-1\). Since \(\Gamma(s/2)\sim 2/s\) and \(\pi^{-s/2}\to1\), division gives \(\zeta(0)=-1/2\). To see (A16), rearrange \({\cal L}(1-t,\mathbf1)={\cal L}(t,\mathbf1)\) as
\[
 \zeta(1-t)=\pi^{1/2-t}
      \frac{\Gamma(t/2)}{\Gamma((1-t)/2)}\zeta(t).
 \tag{E16}
\]
The reflection formula gives \(1/\Gamma((1-t)/2)=\Gamma((1+t)/2)\cos(\pi t/2)/\pi\). The duplication identity gives \(\Gamma(t/2)\Gamma((1+t)/2)=2^{1-t}\sqrt\pi\,\Gamma(t)\). These are meromorphic identities and yield (A16) also at the zeros of the cosine by continuation. In \(\Re t>1/2,\ t\ne1\), (A13) and the gamma nonvanishing leave only \(t=3,5,\ldots\) as possible zeros. Their corresponding \(s=1-t=-2,-4,\ldots\) are exactly the public exceptions. Linearity of \(s\mapsto1-s\) gives the strict right half-plane for any remaining hypothetical left-hand zero. [Induction to a larger modulus](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/Imprimitive.lean#L5) · [Transfer to the open strip](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L59) · [Zeta functional equation and exceptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5)

The five formal declarations give the two zeta statements the same proof term. The half-plane term is \(\mathrm{allChi}\), the unrestricted Dirichlet strip term is the corresponding component of \(\mathrm{claimAll}\), and the primitive strip term is \(\mathrm{critAll}\). These names specify which release exports are being interpreted. The shorter classical deductions above explain the implications between their statements. [Definitions of all five exports](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4) · [Statements being exported](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3)

**Inputs at the boundary of this appendix.** Equation (A3) for the actual arithmetic family, its exponent and width are the conclusions imported from Chapter 3. The identity of the arithmetic sum with the analytic family and the membership of the target are given by the pinned cyclic-level definitions. The classical analytic proof here uses dominated convergence and differentiation, Fubini–Tonelli, holomorphic factorization and the identity theorem, Cauchy’s formula, the Gaussian Fourier integral and Poisson summation for Schwartz functions, and the standard identities and zero-free property of the gamma function. The ordinary theory of Dirichlet characters supplies primitive induction and the surjective reduction of unit groups at a divisor. The finite Gauss sum, theta continuation, boundary nonvanishing, two-window-tail bounds, pole isolation, and final exponent comparison are derived above. This appendix supplies a human deduction relative to those stated results. The pinned release and independent checks supply the separate formal verification record. [Arithmetic-to-analytic interface](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L41) · [Formal analytic hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauZeroFreeCriterion.lean#L15) · [Independent replay and statement comparisons](https://math.mit.edu/~drew/grh/)
