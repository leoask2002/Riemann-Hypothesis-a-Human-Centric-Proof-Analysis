# The compact quadratic-twist step for real and complex characters

The compact analytic criterion has a checked historical reconstruction, conditional on its eventual one-sided bound. Its preparatory estimate works for a fixed **complex** character times the varying Legendre symbol. The complex character enters the second moment only as arbitrary bounded coefficients. This is a checked composition and specialization of earlier methods. Jutila’s printed real-character result alone does not state the required fixed-complex-character conclusion. No corresponding original arithmetic or geometric junction is closed by this comparison. [Pinned mean-value and prime-choice proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L147-L206) · [Pinned consumer](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L24-L37)

## A mean value allowing fixed complex coefficients

Let \(g_j(t)=t^j e^{-\pi t^2}\), \(j\in\{0,1\}\), and let \(n_o\) be the odd part of \(n\). For \(|c(n)|\le 1\) put \(\Theta_{c,v}(u)=\sum_{n\ge1} c(n)(-v/n_o)g_j(nu)\), where the symbol is Jacobi, including value one for denominator one. Fix \(\eta>0\). For \(X\le T^2\) and \(u\ge T^{-1}>0\) one has

\[
\sum_{1\le v\le X}|\Theta_{c,v}(u)|^2
 \ll_\eta T^2u^{-1-2\eta}.
\]

Expand the square, absolutely for each \(u>0\). If \(n_o m_o\) is a square, there is \(k\in\{1,2\}\) for which \(knm\) is a square. Write \(kn=a b^2,\ m=a c_1^2\) with a common squarefree \(a\). Bound the inner \(v\)-sum by \(X\) and use \(g_j(t)\ll_\eta t^{-1/2-\eta}\). The resulting triple sum is at most a constant times \(\sum_{a,b,c_1}(abc_1)^{-1-2\eta}\), so the diagonal is \(O_\eta(Xu^{-1-2\eta})\).

