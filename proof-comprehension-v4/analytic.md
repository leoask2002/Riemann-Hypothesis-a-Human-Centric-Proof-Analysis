# 4. From a bound on prime powers to a zero-free half-plane

Suppose a primitive Dirichlet character \(\psi\) has a zero at \(\rho\), with \(1/2<\Re\rho<1\). A construction over varying number fields supplies an upper bound for a real function of a real variable. There are two apparent obstacles to using it. A real part can erase a complex signal, and an upper bound permits the function to take large negative values. The choice of character weights answers the first objection. Comparing two derivatives of the same transform answers the second. This chapter takes the arithmetic window estimate as input and derives its analytic consequence. [Released window criterion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean#L9) · [Arithmetic and analytic family identified](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L22)

**Definition A.1 (the observable).** Write \(\Lambda_{\mathrm{vM}}(n)=\log p\) for \(n=p^j\), \(j\ge1\), and set \(\Lambda_{\mathrm{vM}}(n)=0\) otherwise. For \(x\ge1\) and a retained primitive character \(\chi\), put \(P_\chi(x)=\sum_{n\le x}\Lambda_{\mathrm{vM}}(n)\chi(n)(x/n-1)\). The contribution of a given prime power begins at zero when \(x=n\) and increases linearly thereafter. At \(x=4\), for example, \(P_{\mathbf1}(4)=\log 2+(\log 3)/3\). The principal character used in this definition has conductor one. With \(\gamma\) denoting Euler’s constant, the centered functions are

\[
G_{\mathbf1}(x)=P_{\mathbf1}(x)-x\log x+(1+\gamma)x,\qquad
G_\chi(x)=P_\chi(x)+x\,\frac{L'(1,\chi)}{L(1,\chi)}
\quad(\chi\ne\mathbf1).
\tag{A1}
\]

The last quotient exists by the nonvanishing of a nonprincipal Dirichlet \(L\)-function at one. These linear terms affect the transform at precisely the place where a spurious pole would spoil the subsequent test. [Nonprincipal centering](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L110) · [Conductor-one centering](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiModOne.lean#L108)

If \(\psi\) has order \(o\), let \(F\) be the retained family of primitive representatives of its powers at the cyclic level \(\Lambda\) of Chapter 1. The function \(G_F(x)\) below equals \(G_\Lambda(x)\) in (1.3) for every \(x\). Its normalization is

\[
G_F(x)=G_{\mathbf1}(x)+\frac{1}{3o+1}
   \sum_{\substack{\chi\in F\\\chi\ne\mathbf1}}\Re G_\chi(x)
       =\sum_{\chi\in F}a_\chi\Re G_\chi(x).
\tag{A2}
\]

For a nontrivial quadratic character this reads \(G_{\mathbf1}+G_\psi/7\). For the trivial character the sum in (A2) is empty. The argument below uses positivity of all the weights and membership of \(\psi\) in \(F\). Their actual values matter for the identity with the expression bounded by arithmetic. In particular, the character family and its coefficients in (A2) stay fixed as \(x\) varies. [Equality of the two sums at every scale](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L35) · [Explicit cyclic weights and their character calculation](https://github.com/twinheterodox/three-simplifications-dirichlet-grh/blob/main/paper/three-simplifications-dirichlet-grh.tex#L199)

## What is known on a window

**Proposition A.2 (one-sided window criterion).** Fix a finite admissible character family with positive weights as above, \(0<\theta<1\), \(\delta>0\), and a real constant \(C\). Suppose

\[
\forall Y_0\ge1\quad \exists Y\ge Y_0\quad
\forall y\in[Y,Y^{1+\delta}],\qquad G_F(y)\le C y^\theta .
\tag{A3}
\]

Then no member of \(F\) has a zero with \(\Re s>\theta\), with the principal pole at one excluded from the nonvanishing assertion. The proof uses classical nonvanishing separately for \(\Re s\ge1\). Its window argument deals with \(\theta<\Re s<1\). [Pointwise criterion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean#L9) · [Treatment of the boundary](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13)

In the application \(\delta=1/2\). Suppose the proposed zero has real part \(0.54\). Take \(\theta=0.52\) and choose a positive admissible \(\varepsilon\le0.001\). The arithmetic exponent \(1/2+9\varepsilon\) is at most \(0.509\), so the estimate with that exponent implies (A3) with \(C=1\) beyond \(y=1\). An arbitrarily narrow gap above \(1/2\) works in the same order of choices. The supply of arithmetic data may depend on \(\varepsilon\), and its usable starting scale may be very large. Each requested later threshold must still yield an entire interval for the same \(G_F\). [Order of choices and absorption of the loss](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L59)

{{figure:exponent-room.svg}}

One sample on each interval would give no bound on a positive peak between samples. There is, however, an exact weaker hypothesis worth recording. For every \(\eta>0\) and arbitrarily large \(Y\), it is enough to have a nonnegative majorant \(R\ge G_F\) on the window satisfying

\[
\int_Y^{Y^{1+\delta}}R(y)y^{-\theta}\,\frac{dy}{y}\le Y^\eta .
\tag{A4}
\]

This limits the weighted area of positive peaks and allows narrow ones. From (A3) one can take \(R(y)=|C|y^\theta\). The integral is then \(|C|\delta\log Y\), eventually smaller than \(Y^\eta\). A large negative excursion has no cost in this conversion. We shall see exactly where the positive area is spent. [Passage from a pointwise bound to the integral hypothesis](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean#L24) · [Use of the integral hypothesis](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L36)

For an explicit check, put \(U=\log Y\), \(u_*=(1+\delta/2)U\), and take a smooth nonnegative bump on \([u_*-1,u_*+1]\) that equals one on its middle half. Multiply by \(e^{2(u_*-1)}\). For large \(U\) this function vanishes at both endpoints of the log window and stays below the allowed coarse envelope \(e^{2u}\) everywhere. Yet its integral against \(e^{-\theta u}\,du\) is bounded below by a constant times \(e^{(2-\theta)u_*}\). Thus sampling even both endpoints fails to recover (A4) for small \(\eta\). This example tests the logic of the estimate. It makes no assumption that such a bump is a prime sum. The role of the complete arithmetic window is precisely to control the interior contribution that these samples miss.

## How a zero survives smoothing and taking real parts

Let \(\mathcal{M}G(s)=\int_1^\infty G(x)x^{-s-1}\,dx\) on a right half-plane of absolute convergence. For \(\Re s>1\), integrate the two terms of the ramp separately:

\[
\int_n^\infty(x/n-1)x^{-s-1}\,dx
 =\frac{n^{-s}}{s-1}-\frac{n^{-s}}s
 =\frac{n^{-s}}{s(s-1)} .
\tag{A5}
\]

Absolute summability permits termwise integration. The logarithmic derivative of the Euler product gives \(\sum_n\Lambda_{\mathrm{vM}}(n)\chi(n)n^{-s}=-L'(s,\chi)/L(s,\chi)\). Thus (A5) turns the weighted arithmetic sum into a single meromorphic expression. Put \(D_\chi=L'/L\) and \(D_{\mathbf1}=\zeta'/\zeta\). The two correction terms in (A1) give

\[
\mathcal M G_\chi(s)=
   -\frac{D_\chi(s)}{s(s-1)}+\frac{D_\chi(1)}{s-1}\quad(\chi\ne\mathbf1),
\qquad
\mathcal M G_{\mathbf1}(s)=
   -\frac{D_{\mathbf1}(s)}{s(s-1)}
   -\frac{1}{(s-1)^2}+\frac{1+\gamma}{s-1}.
\tag{A6}
\]

For a nonprincipal character the two simple principal parts at one cancel. For the principal character use \(\zeta'/\zeta=-1/(s-1)+\gamma+O(s-1)\). The ramp transform alone has principal part \(1/(s-1)^2-(1+\gamma)/(s-1)\). Both terms disappear in (A6), explaining the otherwise rather specific coefficient in (A1). [Ramp and nonprincipal formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L110) · [Principal formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiModOne.lean#L108)

At an interior zero of order \(m\), write \(L(s,\chi)=(s-\rho)^m h(s)\) with \(h(\rho)\ne0\). Then \(D_\chi(s)=m/(s-\rho)+h'(s)/h(s)\). For complex \(s\), one must take the transform of the real-valued function in (A2) before interpreting its residue. Since \(\overline{G_\chi(x)}=G_{\bar\chi}(x)\) for real \(x\), the transform of \(\Re G_\chi\) is the half-sum of the transforms for \(\chi\) and its inverse \(\bar\chi\). Write \(m_\chi(\rho)=0\) when the L-value is nonzero. At any pole under consideration this gives

\[
c_\rho=\operatorname*{Res}_{s=\rho}\mathcal M G_F(s)
 =-\frac{\sum_{\chi\in F}a_\chi
       (m_\chi(\rho)+m_{\bar\chi}(\rho))/2}
            {\rho(\rho-1)} .
\tag{A7}
\]

A zero of the selected \(\psi\) contributes strictly positively to the numerator. Other zeros there increase its size. The common complex factor can change the phase, but cannot make the residue vanish. At a real zero \(\rho\in(0,1)\) the factor is positive as well. This last sign is needed in one branch of the proof. [Residue and positivity at a shared zero](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L336)

## The same derivative measured on and off the real axis

Set \(u=\log x\), \(g(u)=G_F(e^u)\), and \(\Phi(s)=\mathcal M G_F(s)\). The Mellin integral becomes a Laplace integral. In \(\Re s>2\), the coarse bound \(|g(u)|\le C_0e^{2u}\) permits differentiation under the integral at every fixed order. For \(\sigma>2\), real \(t\) and integer \(k\ge0\), write

\[
A_k(\sigma+it)=\frac{(-1)^k}{k!}\Phi^{(k)}(\sigma+it)
   =\int_0^\infty g(u)w_k(u)e^{-itu}\,du,\qquad
w_k(u)=\frac{u^k e^{-\sigma u}}{k!}.
\tag{A8}
\]

**Lemma A.3 (the signed moment).** The quantity controlled by the arithmetic input is
\[
|A_k(\sigma+it)|+\Re A_k(\sigma)
 \le \int_0^\infty(|g(u)|+g(u))w_k(u)\,du
 =2\int_0^\infty \max(g(u),0)w_k(u)\,du .
\tag{A9}
\]

Indeed the triangle inequality bounds the first term by the integral of \(|g|w_k\), and the second term is the signed integral of \(g w_k\). Bounding the first term alone would also charge the full size of every negative peak. Formula (A9) explains why even a deep negative excursion is compatible with the eventual contradiction. [Derivative formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauCoeff.lean#L8) · [Signed inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindowIneq.lean#L24)

Write \(U=\log Y\) and \(V=(1+\delta)U\). The mode of \(w_k\) lies at \(k/\sigma\). Choose \(\sigma\) depending only on the width and \(k=\lceil(1+\delta/2)\sigma U\rceil\). The worked case \(\delta=1/2\), \(U=1\) gives \(\sigma=336\) and \(k=420\), with mode \(1.25\). As \(U\) grows, the argument needs decay fast enough to pay for \(e^{2u}\) outside the window. Concentration of a normalized gamma kernel also appears in Post–Widder inversion, where high Laplace derivatives recover a density. That inversion theorem has its own input regularity and supplies no arithmetic estimate for \(G_F\). [Width-dependent choice of order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L75) · [Belomestny, Mai and Schoenmakers, Props. 2.2–2.3](https://www.wias-berlin.de/people/schoenma/BelomestnyMaiSchoenmakers_16_05acc.pdf)

{{figure:moment-window.svg}}

Inside the window, the exponential series gives \(w_k(u)\le e^{-\theta u}(\sigma-\theta)^{-k}\). Substitution \(y=e^u\) turns (A4) into exactly the integral needed in (A9), at cost \(2e^{\eta U}(\sigma-\theta)^{-k}\). Outside, let \(a=\sigma-2\) and choose \(0<\ell<a\). On the left tail insert the majorant \(e^{\ell(U-u)}\). On the right use \(e^{\ell(u-V)}\). Integrating each tilted density over the full positive axis bounds their combined mass, including the coarse growth, by

\[
 e^{\ell U}(a+\ell)^{-k-1}+e^{-\ell V}(a-\ell)^{-k-1}.
\tag{A10}
\]

The released choice \(\ell=2+6/\delta\), \(\sigma=\ell(1+\delta)(2+\ell)\) makes (A10) at most \(C_\delta\sigma^{-k}\). Hence for every \(\eta>0\) there are arbitrarily late \(U\) and corresponding integers \(k\ge U\) such that, uniformly in \(t\),

\[
|A_k(\sigma+it)|+\Re A_k(\sigma)
       \le C_1e^{\eta U}(\sigma-\theta)^{-k}.
\tag{A11}
\]

The window chooses these orders. A pole estimate restricted to an independently chosen subsequence of orders could miss every one of them. [Two exponential tilts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L75) · [Uniform upper estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L36)

## Why a pole defeats every sufficiently late window

Suppose an interior pole lies to the right of \(\theta\). A compact disk contained in the positive half-plane contains only finitely many poles. In the off-axis branch one can choose a center \(z=\sigma+it\) whose nearest pole \(\rho_*\) is unique, at distance \(d\), while the disk used for the real center \(\sigma\) is pole-free. Moving \(t\) slightly breaks equidistance ties among finitely many candidate sites. The selected pole can differ from the one used to start the argument. In the other branch a real pole is uniquely nearest the real center. In both cases there is room to choose an intermediate radius \(d<r\le\sigma-\theta\) with the required analyticity beyond radius \(r\) for the remainder. [Geometric dichotomy](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauDichotomy.lean#L21) · [Use of the separated disks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L77)

Subtract \(c_{\rho_*}/(s-\rho_*)\) from \(\Phi(s)\). Cauchy’s derivative estimate on the intermediate circle gives
\[
 A_k(z)=\frac{c_{\rho_*}}{(z-\rho_*)^{k+1}}+O(r^{-k}).
\tag{A12}
\]
Off axis the additional real-center term in (A9) is \(O(r^{-k})\). Taking the modulus of the first term in (A12) removes its rotating complex phase. In the real branch the denominator \(\sigma-\rho_*\) and the residue in (A7) are both positive, so the signed real-center term contributes to the lower bound. Consequently the left side of (A11) is at least \(b d^{-k}-B r^{-k}\) for some \(b>0\). This holds at every sufficiently large order, including the integer chosen from a particular good window. [Isolated-pole expansion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauPoleAsym.lean#L19) · [Both sign cases in the comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L109)

Multiply this lower bound and (A11) by \(r^k\). Since \(r\le\sigma-\theta\), the upper bound is at most \(C_1e^{\eta U}\), whereas the lower bound is \(b(r/d)^k-B\). Choose \(0<\eta<\log(r/d)\). With \(k\ge U\) the latter eventually exceeds the former. This contradiction proves Proposition A.2. Classical oscillation theorems of Kaczorowski and Pintz also extract sign changes in power intervals from Mellin singularities, with hypotheses at the real boundary. The present derivation obtains its real-axis information from the actual residues of the centered family. [Rate contradiction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauGrowthContra.lean#L9) · [Kaczorowski–Pintz, Theorem 1 and Corollary 1](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf)

# 5. From the primitive half-plane to the five released theorems

**Corollary A.4 (the right half-plane).** For any positive modulus \(N\), character \(\chi\bmod N\), and \(s\) with \(\Re s>1/2\),
\[
(\chi\ne\mathbf1\ \text{or}\ s\ne1)\quad\Longrightarrow\quad L(s,\chi)\ne0 .
\tag{A13}
\]
For a primitive \(\psi\), a zero in the open right half of the strip would give (A7) for the level generated by that \(\psi\). Choosing the exponent as in Proposition A.2 rules it out. The classical boundary result at and to the right of real part one completes the primitive case. Notice that (A13) includes nonprincipal characters at \(s=1\). It exempts precisely the pole of a principal character. [Reduction to each primitive character](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean#L26) · [Public half-plane statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L6)

For general \(\chi\), let \(\psi\) be its unique primitive inducer, with conductor \(f\mid N\). At the pairs covered by (A13) the change-of-level identity is
\[
 L(s,\chi)=L(s,\psi)
       \prod_{\substack{p\mid N\\p\nmid f}}
                 (1-\psi(p)p^{-s}) .
\tag{A14}
\]
Each extra factor is nonzero for \(\Re s>0\), since \(|\psi(p)p^{-s}|\le p^{-\Re s}<1\). Thus a primitive nonvanishing result lifts to the original modulus. Equally, a hypothetical zero descends to the primitive character at the same point. If \(\chi\ne\mathbf1\), its primitive inducer must also be nonprincipal, because inducing the principal character gives the principal character. This accounts for the disjunction in (A13) during descent. At \(\Re s=0\) the norm argument ceases to be strict. For example extending the modulus-one character to a prime modulus adds \(1-p^{-s}\), which vanishes at zero. [Finite Euler factors and the pole convention](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/Imprimitive.lean#L5) · [Conductor descent for a zero](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L20)

**Corollary A.5 (reflection in the open strip).** For \(0<\Re s<1\), every zero of every Dirichlet \(L(s,\chi)\) has \(\Re s=1/2\). To treat the left half, descend first to a primitive \(\psi\). Let \(a=0\) or \(1\) according as \(\psi(-1)=1\) or \(-1\). In the usual symmetric normalization, its completed function satisfies
\[
 {\cal L}(s,\psi)=
   (f/\pi)^{(s+a)/2}\Gamma((s+a)/2)L(s,\psi)
   =\varepsilon_\psi\,{\cal L}(1-s,\bar\psi),
 \qquad |\varepsilon_\psi|=1 .
\tag{A15}
\]
The completion factors are finite and nonzero at both arguments in this strip. The inverse character is again primitive, so a primitive zero at \(s\) yields a zero at \(1-s\) for the inverse. If \(\Re s<1/2\), this contradicts (A13). The right half is already covered by (A13), and a point on the line satisfies the conclusion immediately. [Primitive reflection with the gamma checks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L31) · [Classical derivation of the functional equation](https://kskedlaya.org/18.785/funceq2.pdf)

For a worked descent, take the quartic character modulo five with \(\psi(2)=i\) and induce it to modulus 35. The extra prime in (A14) is seven, and \(\psi(7)=i\). At \(s=1/4+2i\) the correction factor \(1-i7^{-s}\) has modulus at least \(1-7^{-1/4}>0\). A zero here would therefore give a primitive zero at \(1/4+2i\), followed by a zero of \(\bar\psi\) at \(3/4-2i\), where (A13) applies. The functional equation acts by a half-turn about \(1/2\). The familiar mirror point with the original imaginary part, \(3/4+2i\), also uses complex conjugation and belongs to the original primitive character. [Character and reflected point in the strip proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L37) · [McCurley, §2, use of the completed equation in zero counting](https://www.ams.org/mcom/1984-42-165/S0025-5718-1984-0726004-6/S0025-5718-1984-0726004-6.pdf)

{{figure:reflected-zero.svg}}

There is a small remaining point for the public zeta assertions. They quantify over complex zeros after excluding \(s=1\) and the negative even integers. A statement restricted to \(0<\Re s<1\) does not itself settle a putative zero farther to the left. Specialize (A13) to modulus one. For a putative nontrivial zeta zero with \(\Re s<1/2\), set \(t=1-s\). Since \(\zeta(0)=-1/2\), we have \(t\ne1\), and therefore \(\zeta(t)\ne0\). The functional equation now reads
\[
 \zeta(1-t)=2(2\pi)^{-t}\Gamma(t)\cos(\pi t/2)\zeta(t).
\tag{A16}
\]
Here \(\Re t>1/2\) keeps \(\Gamma(t)\) regular and nonzero. A vanishing cosine would make \(t\) an odd integer and \(s=1-t\) even. Zero is already ruled out, positive even integers lie outside the left half-plane, and the hypotheses excluded all negative even integers. The factor whose vanishing explains \(\zeta(-6)=0\) is visible directly by setting \(t=7\). [Zeta zero at the origin excluded and cosine factor checked](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5) · [Explicit statement with its exceptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3)

{{figure:05-five-conclusions-2.svg}}

The five public declarations can now be read from the operations each requires. The first Dirichlet assertion is (A13). The second says that every open-strip zero for an arbitrary character is on the line. The third gives the same conclusion with a primitivity hypothesis. Specializing to modulus one and applying (A16) supplies both the Mathlib proposition \(\mathrm{RiemannHypothesis}\) and the explicit zeta formulation. The archive assigns these two declarations the same proof term, \(\mathrm{rhOfAll}\). These character statements range over Dirichlet characters of every positive integer modulus. Extending the conclusion to all Hecke characters of arbitrary number fields would require additional input. [Five public proof terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L3) · [Five challenge statements and independent checking record](https://math.mit.edu/~drew/grh/)

