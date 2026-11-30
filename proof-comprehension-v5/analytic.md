# 4. From a bound on prime powers to a zero-free half-plane

Fix a primitive target character \(\psi\). Chapter 3 supplied arbitrarily late intervals on which the same real sum \(G_\Lambda\) has a pointwise upper bound. To see what that says about a complex zero, we shall measure derivatives of one transform in two ways. The window chooses an integer order \(k\). An isolated pole gives the required growth at **every sufficiently large** order, hence also at that \(k\). The crucial estimates concern a signed combination of two derivatives. An upper bound for the prime sum suffices to control that combination. [Released window criterion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean#L11) · [Derivative comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L40)

## 4.1 The fixed sum and its singularities

**Definition 4.1 (centered prime-power sum).** Write \(\Lambda_{\rm vM}(p^j)=\log p\) for \(j\ge1\) and put \(\Lambda_{\rm vM}(n)=0\) elsewhere. For \(x\ge1\) set \(P_\chi(x)=\sum_{n\le x}\Lambda_{\rm vM}(n)\chi(n)(x/n-1)\). Here \(\mathbf1\) denotes the primitive principal character of conductor one. With \(D_\chi=L'(\,\cdot\,,\chi)/L(\,\cdot\,,\chi)\) and Euler’s constant \(\gamma_E\), define

\[
\begin{aligned}
 G_{\mathbf1}(x)&=P_{\mathbf1}(x)-x\log x+(1+\gamma_E)x,\\
 G_\chi(x)&=P_\chi(x)+xD_\chi(1)\qquad(\chi\ne\mathbf1).
\end{aligned}\tag{A1}
\]

The family \(F\) consists of the primitive representatives of powers of \(\psi\). If \(o\) is the order of \(\psi\), the cyclic-level definition takes weight \(1\) for the conductor-one character and weight \((3o+1)^{-1}\) for each other retained character. Indeed, the general weight has an exceptional-character branch, and the subgroup construction sets its exceptional character to the empty option. Consequently, at every \(x\),

\[
G_F(x)=G_\Lambda(x)=G_{\mathbf1}(x)
   +\frac{1}{3o+1}\sum_{\chi\in F,\;\chi\ne\mathbf1}\Re G_\chi(x).
\tag{A2}
\]

For a nonprincipal quadratic target the second term is \(G_\psi(x)/7\). At \(x=4\), the conductor-one ramp equals \(\log 2+\frac13\log 3\). The prime power \(4\) has just entered and has coefficient zero. Neither the finite character set nor the weights vary with the host field of Chapter 2. [Level weights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L36) · [Cyclic subgroup and target membership](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105) · [Equality at all scales](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L41)

**Theorem 4.2 (one-sided window criterion).** More generally, let \(F\) be a finite indexed family of characters of positive moduli, with positive real weights \(a_\chi\). Each entry is nonprincipal or has modulus one. Define \(G_F=\sum_{\chi\in F}a_\chi\Re G_\chi\), using (A1). Fix \(0<\theta<1\), \(\delta>0\) and \(C\in\mathbb R\). If

\[
 \forall Y_0\ge1\quad\exists Y\ge Y_0\quad
 \forall y\in[Y,Y^{1+\delta}],\quad G_F(y)\le C y^\theta ,
 \tag{A3}
\]

then each member has no zero with \(\Re s>\theta\), at every point where the classical \(L\)-function is regular. The parameter \(\delta\) is a fixed window width. The arithmetic application has \(\delta=1/2\). [Formal statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean#L11) · [Separation of the strip and its right boundary](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13)

**Proof.** The first step replaces (A3) by an integral hypothesis. For every \(\eta>0\) there are arbitrarily large \(Y\) and a nonnegative majorant \(R\ge G_F\) on the interval such that the weighted integrand is integrable and

\[
   \int_Y^{Y^{1+\delta}} R(y)y^{-\theta}\,\frac{dy}{y}
       \le Y^\eta . \tag{A4}
\]

Indeed, \(R(y)=|C|y^\theta\) has integral \(|C|\delta\log Y\). Thus the theorem still holds if one assumes (A4) directly with its stated quantifiers. The endpoint values alone leave the integral undetermined. An interior positive peak may have arbitrarily large weighted area. Appendix E.3 gives an example even with the permitted global growth. [Pointwise-to-integral conversion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean#L27)

{{figure:exponent-room.svg}}

Take the Mellin transform \(\mathcal MH(s)=\int_1^\infty H(x)x^{-s-1}\,dx\). The ramp has the elementary integral, for \(\Re s>1\),

\[
 \int_n^\infty(x/n-1)x^{-s-1}\,dx
 =n^{-s}\left(\frac1{s-1}-\frac1s\right)
 =\frac{n^{-s}}{s(s-1)}. \tag{A5}
\]

Summation and the logarithmic derivative of the Euler product give the following identities on that half-plane.

\[
\begin{aligned}
 \mathcal MG_\chi(s)&=-\frac{D_\chi(s)}{s(s-1)}
                       +\frac{D_\chi(1)}{s-1} &&(\chi\ne\mathbf1),\\
 \mathcal MG_{\mathbf1}(s)&=-\frac{\zeta'(s)/\zeta(s)}{s(s-1)}
             -\frac{1}{(s-1)^2}+\frac{1+\gamma_E}{s-1}.
\end{aligned}\tag{A6}
\]

Both expressions extend regularly across \(s=1\). The nonprincipal correction cancels the simple principal part. For the principal term, the logarithmic derivative is \(-1/(s-1)+\gamma_E+O(s-1)\), so both orders in its principal part cancel. Appendix E.1 proves the convergence, growth and cancellation estimates. [Nonprincipal Mellin formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L116) · [Conductor-one Mellin formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiModOne.lean#L115)

Let \(\Phi=\mathcal MG_F\) denote the continued transform. Write \(m_\chi(\rho)\) for the order of the zero at \(\rho\), with value zero at a regular nonzero value. Since \(\overline{G_\chi(x)}=G_{\bar\chi}(x)\) for real \(x\), the transform of \(\Re G_\chi\) is the half-sum of the two continued transforms. At an interior zero of any retained character, or of its inverse, this gives

\[
 \begin{aligned}
 S_\rho&=\frac12\sum_{\chi\in F}a_\chi
     \bigl(m_\chi(\rho)+m_{\bar\chi}(\rho)\bigr)>0,\\
 c_\rho&=\operatorname{Res}_{s=\rho}\Phi(s)
       =\frac{-S_\rho}{\rho(\rho-1)}.
 \end{aligned}\tag{A7}
\]

Indeed, \(L(s,\chi)=(s-\rho)^mh(s)\), \(h(\rho)\ne0\), gives \(D_\chi(s)=m/(s-\rho)+h'(s)/h(s)\). All multiplicities enter with the same phase. Thus every selected zero gives a simple pole with nonzero residue, even if its multiplicity exceeds one. At a real pole \(0<\rho<1\), its residue is positive. This is the sign used below. [Half-sum for the conjugate family](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L248) · [Noncancellation and the real-pole sign](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L335)

## 4.2 The order chosen by a window

Put \(g(u)=G_F(e^u)\) for \(u\ge0\). The elementary estimate \(|g(u)|\le C_0e^{2u}\) permits differentiation under its Laplace integral for \(\Re s>2\). At a fixed \(\sigma>2\), define

\[
\begin{aligned}
 w_k(u)&=u^k e^{-\sigma u}/k!,\\
 A_k(\sigma+it)&=(-1)^k\Phi^{(k)}(\sigma+it)/k!
    =\int_0^\infty g(u)w_k(u)e^{-itu}\,du .
\end{aligned}\tag{A8}
\]

The triangle inequality and the real signed integral at \(\sigma\) give

\[
 \lvert A_k(\sigma+it)\rvert+\Re A_k(\sigma)
   \le 2\int_0^\infty \max(g(u),0)w_k(u)\,du . \tag{A9}
\]

Thus a large negative value makes zero contribution to the upper bound. This is where it matters that both derivatives use the same order and that \(g\) is real. [Normalized derivatives](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauCoeff.lean#L10) · [One-sided integral inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindowIneq.lean#L27)

Write \(U=\log Y\), \(V=(1+\delta)U\), and let \(\ell=2+6/\delta\). Choose \(\sigma=\ell(1+\delta)(2+\ell)\) and \(k=\lceil(1+\delta/2)\sigma U\rceil\). Then \(k\ge U\) for \(U\ge1\). On the window, \(w_k(u)\le(\sigma-\theta)^{-k}e^{-\theta u}\), by the exponential series. Off the window use the coarse growth estimate in place of (A4). With \(a=\sigma-2>\ell\), integrating the two exponential majorants gives

\[
 \int_{(0,\infty)\setminus[U,V]} \frac{u^ke^{-au}}{k!}\,du
 \le \frac{e^{\ell U}}{(a+\ell)^{k+1}}
       +\frac{e^{-\ell V}}{(a-\ell)^{k+1}}. \tag{A10}
\]

Appendix E.4 proves that both terms are bounded by constants times \(\sigma^{-k}\), uniformly in \(U\). At the actual width \(1/2\), \(\sigma=336\). For \(U=1\) the order is \(420\) and the mode \(k/\sigma\) is \(1.25\), inside \([1,1.5]\). The estimate on the tails pays for the coarse exponential growth there. [Uniform tail estimate and choice of constants](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L80)

{{figure:moment-window.svg}}

Combining (A4), (A9) and (A10) yields a constant \(C_1\), independent of \(\eta,U,k,t\), with the following property. For every \(\eta>0\) and every \(U_0\) there exist \(U\ge U_0\) and an integer \(k\ge U\) such that, simultaneously for every real \(t\),

\[
 \lvert A_k(\sigma+it)\rvert+\Re A_k(\sigma)
 \le C_1 e^{\eta U}(\sigma-\theta)^{-k}. \tag{A11}
\]

In particular, a pole is free to determine the height \(t\) after the window has supplied the order. [Order of quantifiers in the uniform estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L40)

## 4.3 A pole supplies the opposite estimate

Assume a zero with \(\theta<\Re\rho<1\). By (A7) the set of poles in \(\Re s>0\) contains such a point. It is locally finite because each character and its inverse has isolated zeros and there are finitely many characters. All poles lie strictly left of \(\sigma\). Lemma E.5 proves the following separation. Either a real pole \(\beta\) is the unique nearest pole to \(\sigma\) at distance \(d=\sigma-\beta<\sigma-\theta\), or there is a center \(z=\sigma+it\) with a unique nearest pole \(\rho_*\) at distance \(d<\sigma-\theta\) and an open pole-free disk at \(\sigma\) of radius strictly larger than \(d\). In the real case set \(z=\sigma,\rho_*=\beta\). In both cases a radius \(r\) can be chosen strictly between \(d\) and the next obstruction, with \(r<\sigma-\theta\). [Real-center alternatives](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauDichotomy.lean#L24) · [Vertical perturbation and unique nearest pole](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauNearest.lean#L36)

Subtract the principal part at \(\rho_*\). Cauchy’s formula on the circle of radius \(r\) gives, with a constant independent of \(k\),

\[
 A_k(z)=\frac{c_{\rho_*}}{(z-\rho_*)^{k+1}}+O(r^{-k}). \tag{A12}
\]

In the displaced-center case \(|A_k(\sigma)|=O(r^{-k})\) on a second, pole-free disk. In the real case \(\Re A_k(\sigma)\) has positive leading coefficient \(c_\beta/d\) by (A7). The left side of (A11) therefore exceeds or equals \(b d^{-k}-B r^{-k}\) with fixed \(b>0,B\ge0\) at **every** \(k\). Multiplying by \(r^k\) and taking \(\eta=\tfrac12\log(r/d)>0\) would give \(b e^{2\eta k}\le B+C_1e^{\eta U}\) on arbitrarily late windows. Since \(k\ge U\), this fails for large \(U\). This excludes the strip zero. The Euler-product argument in Appendix E.7 gives classical nonvanishing at every regular point with \(\Re s\ge1\), completing Theorem 4.2. [Expansion at every derivative order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauPoleAsym.lean#L19) · [Two lower estimates at the selected order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83) · [Rate contradiction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauGrowthContra.lean#L10)

# 5. From the primitive half-plane to the five released theorems

**Theorem 5.1 (all characters in the right half-plane).** For a character \(\chi\) of any positive modulus \(N\),

\[
 \Re s>\tfrac12,\quad (\chi\ne\mathbf1\ \hbox{or}\ s\ne1)
       \quad\Longrightarrow\quad L(s,\chi)\ne0 . \tag{A13}
\]

Here \(\mathbf1\) is the principal character at the stated modulus. The disjunction retains the value at one for every nonprincipal character. [Public nonvanishing statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L6)

**Proof.** For a proposed primitive zero with \(1/2<\beta=\Re s<1\), take \(1/2<\theta<\beta\), then a positive admissible \(\varepsilon\) with \(1/2+9\varepsilon\le\theta\). Chapter 3 supplies (A3) with \(C=1\) and \(\delta=1/2\) for the fixed cyclic family containing the target. Theorem 4.2 excludes the zero. For instance, \(\beta=0.54,\theta=0.52\) and \(\varepsilon\le0.001\) leave \(1/2+9\varepsilon\le0.509\). The boundary and exterior are covered by Appendix E.7. For an arbitrary character induced by the primitive \(\psi\) of conductor \(f\mid N\), the Euler products, followed by meromorphic continuation, give

\[
 L(s,\chi)=L(s,\psi)
       \prod_{\substack{p\mid N\\p\nmid f}}(1-\psi(p)p^{-s}). \tag{A14}
\]

For \(\Re s>0\) the removed local factors are nonzero by \(|\psi(p)p^{-s}|\le p^{-\Re s}<1\). Thus a regular zero on the right descends to a primitive zero at that point. A nonprincipal \(\chi\) cannot descend to a principal \(\psi\), since inducing the latter gives the principal character at level \(N\). This proves (A13). At \(s=0\) the strict norm inequality is lost. Inducing from modulus one to a prime modulus introduces \(1-p^{-s}\), which vanishes at zero. [Choice of exponent at the level](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L68) · [Change of level and the pole exception](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/Imprimitive.lean#L5)

**Theorem 5.2 (zeros in the open strip).** For every Dirichlet character, a zero with \(0<\Re s<1\) lies on the critical line.

**Proof.** For a zero on the left half of this strip, (A14) first gives a zero of the primitive inducer \(\psi\). Write \(a=0\) for even \(\psi\), \(a=1\) for odd \(\psi\). In the symmetric normalization the functional equation is

\[
\begin{aligned}
 {\cal L}(s,\psi)&=(f/\pi)^{(s+a)/2}\Gamma((s+a)/2)L(s,\psi),\\
 {\cal L}(s,\psi)&=\epsilon_\psi {\cal L}(1-s,\bar\psi),
       \qquad |\epsilon_\psi|=1 .
\end{aligned}\tag{A15}
\]

Both gamma arguments have positive real part and the exponential conductor factors never vanish. The inverse character is primitive. Hence \(1-s\) is a zero of that inverse, contradicting (A13). The right half of the strip is already excluded there. Appendix E.6 derives (A15) from Poisson summation with the conductor and parity factors. [Gamma factors, primitive reflection and strip conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L35) · [Kedlaya, derivation for the two parities](https://kskedlaya.org/18.785/funceq2.pdf)

For the quartic character modulo five with \(\psi(2)=i\), induce to modulus \(35\). Since \(\psi(7)=i\), at \(s=1/4+2i\) the extra factor has norm at least \(1-7^{-1/4}>0\). A hypothetical zero descends at the same point and reflects to a zero at \(3/4-2i\) of \(\bar\psi\). Conjugating once more would give \(3/4+2i\) for the original primitive character. These are two different operations on the character and on the ordinate. [Reflected character and point](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L42)

{{figure:reflected-zero.svg}}

**Corollary 5.3 (the zeta targets).** Every zeta zero other than the negative even integers, with \(s=1\) excluded in the public formulation, has real part \(1/2\).

**Proof.** At modulus one (A13) gives the right half-plane. For a hypothetical remaining zero with \(\Re s<1/2\), \(t=1-s\) satisfies \(\Re t>1/2\). Also \(t\ne1\) because \(\zeta(0)=-1/2\). The zeta functional equation becomes

\[
 \zeta(1-t)=2(2\pi)^{-t}\Gamma(t)\cos(\pi t/2)\zeta(t). \tag{A16}
\]

All factors except the cosine are nonzero. If the cosine vanished, \(t\) would be an odd integer. Since \(\Re t>1/2\) and \(t\ne1\), \(t=3,5,\ldots\), giving precisely an excluded negative even \(s\). This proves the result also outside the open strip. Appendix E.8 derives (A16), the origin value and the exception list from the completed equation. [Formal cosine-factor argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5) · [Explicit zeta target](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3)

{{figure:05-five-conclusions-2.svg}}

The archive exports (A13), Theorem 5.2 for an arbitrary character, and its specialization to primitive characters. The two remaining exports are the Mathlib proposition \(\mathrm{RiemannHypothesis}\) and the explicit zeta proposition of Corollary 5.3. Both use the proof term \(\mathrm{rhOfAll}\). All three character statements concern Dirichlet characters over \(\mathbb Q\). [Five public declarations and their proof terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4) · [Sutherland’s independent statement and kernel checks](https://math.mit.edu/~drew/grh/)
