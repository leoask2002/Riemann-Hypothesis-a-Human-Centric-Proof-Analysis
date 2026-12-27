# Moments, signs and the nearest pole

The two numbered entries on each card are the selected historical comparisons. Each source link names a passage or result. The proof label refers to the local inference with its stated inputs. The Lean links identify a recorded dependency and any separate target anchors.

## A08 · Move to log scale and differentiate a Laplace transform

[Input 519470](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypUOfWindowHyp.lean#L29) · [Consumer 519483](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13) · [IteratedDerivLaplace, line 84](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/IteratedDerivLaplace.lean#L84) · [LandauCoeff, line 10](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauCoeff.lean#L10) · **derived from stated inputs**

**Role in the argument.** Write g(u)=G_F(eᵘ), u≥0. The Jacobian dy/y=du takes [Y,Y^(1+δ)] exactly to [U,(1+δ)U]. Each summand of the ramp has absolute value ≤y for y≥1 using Λ(n)≤n, giving |g(u)|≤C₀e^(2u) after the centered terms and finite sum. For Re s>2, dominated differentiation uses uʲe^(−hu) on any closed sub-half-plane Re s≥2+h. Hence A_k(s)=(−1)^kΦ⁽ᵏ⁾(s)/k! equals the integral of g(u)uᵏe^(−su)/k!. The same k works for both centers.

**1.** [Flajolet, Gourdon & Dumas, Mellin transforms and asymptotics (1995), introduction, (1), and harmonic-sum factorization](https://algo.inria.fr/flajolet/Publications/FlGoDu95.pdf) (1995). In harmonic sums from algorithm analysis, logarithmic coordinates link Mellin to Laplace and Fourier transforms. The transform converts scale-dependent sums into a product amenable to asymptotic analysis.

**2.** [Thorner & Zaman, Least prime ideal in Chebotarev (2017), Lemma 2.2](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf) (2017). Differentiating −L′/L of a Hecke character gives prime-ideal weights (log Norm)^k and a zero-side expansion for the same derivative. Here differentiation acts after the ramp and centering.

**Scope.** Mellin-to-Laplace reparametrization and high derivatives recast an arithmetic observable as a log-weighted sum. The effect of the ramp and the chosen physical window is additional.

## A09 · Aim the peak of a high moment at the middle of the window

[Input 519478](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L40) · [Consumer 519480](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83) · [landauTails, line 80](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L80) · **derived from stated inputs**

**Role in the argument.** Fix δ>0 before U. Choose ℓ=2+6/δ, M=ℓ(1+δ), σ=M(ℓ+2), K=(1+δ/2)σ and k=⌈KU⌉ for U≥1. The weight w=uᵏe^(−σu)/k! peaks at u=k/σ, within 1/σ of the target center. Also k≥U. For any θ<σ, the exponential series gives w≤(σ−θ)^(−k)e^(−θu). This produces the interior estimate using the chosen U. tail estimates determine how large the fixed σ needs to be.

**1.** [Draganov & Ivanov, Weighted approximations by Gamma and Post–Widder operators (2005), §1, definition of the Post–Widder operator](https://www.fmi.uni-sofia.bg/sites/default/files/users/u847/gogpw.pdf) (2005). Draganov and Ivanov use the gamma-shaped Post–Widder kernels for approximation and characterize weighted Lp approximation errors. Their scale and normalization target a specified evaluation point.

**2.** [Belomestny, Mai & Schoenmakers, Generalized Post–Widder inversion, Propositions 2.2–2.3 and §3](https://www.wias-berlin.de/people/schoenma/BelomestnyMaiSchoenmakers_16_05acc.pdf) ([2015-11-30](https://arxiv.org/abs/1511.09298v1)). Belomestny, Mai and Schoenmakers approximate a mixing density using high Laplace derivatives. Their kernel concentrates around the rescaled point 1, including observations on a complex curve.

**Scope.** Previous Laplace inversion methods tune gamma-shaped moment kernels to a prescribed location. Bounding both tails against this prime sum is a further estimate.

## A10 · Budget both tails separately from the favorable interval

[Input 519474](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L18) · [Consumer 519476](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L80) · [landauTails, line 19](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L19) · **derived from stated inputs**

**Role in the argument.** Put b₋=σ−2−ℓ, b₊=σ−2+ℓ, both positive. Tilt the exterior integrand by exp(ℓ(U−u)) to the left, exp(ℓ(u−(1+δ)U)) to the right. Integrate on the full positive half-line using ∫uᵏe^(−bu)du/k!=b^(−k−1). The resulting costs are e^(ℓU)/b₊^(k+1) and e^(−MU)/b₋^(k+1). To compare with σ^(−k), use log(σ/b)≤(σ−b)/b. For b₋ the exponent is ≤1 because (σ−b₋)/b₋=1/(M−1), K=M(M−1), k<KU+1. For b₊ it is ≤0 since (1+δ/2)(ℓ−2)=ℓ+1 and ℓb₊≤(ℓ+1)σ. Both terms together cost ≤(1/b₊+e/b₋)σ^(−k), uniform in U. This absorbs the e^(2u) growth.

**1.** [Révész, Oscillation of the remainder term in Beurling’s PNT, §4, especially (33)–(37)](https://arxiv.org/abs/2202.01837) (2022-02). Révész splits a log-localized weighted prime-error integral into a central portion and two tails, controlling them despite crude estimates outside. The smoothing of generalized Beurling primes uses a Gaussian in log x.

**2.** [Galé, Martínez and Miana, proof of Theorem 2.1, pp. 165–166](https://www.impan.pl/shop/publication/transaction/download/product/90907#page=5) (2011). In Laplace inversion a gamma kernel concentrates at one. Lebesgue-point control in the center and separate treatment of each tail give convergence. The growth of the moments on the RH route requires its own bounds.

**Scope.** Révész actually splits a localized prime-error calculation into a favorable region and two tails and controls those outside contributions. The present kernel and its growth allowance differ.

## A11 · Use an upper bound even when negative excursions are huge

[Input 519452](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauCoeff.lean#L10) · [Consumer 519478](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L40) · [landauWindowIneq, line 27](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindowIneq.lean#L27) · **derived from stated inputs**

**Role in the argument.** With real g and w≥0, |∫gwe^(−itu)|+∫gw≤∫(|g|+g)w=2∫max(g,0)w. On the good interval g₊≤R. outside it g₊≤C₀e^(2u). Combining A08–A10 yields |A_k(σ+it)|+Re A_k(σ)≤C₁e^(ηU)/(σ−θ)^k simultaneously for every t, with C₁ independent of η,U,k,t. No absolute bound on g on the good interval is required.

**1.** [Mahatab & Mukhopadhyay, Measure-theoretic aspects of oscillations of error terms, §3.1, proof of Theorem 3, (11)](https://arxiv.org/abs/1512.03144) (2015-12). Mahatab and Mukhopadhyay split a shifted arithmetic error into positive and negative parts, compare their Mellin transforms on and off the real axis, and prove positive-measure excursions of prescribed sign.

**2.** [Bhowmik, Ramaré and Schlage-Puchta, Theorem 1.2, §§2–3](https://archive.numdam.org/articles/10.5802/jtnb.940/) (2016). For weighted Goldbach errors compare a nonreal Mellin singularity with the transform of the positive part and a real-axis bound. The conditional arithmetic estimate elsewhere in that paper cannot serve as an unconditional input here.

**Scope.** The precedent concerns a one-sided estimate. The specific moment bound here also needs the good interval and its tail bounds.

## A12 · Move the center to separate competing poles

[Input 519459](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauNearest.lean#L36) · [Consumer 519480](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83) · [LandauFinite, line 9](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauFinite.lean#L9) · **derived from stated inputs**

**Role in the argument.** Let E=σ−θ<σ. Let D be the smaller of E and the nearest pole distance at σ, taking D=E when that closed disk is empty. Every pole lies strictly left of σ. If some pole p has horizontal distance h=σ−Re p<D, a center σ+i Im p is distance h from p. Perturb its height by less than (D−h)/2 and (σ−D)/2. Only finitely many poles matter in the resulting compact positive-real-part disk. The difference of squared distances to two poles is affine in the height with nonzero slope if the ordinates differ. At equal ordinate unequal real parts strictly left of σ make equality impossible. Avoid the finitely many ties. The unique nearest pole then has distance d<D. Choose a radius between d and the lesser of D and the next pole distance.

**1.** [Bøgvad & Hägg (2017), A refinement for rational functions of Pólya’s method to construct Voronoi diagrams, pole cells and iterated derivatives](https://doi.org/10.1016/j.jmaa.2017.02.071) (2017). The asymptotics of derivatives inside a Voronoi cell single out its unique closest pole. The authors distinguish this regime from the equidistance locus between poles.

**2.** [Schlage-Puchta, Oscillations of the error term (2019 preprint), §2, exposed zero and Lemmas 1–2](https://arxiv.org/abs/1912.00853) (2019). Schlage-Puchta replaces the original zero by a more exposed zero when proving a prime-error oscillation. Residual competitors are managed by a power sum. The project needs a strict nearest-pole gap.

**Scope.** For high derivatives of a rational function, restricting evaluation to the interior of a pole’s Voronoi cell isolates that pole. The allowed line of centers and the real-axis exceptions are additional restrictions here.

## A13 · Subtract the nearest principal part and bound the analytic remainder

[Input 519461](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauPoleAsym.lean#L19) · [Consumer 519480](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83) · **derived from stated inputs**

**Role in the argument.** At a unique nearest simple pole ρ to z, subtract c/(s−ρ), fill in its removable singularity, and take any circle centered at z of radius e strictly between d=|z−ρ| and the next obstruction. Cauchy gives |A_k(z)−c/(z−ρ)^(k+1)|≤M/e^k. Here e denotes a radius. The source uses e=(d+r)/2 inside the available open disk of radius r. A pole-free disk at the real center yields the same order bound M′/e^k there. Constants are independent of k.

**1.** [Flajolet & Sedgewick, Analytic Combinatorics, Chapter IV, meromorphic asymptotics, Theorem IV.10, surjections](https://algo.inria.fr/flajolet/Publications/book.pdf) ([2009-01-15](https://www.cambridge.org/core/books/analytic-combinatorics/7E37474C43E9B95C90BEDE082CF28708)). In counting surjections, the exponential generating function 1/(2−exp z) has its nearest pole at log 2. Subtracting that pole and taking a radius smaller than the next pole yields an exponentially smaller coefficient error.

**2.** [Wilf, generatingfunctionology, 2nd ed., §5.2, (5.2.9)–(5.2.10), pp. 176–177](https://www.ccs.neu.edu/home/vip/teach/DiscreteMathACC/html/Honors/Herbert_Wilf_generating_functionology.pdf#page=181) (1994). Subtract the pole at one in the generating function for permutations without short cycles. The remainder is entire, giving an exponentially small coefficient error. This example is distinct from the surjection example in the earlier record.

**Scope.** Subtracting the closest pole and estimating the analytic remainder by a larger contour gives exponential separation of Taylor coefficients in earlier meromorphic asymptotics.

## A14 · Handle a real pole and an off-axis pole separately

[Input 519454](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauDichotomy.lean#L24) · [Consumer 519480](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83) · [landauWindow, line 86](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L86) · **derived from stated inputs**

**Role in the argument.** If A12’s horizontal strict inequality fails, a pole with real part >θ forces the disk of radius E about σ to meet a pole. For one at nearest distance D, D=|σ−ρ|≥σ−Re ρ≥D. equality forces the unique point ρ=σ−D on the real axis and D<E. For that ρ the residue c is positive, and Re A_k(σ)≥(c/D)D^(−k)−M/e^k. In the displaced case use the reverse triangle inequality at z and Re A_k(σ)≥−|A_k(σ)| at the pole-free real center. Both branches produce one fixed height, and |A_k(z)|+Re A_k(σ)≥b d^(−k)−B/e^k for every k, with 0<d<e<E and b>0.

**1.** [McCurley, Explicit zero-free regions for Dirichlet L-functions (1984), Theorem 1](https://doi.org/10.1016/0022-314X%2884%2990089-1) (1984). McCurley’s family region restricts the possible exception to a simple real zero of a real character. The proof and resulting exceptional-zero allowance differ from the real-residue argument here.

**2.** [Mahatab & Mukhopadhyay, Measure-theoretic aspects of oscillations of error terms, §3, Assumptions 2 and Theorem 3](https://arxiv.org/abs/1512.03144) (2015-12). Mahatab and Mukhopadhyay compare the size at a nonreal boundary singularity with upper and lower real-axis limits before concluding signed oscillation for divisor-type remainders. Those hypotheses explain why a real-axis contribution must be tracked.

**Scope.** Earlier arithmetic oscillation arguments already distinguish singularities on the real axis from nonreal ones and treat real-axis limits separately. The sign of this ramp’s real residue and the auxiliary disk do not transfer automatically.

## A15 · Make both estimates concern the same order and compare rates

[Input 519480](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83) · [Consumer 519483](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13) · [LandauGrowthContra, line 9](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauGrowthContra.lean#L9) · **derived from stated inputs**

**Role in the argument.** Fix σ, the selected center, and radii d<e≤E=σ−θ. Set η=½ log(e/d)>0 before selecting U and k. For arbitrarily late U the upper bound holds for that k≥U at every height. the pole lower bound holds there for every k. Multiplication by e^k (radius e to the kth power) gives b exp(2ηU)≤b exp(2ηk)≤B+C₁exp(ηU), impossible as U→∞. Thus the interior pole cannot exist. Applying this at the retained index and joining the Re s≥1 branch yields the primitive conclusion.

**1.** [Bombieri & Lagarias, Complements to Li’s criterion (1999), Theorem 1, proof of (c) ⇒ (a)](https://websites.umich.edu/~lagarias/doc/bombieri.pdf) (1999). An off-line multiset element forces a subsequence of exponentially negative Li-type coefficients. A bound required at every order then applies to that very subsequence. Here it is the lower estimate that is available at every large order.

**2.** [Schlage-Puchta, Oscillations of the error term (2019 preprint), §2, two evaluations of U](https://arxiv.org/abs/1912.00853) (2019). In his prime-error argument Schlage-Puchta bounds one weighted integral U using the assumed window and evaluates the same U through zeros, choosing a parameter to extract a large contribution. The integral replaces the project’s normalized derivative.

**Scope.** Bombieri–Lagarias align an all-orders condition with the subsequence where an off-line point forces growth. The two estimates must meet at the same integer. The RH window chooses its order on the other side of the comparison.