Otherwise the \(v\)-sum is an incomplete sum of a nonprincipal Dirichlet character of odd modulus \(r=n_o m_o\). It is \(O(\sqrt r\log(2r))\). For a primitive character the bound follows by discrete Fourier inversion, modulus \(\sqrt r\) of the nonzero Gauss sums and the geometric sum bound by the inverse distance to an integer. For an imprimitive character induced at conductor \(f\mid r\), inclusion and exclusion on the primes dividing \(r\) but not \(f\) costs at most \(\tau(r/f)\le 2\sqrt{r/f}\), giving the same bound. Use \(r\le nm\), \(g_j(t)\ll_\eta t^{-3/2-\eta}\) and \(\log(2nm)\ll_\eta(nm)^{\eta/2}\). The off-diagonal is \(O_\eta(u^{-3-2\eta}\sum_{n,m}(nm)^{-1-\eta/2})\), which is within the claimed bound since \(u^{-2}\le T^2\). The phase of \(c(n)\overline{c(m)}\) plays no role. This is the diagonal/off-diagonal computation behind the real-character mean value, with the actual Gaussian weight and complex coefficients inserted. [Jutila, 1975, Theorem 2 and equation (6), pp. 192–193](https://doi.org/10.4064/aa-27-1-191-198) · [Pólya, 1918, pp. 21–29](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1918/PPN252457811_1918.pdf)

For \(I_{c,v}=\int_{1/T}^\infty|\Theta_{c,v}(u)|\,du/\sqrt u\), Cauchy–Schwarz in \(v\) and the bound just proved show

\[
\sum_{v\le X} I_{c,v}\ll_\eta T^2\int_{1/T}^\infty u^{-1-\eta}\,du
\ll_\eta T^{2+\eta}.
\]

Fix a character \(\xi\) of modulus \(N\) and let \(\psi\) be its primitive inducing character, of conductor \(f\). For a prime \(d\equiv7\pmod8\) with \(d\nmid N\), the character \(\chi=\psi(\cdot/d)\) is primitive of conductor \(q=fd\) by the Chinese remainder theorem and has oddness opposite to \(\psi\). Reciprocity gives \((n/d)=(-d/n_o)\), including the missing power of \(2\) since \((2/d)=1\). Both \(\Theta_\chi\) and \(\Theta_{\mu\chi}\) therefore occur in the mean value by taking \(c=\psi\) or \(c=\mu\psi\), where \(\Theta_b(u)=\sum_{n\ge1}b(n)g_j(nu)\) for the parity \(j\) of \(\chi\).

## A zero forces a large tail integral

Let \(G_j(s)=\tfrac12\pi^{-(s+j)/2}\Gamma((s+j)/2)\). Poisson summation in residue classes modulo \(q\), the primitive Gauss sum relation and parity give

\[
\Theta_\chi(u)=\frac{\epsilon_\chi}{\sqrt q\,u}\Theta_{\bar\chi}(1/(qu)),
\qquad |\epsilon_\chi|=1.
\]

Indeed the Fourier transform of \(x^j e^{-\pi x^2}\) is \((-i)^j y^j e^{-\pi y^2}\) for \(j=0,1\). The residue-class calculation multiplies the scaled transform by \(\tau(\chi)\bar\chi(m)\), with \(|\tau(\chi)|=\sqrt q\). Positive and negative terms are equal for the chosen parity. The Mellin transform is \(G_j(s)L(s,\chi)\) by termwise integration initially on \(\Re s>1\) and by continuation, using the theta identity at zero. [Tate, 1950 dissertation and 1967 printing, global zeta-integral continuation and Poisson summation, §§4.2–4.4](https://sites.math.rutgers.edu/~alexk/2023S572/Tate1950.pdf)

Suppose \(q\le T^2\) and \(I_{\chi}+I_{\mu\chi}\le T^{2\eta}\), where the tail uses the corresponding two theta series and lower cutoff \(1/T\). For \(\Re s=1/2\) the complementary integral for \(\Theta_\chi\) has modulus at most \(I_\chi\): inversion changes the lower bound to \(T/q\ge1/T\), the conductor factor has modulus one, and conjugation preserves the norm of this theta series. Put \(B(s)=\int_{1/T}^{\infty}\Theta_{\mu\chi}(u)u^{s-1}\,du\) and \(F(s)=G_j(s)^2-G_j(s)L(s,\chi)B(s)\). On \(\Re s=1/2\), the full first Mellin integral is bounded by \(2I_\chi\) and \(B\) by \(I_{\mu\chi}\), hence \(|F|\ll_\eta T^{4\eta}\). On \(\Re s=2\), multiply the absolutely convergent Dirichlet series for \(L\) and \(\sum\mu(n)\chi(n)n^{-s}=1/L\). The remaining integral is over \((0,1/T)\). For \(u\le1\), the absolute Gaussian sum is \(O(1/u)\), by comparison of the mesh sum with the integral and total variation of \(g_j\). Thus \(|F|\ll T^{-1}\) there. The full Mellin factor on the right is bounded independently of \(q\) by absolute convergence of \(L(s,\chi)\) and the gamma-integral bound.

For fixed \(q,T\) the full theta transform and the truncated one are bounded on the closed strip \(1/2\le\Re s\le2\) by their absolutely integrable majorants. The latter bounds may depend on the fixed \(q,T\) and suffice for the three-lines step. To see that step, divide by the holomorphic exponential of the affine interpolant of the logarithms of the two boundary bounds. Multiply by \(e^{\delta(s-1/2)^2}\), apply the maximum principle on finite rectangles, let their heights tend to infinity, then let \(\delta\downarrow0\). The modulus of \(F\) at \(\sigma\ge1/2+9\eta\) is thus \(O_\eta(T^{-2\eta})\) when \(\sigma\le1\), since the interpolation weight of the right boundary is \((\sigma-1/2)/(3/2)\ge6\eta\). At a zero of \(L\) in the compact rectangle \(\sigma\in[1/2+9\eta,1]\), \(|\Im s|\le y\), it equals \(|G_j(s)|^2\), bounded away from zero. Consequently all such zeros force \(I_\chi+I_{\mu\chi}>T^{2\eta}\) for large \(T\). [Hadamard’s maximum-modulus convexity antecedent, 1896, p. 186](https://www.numdam.org/item/BSMF_1896__24__184_1.pdf)

Put \(T=\sqrt{fX}\). There are at most \(O_{\eta,f,y}(X^{1-\eta/2})\) offending primes \(d\le X\), by the two mean values and Markov's inequality. Euler factors removed in inducing from \(N\) to \(f\) cannot vanish in \(\Re s>0\). The Euler product excludes zeros in \(\Re s>1\). For a fixed \(\beta>1/2\), choose \(0<9\eta<\min(\beta-1/2,1/2)\). The finite union over \(\xi\bmod N\) of offending primes has summable reciprocals by dyadic decomposition. Every prescribed reduced residue class of primes has divergent sum of reciprocals, so one common prime remains. This gives the precise “one \(d\), all characters and all points of the bounded strip” quantifier. [Dirichlet, 1837, proof of the progression theorem and its reciprocal sums](https://arxiv.org/pdf/0808.1408v2)

## The resulting residue and one-sided criterion

Fix the modulus \(N\) and such a prime \(d\). Define \(\lambda(n)=\Lambda(n)1_{n\equiv1\ (N)}(1-(n/d))\), \(\phi=\varphi(N)\), and \(D(s)=\phi^{-1}\sum_{\xi}(\widetilde L'_{\xi(\cdot/d)}/\widetilde L_{\xi(\cdot/d)}-\widetilde L'_\xi/\widetilde L_\xi)(s)\). Here the sole principal untwisted pole is removed by multiplication by \(s-1\), as in the consumer's \(\widetilde L\). Character orthogonality and the Euler products give \(\sum\lambda(n)n^{-s}=D(s)+1/(\phi(s-1))\) for \(\Re s>1\). Put \(C(s)=D(s)-1/\phi\) and \(\kappa=C(1)\). It is real by conjugation and is regular by nonvanishing at 1. The ramp transform is exact, since at each \(n\) integration over \(u\ge\log n\) of \((1/n-e^{-u})e^{(1-s)u}\) gives \(n^{-s}/(s(s-1))\). Subtracting \(u/\phi+\kappa\) yields

\[
\Phi(s)=\frac{C(s)/s-\kappa}{s-1}.
\]

The pole at 1 is removable. At a zero \(\rho\) with \(\beta<\Re\rho\le1\), \(\rho\ne1\), the residue equals \((\sum_\xi \operatorname{ord}_\rho\widetilde L_\xi-\sum_\xi \operatorname{ord}_\rho\widetilde L_{\xi(\cdot/d)})/(\phi\rho(1-\rho))\). Choose the common prime with \(y=|\Im\rho|\). The twisted sum vanishes at the candidate and on the real interval \((\beta,1)\). Thus the candidate creates a nonzero pole, and every possible real pole to the right of \(\beta\) has nonnegative residue. [Exact pinned ramp and residue declaration](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean#L66-L111)

The hypothesized one-sided bound says \(e^{(\beta-1)u}-R(e^u)\ge0\) eventually, where \(R\) is this centered ramp. Truncate to its nonnegative tail, changing its transform by an entire function. Its Laplace transform is \(1/(s-\beta)-\Phi(s)\) up to that entire function. By the candidate pole its abscissa of convergence is at least \(\Re\rho\). A Laplace transform of a nonnegative integrand with finite abscissa has a real singularity at that abscissa. Indeed a holomorphic disk around that real point would allow Taylor expansion about a nearby real point on its right and evaluation slightly to its left. After alternating signs, the Taylor coefficients are integrals against nonnegative \(u^k\). Monotone convergence would then give convergence of the integral at the left point, a contradiction. At the real singularity here the meromorphic formula permits only a pole with negative residue, since the corresponding nonzero residue of \(\Phi\) is positive. The value on the real axis just to the right would tend to minus infinity, contrary to the nonnegative integral. This rules out the candidate while preserving the same \(d\), class and observable in the one-sided premise. [Landau, 1905, pp. 527–550, real singularity method](https://www.digizeitschriften.de/download/pdf/235181684_0061/log53.pdf) · [Suzuki, 2024, Theorem 8 and equations (4.1), (4.4), related one-sided use under a different real-zero hypothesis](https://arxiv.org/html/2411.07436v1)

The compact density and residue assumptions in C09 are thus discharged as a local composition, conditional only on the stated eventual prime-error bound and residue class. The pre-release sources document the ingredients and the older operations. The full fixed-character substitution and the residue calculation above supply the intervening deductions.
