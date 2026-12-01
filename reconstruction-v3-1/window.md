# G17 and J16. A finite sampling theorem for the fixed prime sum

Fix the primitive character $\psi$ before choosing the scale. Write $L=\mathrm{Level.cyc}(\psi)$ and $o=|\langle\psi\rangle|$. The release retains the primitive representatives of the powers of $\psi$, includes the conductor-one character, and sets the exceptional character field to none. Every nonprincipal term in $L.Gm$ has weight $w=1/(3o+1)$. Taking primitive representatives may change values at primes dividing the original modulus. The following bound includes those primes. [Level, weights and observable, lines 30–38](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L30) · [Subgroup and cyclic level, lines 105–124](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105)

## Convexity in the original scale

Let $H(y)=L.Gm(y)$. Expanding the prime sums gives a real constant $c_L$ with

$$
H(y)=\sum_{n\ge2}\frac{\Lambda(n)}{n}b_n(y-n)_+-y\log y+c_L y,\qquad
b_n=1+w\sum_{\chi\in L.Nt}\Re\chi(n).
$$

The coefficient of $y$ is $1+\gamma+w\sum_{\chi\in L.Nt}\Re(L'(1,\chi)/L(1,\chi))$. There are at most $o-1$ nonprincipal representatives. Since $|\chi(n)|\le1$, each $b_n\ge1-(o-1)/(3o+1)>0$. Thus $H+y\log y$ is convex: on every compact interval it is a finite positive sum of hinges plus an affine function. This is a statement about the combined observable, including its zeta term. It does not require positivity for the prime powers of a single complex character. [Pinned ramp and its two centerings, lines 10–22](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L10) · [Jensen, 1906, pp. 177–180, positive sums of absolute values and weighted chord inequality](https://www.cs.cmu.edu/~suvrit/teach/papers/1906_jensen_sur_les_fonctions_convexes_et_les_inegalites_entre_valeurs_moyennes.pdf#page=3)

For $0<a<b$ write $I_{a,b}f$ for the linear interpolant of the two endpoint values. On $[a,b]$ the function $y^2/(2a)-y\log y$ is convex because its second derivative is $1/a-1/y\ge0$. Applying the chord inequality to its sum with $H+y\log y$ gives the sharp curvature allowance

$$
 H(y)\le I_{a,b}H(y)+\frac{(y-a)(b-y)}{2a}
       \le I_{a,b}H(y)+\frac{(b-a)^2}{8a}.
$$

In particular no differentiability at prime powers, zero-density hypothesis, common auxiliary index at the two endpoints, or unramified-prime exception is needed in this interpolation.

## Which samples suffice?

Choose $1/2<\alpha<\theta<1$. Start at $Y\ge 16$, end at $Y^{3/2}$, and divide the window by the interior integer fourth powers $k^4$. Keep both endpoints, even if either falls between fourth powers. Every adjacent gap satisfies $b-a\le15a^{3/4}$, since $(k+1)^4-k^4\le15k^3$ for $k\ge1$. If the endpoint bound $H(t)\le C_L t^\alpha$ holds at all samples with the same $C_L\ge1$, concavity of $t^\alpha$ gives

$$
 H(y)\le C_L y^\alpha+(225/8)\sqrt y\le y^\theta
$$

on every sufficiently late such window. There are at most $2+\lfloor Y^{3/8}\rfloor$ samples on the whole interval and $O(X^{1/4})$ per dyadic block $[X,2X]$. The error is small enough for **every** $\theta>1/2$ by choosing $\alpha$ between the two before selecting the windows. The same proof works for an irregular mesh with bounded ratio $(b-a)/a^{3/4}$. If a prescribed interval is sampled only at fourth powers, one may choose interior endpoints, provided one can still cover an interval of the exact requested power width. Explicitly including endpoints avoids that extra requirement.

For a fixed cyclic level, the existence of arbitrarily late pointwise windows for every exponent above $1/2$ is therefore equivalent to the corresponding sampled condition for every such exponent. Necessity is restriction. Sufficiency uses the exponent slack just proved. The implication enters the analytic argument at the pointwise input to FormBAt. It supplies no claim that the stronger universal geometric predicate Tied holds between the nodes. To obtain the sampled premise via the original design, each sample must still use an admissible index to which the arithmetic hypothesis applies for that very field, character and finite set. [Pinned analytic substitution, lines 68–81](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L68)

## An alternative that permits exceptional sample values

There is also a finite weighted-sum test at the later WindowHyp consumer. For the ordered samples $t_j$, put $\Delta_j=t_{j+1}-t_j$ and let $\omega_j=(\Delta_{j-1}+\Delta_j)/t_j$, omitting a missing end gap. Write $u_+=\max(u,0)$. For $Y$ sufficiently large, neighboring samples have ratio at most two. On each gap the positive part of the upper interpolant is at most the chord of the positive endpoint values, plus $225\sqrt y/8$. Bounding each endpoint hat function by one and comparing the two endpoint powers on the gap gives

$$
\int_Y^{Y^{3/2}}H(y)_+\,y^{-\theta-1}dy
\le 2^{\theta+1}\sum_j\omega_j t_j^{-\theta}H(t_j)_+
 +\frac{225}{8(\theta-1/2)}Y^{1/2-\theta}.
$$

For an interior fourth power the weight is $\big((k+1)^4-(k-1)^4\big)/k^4=8/k+8/k^3$ when neither neighbor is an inserted endpoint. Suppose for each $\eta>0$ the sum is at most $Y^{\eta/2}$ on arbitrarily late windows. Then for sufficiently large such $Y$ the right side is at most $Y^\eta$. Choose $R=H_+$, continuous and integrable on the compact window. This proves the precise L¹ premise of the signed-moment argument with $\delta=1/2$. A large individual sample is permitted if its weighted contribution fits the budget. This test retains the fixed character and the two endpoint samples and introduces no averaging over auxiliary characters. The unconditional estimates checked in version three do not bound this sum. [WindowHyp, lines 41–45](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L41)

## A test of how strong the reduced obligation is

Under classical RH and Dirichlet GRH the classical character prime number theorem gives $|\Psi_\chi(t)|\ll_\chi\sqrt{t}\log^2(2qt)$ for nonprincipal characters, and $|\Psi(t)-t|\ll\sqrt t\log^2(2t)$ for zeta. Here $\Psi_\chi(t)=\sum_{n\le t}\Lambda(n)\chi(n)$. For conductors 1 and 2 the principal primitive character has conductor 1. The nonprincipal characters in this cyclic level are primitive of conductor at least 3. These estimates are the respective cases of Schoenfeld and Lee. [Schoenfeld, 1976, Theorem 10, zeta estimate](https://doi.org/10.1090/S0025-5718-1976-0457374-X) · [Lee, January 2023, Theorem 4.3, pp. 21–22 and its use in §5](https://arxiv.org/pdf/2301.13457#page=21)

Integrating the Euler product at $s=1$ gives $G_\chi(y)=-y\int_y^\infty\Psi_\chi(t)t^{-2}dt$ for each nonprincipal term. The zeta term has the same formula with $\Psi(t)-t$. For the normalization, $\int_1^\infty(\Psi(t)-t)t^{-s-1}dt=-\zeta'(s)/(s\zeta(s))-1/(s-1)\to-1-\gamma$ as $s\downarrow1$. For $y\ge2$ the conditional upper bound for the tails follows by substituting $t=yu$ and integrating $u^{-3/2}(1+\log^2 u)$. Thus $|H(y)|\ll_L\sqrt y\log^2(2q y)$ on the whole half-line. The conductor is fixed before $y$. This proves the sampled premise on every late window under those hypotheses.

Conversely, assume the sampled premise for every primitive character and all exponents above $1/2$. Interpolation followed by the previously reconstructed signed-moment and pole argument excludes zeros of real part greater than $1/2$ in every retained family. Each primitive character belongs to its own family. The conductor and functional-equation identifications then give all five exports. Consequently the universal sampled premise and the combined classical conclusions imply one another at this analytical interface. This explains why using a GRH-conditional prime estimate cannot close the common input. [Pole and multiplicity consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L335) · [Five pinned exports](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4)

**Historical judgment.** The positive hinge sum and chord inequality have a direct historical precedent in Jensen. Applying them to the exact cyclic weights, choosing the fourth-power grid and then using the release's exponent slack are deductions in this audit. The sources checked do not establish influence. The open assertion is the simultaneous sampled bound on arbitrarily late full windows for this one prescribed observable. The sampling theorem, the conditional converse and the arithmetic field-page reduction leave G17 and J16 open.
