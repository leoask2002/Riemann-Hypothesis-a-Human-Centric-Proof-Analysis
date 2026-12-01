# G17. The same observable as a fixed splitting-prime problem

The field that detects the cyclic character can be fixed before any scale is chosen. Let $K$ be the fixed field of the kernel of the original primitive Dirichlet character $\psi$ in its conductor cyclotomic field. Then $\operatorname{Gal}(K/\mathbb Q)$ is cyclic of order $o=\operatorname{ord}(\psi)$. Put $w=(3o+1)^{-1}$. The primitive representatives of the $o$ powers of $\psi$ are distinct: inducing any two back to the common modulus recovers the original powers. They are exactly the characters of this Galois group. Both members of a conjugate pair occur in this set. [Pinned weights and full cyclic subgroup](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105)

For a number field $P$ let $\Lambda_P(n)$ be the coefficient of $n^{-s}$ in $-\zeta'_P/\zeta_P$. Write $\gamma_P$ for the constant term of $\zeta'_P/\zeta_P+1/(s-1)$ at 1. Set

$$
 H_P(y)=\sum_{n\le y}\Lambda_P(n)(y/n-1)-y\log y+(1+\gamma_P)y .
$$

Then the exact pinned level observable is

$$
 L.Gm(y)=(1-w)H_{\mathbb Q}(y)+wH_K(y).
$$

Indeed the Artin factorization of $\zeta_K$ has one primitive Dirichlet factor for each character above. At a ramified prime $p$, only the characters trivial on the inertia subgroup $I$ contribute a local factor. Summing their values on the $m$th power of Frobenius in $G/I$ gives $|G/I|$ if that power is the identity and zero otherwise. This is exactly the logarithmic-derivative coefficient for the prime ideals of $K$ above $p$, after multiplication by $\log p$. It checks the identity even where a lower-conductor power of $\psi$ is nonzero and $\psi(p)=0$. At 1, logarithmic differentiation adds the constants: $\gamma_K=\gamma+\sum_{\chi\ne1}L'(1,\chi)/L(1,\chi)$. This sum is real. Thus both the ramp and the linear centering match. Equivalently the weighted logarithmic derivative is $1/(3o+1)$ times that of $\zeta(s)^{3o}\zeta_K(s)$. A zero of one factor cannot cancel an overlapping zero of another. [Artin, 1924, *Über eine neue Art von L-Reihen*, regular representation and abelian factorization](https://public.csusm.edu/aitken_html/Translations/Artin1924.pdf) · [Ihara, 2006, §1.1, Laurent expansion and Euler–Kronecker constant](https://www.math.uci.edu/~mfried/conflist-rims/yihara10-14-07.pdf#page=1)

## Complete splitting and the exact scale of the error

Let $\vartheta(t)=\sum_{p\le t}\log p$ and $\vartheta_{\rm split}(t;K)$ count the unramified rational primes splitting completely in $K$, weighted by $\log p$. At such unramified primes the two possible weights in the first powers are $(1-w)+wo$ and $1-w$. For fixed $K$ the ramified prime terms have bounded total weight. Higher powers contribute $O_K(\sqrt t\log^2(2t))$ by summing at most $\sqrt t$ possible bases and $\log_2 t$ exponents, each with weight at most a constant times $\log t$. Substitution in the exact tail integral yields

$$
 L.Gm(y)=-y\int_y^\infty
  \big[(1-w)(\vartheta(t)-t)+wo(\vartheta_{\rm split}(t;K)-t/o)\big]\frac{dt}{t^2}
  +O_K(\sqrt y\log^2(2y)).
$$

The subtracted main terms sum to $t$. The prime-power error has a convergent weighted tail of the displayed size. The finitely many ramified primes contribute $O_K(1)$ to this formula. This error can be absorbed between any two fixed exponents strictly above $1/2$. For each fixed $\tau>0$, a lower bound of $-O_{K,\tau}(y^{-1/2+\tau})$ on the displayed *integral*, without its prefactor $-y$, at the fourth-power samples therefore suffices for the same fixed-observable analytic consumer. Bounds on the least splitting prime or a density-one proportion of satisfactory fields do not prove the required signed bound.

Lagarias and Odlyzko's unconditional Theorem 1.3 gives a fixed-field prime-counting error of order $t\exp(-c_K\sqrt{\log t})$, with a possible additional exceptional-zero term. Partial summation and this tail integration preserve the exponential in $\sqrt{\log t}$ up to logarithmic factors. The resulting envelope is larger than $t^{1/2+\varepsilon}$ for every fixed $0<\varepsilon<1/2$ eventually. Their Theorem 1.1 gives the requisite order under GRH for $\zeta_K$. Since its entire nonprincipal Dirichlet factors include the original $\psi$, using that hypothesis would assume the desired zero exclusion. This is a diagnostic for a direct prime route independent of the varying geometric hosts. [Lagarias–Odlyzko, 1977, Theorems 1.1 and 1.3, equations (1.3) and (1.7)](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf)

An arithmetic window established once for a fixed cyclic field covers all generators of its character group and, through the pole argument, all its retained primitive powers. Merely choosing a fresh field for each scale has no such consequence. The exact identity and reduction to an unramified splitting statistic are reconstructed. A suitable unconditional signed estimate on arbitrarily late windows is still missing.
