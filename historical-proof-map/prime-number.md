# The prime number theorem through Hadamard’s 1896 proof

**Theorem.** Writing π(x) for the number of primes at most x, one has π(x) ∼ x/log x. Hadamard proves the equivalent assertion θ(x) = Σₚ≤ₓ log p ∼ x. His §§1–4 exclude zeros of ζ on the line Re s = 1. Sections 12–18 turn that fact into the asymptotic. His earlier factorization theorem (1893) enters the second part. The arithmetic-progression and quadratic-form extensions have separate hypotheses and lie outside this ordinary-primes case. [Hadamard, Sur la distribution des zéros de la fonction ζ(s) et ses conséquences arithmétiques (1896), pp. 199–220](https://www.numdam.org/article/BSMF_1896__24__199_1.pdf)

**Proof spine.** PN01 → PN02 gives boundary nonvanishing. PN03 and PN04 identify a smoothed prime-power count on a vertical integration line. PN05 controls the contour and PN06 evaluates the dominant contribution. PN07 and PN08 recover θ. De la Vallée Poussin gave an independent 1896 proof. Hadamard reports receiving it while correcting proofs, identifies their common zero-free intermediate result, and specifically distinguishes his own absolutely integrable kernel. This map follows Hadamard’s argument and counts the other 1896 paper as a contemporary comparison. [Hadamard, note on p. 220](https://www.numdam.org/article/BSMF_1896__24__199_1.pdf#page=23) · [De la Vallée Poussin, Recherches analytiques sur la théorie des nombres premiers, part I (1896)](https://books.google.com/books?id=7e0GAAAAYAAJ)

### PN01 · Read primes from the logarithm of the Euler product

For σ > 1, absolute convergence gives log|ζ(σ+it)| = Σₚ p^(−σ) cos(t log p) + O(1), where the omitted prime-power terms stay bounded as σ decreases to 1. At t = 0 the pole forces S = Σₚ p^(−σ) to grow like log(1/(σ−1)).

- [Explicit] Riemann takes Euler’s product into the complex plane, relates log ζ to a prime-power count and obtains meromorphic continuation with a simple pole at 1. Hadamard opens with this function and these facts. [Riemann, Über die Anzahl der Primzahlen unter einer gegebenen Grösse (1859), opening and inversion formula](https://www.claymath.org/collections/riemanns-1859-manuscript/)
- [Direct] Dirichlet expands logarithms of character Euler products and isolates first powers of primes to prove divergence in individual residue classes. [Dirichlet, Beweis des Satzes über Primzahlen in arithmetischen Progressionen (1837), eq. (7) and following discussion](https://sites.math.rutgers.edu/~sg1108/Dirichlet.pdf)

### PN02 · Force concentration at one frequency and a contradiction at twice that frequency

If ζ(1+it) vanished for t ≠ 0, the cosine average with weights p^(−σ)/S would tend to −1. A zero of multiplicity m would give limit −m, so the lower bound −1 already rules out m > 1. Almost all the weight must then lie near odd multiples of π in phase t log p. Doubling the phases makes their cosines close to +1. Hence log|ζ(σ+2it)| would tend to +∞ at a regular point. This is Hadamard’s §§2–4 argument.

- [Parallel] Dirichlet couples a nonreal character with its conjugate. Hypothetical zeros would overwhelm the principal factor’s pole, contradicting positivity of the aggregated logarithmic expansion. Hadamard couples frequencies within one ζ function. [Dirichlet, Beweis des Satzes (1837), argument immediately before eq. (7)](https://sites.math.rutgers.edu/~sg1108/Dirichlet.pdf)
- [Parallel] Chebyshev bounds the probability of a large deviation by splitting a nonnegative weighted sum into an exceptional set and its complement. Hadamard’s corresponding nonnegative deviation is 1 + cos(t log p). Frequency doubling is the additional step. [Chebyshev, Des valeurs moyennes (1867), pp. 177–180](https://www.numdam.org/item/JMPA_1867_2_12__177_0.pdf)

### PN03 · Smooth the cutoff before complex inversion

In §§12–13 Hadamard replaces the sharp kernel xˢ/s by xˢ/s^μ, μ > 1. Its inverse is zero for x < 1 and (log x)^(μ−1)/Γ(μ) for x > 1. Taking μ = 2 already suffices for the theorem.

- [Explicit] Cahen applies vertical inversion with the sharp cutoff to the prime-number problem. Hadamard names this as his starting point and identifies the stronger zero hypothesis in Cahen’s attempted deduction. [Cahen, Sur la fonction ζ(s) de Riemann (1894), §32 and fig. 11](https://www.numdam.org/article/ASENS_1894_3_11__75_0.pdf)
- [Direct] Riemann recovers his weighted count of prime powers by Fourier inversion in log x, expressed as a vertical integral involving log ζ(s)/s. The shared operation is inversion of the counting transform. [Riemann, Über die Anzahl der Primzahlen (1859), inversion of f(x)](https://web.williams.edu/Mathematics/sjmiller/public_html/1/addcomments/RiemannPaper_1859_EZeta.pdf)

### PN04 · Put log p at every prime power

The Dirichlet coefficient of −ζ′/ζ at pᵏ is log p. Substituting the series on Re s > 1 identifies the inverse transform with Ψμ(x) = Σₚᵏ<ₓ log p · (log(x/pᵏ))^(μ−1)/Γ(μ). This gives the same quantity an arithmetic and an analytic expression.

- [Explicit] Cahen integrates ζ′/ζ to obtain a prime-power sum, the unsmoothed antecedent Hadamard names in §13. [Cahen, Sur la fonction ζ(s) de Riemann (1894), §32](https://www.numdam.org/article/ASENS_1894_3_11__75_0.pdf)
- [Direct] Chebyshev aggregates the contributions of p, p², … with weight log p into ψ to bound prime counts using logarithms of factorials. His derivation is arithmetic. [Chebyshev, Mémoire sur les nombres premiers (1852), §§II–III](https://www.numdam.org/item/JMPA_1852_1_17__366_0.pdf)

### PN05 · Use the distribution of zeros to place a contour

Hadamard chooses horizontal sides at heights separated from zero ordinates. A logarithmic derivative expansion and bounds for the number of zeros control the horizontal integrals in §§14–15. For μ > 1, the zero weights |ρ|^(−μ) are summable over the nontrivial zeros with multiplicity.

- [Direct] Hadamard’s earlier work proves the product representation for Riemann’s completed function using growth of an entire function. Its logarithmic derivative is the source of the partial fractions used here. [Hadamard, Étude sur les propriétés des fonctions entières (1893), pp. 209–215](https://www.numdam.org/item/JMPA_1893_4_9__171_0.pdf)
- [Explicit] Von Mangoldt bounds the number of zeta zeros and justifies convergence in Riemann’s formula. Hadamard explicitly identifies von Mangoldt’s distribution estimates as an alternative to his own contour precautions on p. 215. [Von Mangoldt, Zu Riemanns Abhandlung (1895), pp. 255–305](https://doi.org/10.1515/crll.1895.114.255)

### PN06 · Separate the pole’s main term from a summable zero tail

The residue of −ζ′/ζ at s = 1 contributes x. For any ε > 0, remove finitely many zeros so the remaining sum of |ρ|^(−μ) is below ε. The finite set lies strictly left of 1 by PN02, so one can put the central contour strictly between it and the boundary. The remaining zero contributions are bounded in modulus by εx and the shifted contour contributes o(x). Thus Ψμ(x) ∼ x.

- [Explicit] Cahen’s rectangular contour already gives the residue x and a remainder integral. His attempted remainder estimate under a stronger zero assumption is precisely the point that Hadamard revisits. [Cahen, Sur la fonction ζ(s) de Riemann (1894), §32, eq. (14)](https://www.numdam.org/article/ASENS_1894_3_11__75_0.pdf)
- [Direct] Von Mangoldt rigorously connects the zero sum to a prime-counting inversion formula, including passage to growing contour heights. Hadamard uses the extra decay of the smoothed weights to get the uniform εx tail bound. [Von Mangoldt, Zu Riemanns Abhandlung (1895), explicit-formula argument](https://doi.org/10.1515/crll.1895.114.255)

### PN07 · Remove contributions from squares and higher prime powers

For k ≥ 2 with pᵏ < x one has p ≤ √x and k ≤ log x/log 2. For fixed μ the total higher-power contribution is O(√x (log x)^(μ+1)), which is o(x). The smoothed sum over first powers has the same main term.

- [Direct] Chebyshev compares ψ(x) with θ(x) by bounding the contributions of smaller arguments x^(1/k) for k ≥ 2, producing explicit inequalities for θ. [Chebyshev, Mémoire sur les nombres premiers (1852), pp. 376–378](https://www.numdam.org/item/JMPA_1852_1_17__366_0.pdf)
- [Direct] Riemann inverts the relation between his prime-power count and the count of primes through a sum over integer roots of x. This is an exact removal of higher powers, where Hadamard needs only a bound. [Riemann, Über die Anzahl der Primzahlen (1859), closing inversion for F(x)](https://web.williams.edu/Mathematics/sjmiller/public_html/1/addcomments/RiemannPaper_1859_EZeta.pdf)

### PN08 · Recover the unsmoothed count from increments

At μ = 2 put F(x) = Σₚ<ₓ log p · log(x/p). Then F((1+h)x)−F(x) is between θ(x)log(1+h) and θ((1+h)x)log(1+h), for fixed h > 0. Since F(x) ∼ x, divide by x, take upper and lower limits, and then let h decrease to zero. This gives θ(x) ∼ x. In present notation partial summation gives π(x) = θ(x)/log x + ∫₂ˣ θ(t)/(t(log t)²) dt, whose integral is o(x/log x).

- [Parallel] Cauchy bounds integral increments by the extrema of the integrand times the interval length. The corresponding average here is that of the monotone θ against dt/t between two nearby multiplicative scales. [Cauchy, Résumé des leçons sur le calcul infinitésimal (1823), lesson XXI](https://perso.lpsm.paris/~mazliak/Cauchy_1823.pdf)
- [Parallel] Chebyshev exploits monotonicity of ψ at scaled arguments to bracket it by combinations of log-factorial sums with known estimates. His bounds remain separated. Hadamard’s adjustable scale 1+h makes the limiting constants coincide. [Chebyshev, Mémoire sur les nombres premiers (1852), §§III–V](https://www.numdam.org/item/JMPA_1852_1_17__366_0.pdf)

**What remained new.** The first decisive inference is the contradiction at twice the frequency. The second is that excluding zeros on the boundary alone suffices once smoothing makes the distant zeros uniformly negligible. This is a reason the proof can tolerate zeros arbitrarily close to Re s = 1 at large heights. It draws no conclusion that all nontrivial zeros have real part one half. [Hadamard, §§4, 11 and 14–18](https://www.numdam.org/article/BSMF_1896__24__199_1.pdf)
