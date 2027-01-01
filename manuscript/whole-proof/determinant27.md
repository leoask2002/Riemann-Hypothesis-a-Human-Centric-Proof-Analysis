# G14 and J14 · What the determinant counts at odd primes

**Result with named inputs.** At each weight, the product of the orders of all the odd primary groups in the released minus sign divides the signed lattice index $D$. This includes primes dividing the field degree. It gives the exact numerical inequality requested by [`PrimeBound`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ZeroMemUnrHom.lean#L97-L111) without its restriction to primes prime to the degree. The exponent $Q$ cannot replace $D$, even with that restriction.

This is a conditional mathematical comparison outside Lean. The [archived calculation](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/c97b1bc392627f90c9765a7ba714402630fbe540/manuscript/v2/notes/real-character-torsion.md#L37-L85) already split the signs and evaluated the two critical products on moving fields. Here we keep exact odd valuations, compare with the imprimitive lattice for **every** allowed modulus and check the actual bound. The external theorems below are inputs by archived locator. This comparison does not independently certify their texts or supply a new historical application.

## A fixed weight, including ramified primes

Let $E\subseteq\mathbb Q(\mu_N)$ be CM, $F=E^+$, $n=[E:\mathbb Q]$, $h=e\ge1$, $k=h+1$, $\epsilon=(-1)^k$. Let $Z_p(K)$ on $K=E,F$ be the [strict kernel](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L54-L93) with $A=\mathbb Q_p/\mathbb Z_p(-h)$, unramified away from $p$ and locally zero at every place above $p$. Write $S_{p,h}=Z_p(E)^{c=\epsilon}$ for the [released minus sign](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L64-L76). These conditions are independent of the chosen prolongations by conjugacy. For odd $p$ set
$$
 B_p(K)=|H^2(\mathcal O_K[1/p],\mathbb Z_p(k))|,\qquad
 R_p(K)=\left|\left(\bigoplus_{v\mid p}H^0(K_v,A)\right)/H^0(K,A)\right|.
$$
The denominator is embedded by restriction. Use the usual comparison with continuous Galois cohomology, finiteness in degree two for $k\ge2$, Poitou–Tate and local duality. The [localization length identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/GaloisCohomologyLength/Formula.lean#L15-L32) gives
$$
 B_p(K)=|Z_p(K)|R_p(K).
$$
Indeed the localization kernel is dual to the strict group and the localization cokernel is dual to the global invariants. At odd $p$ the real places contribute nothing.

Restriction identifies $Z_p(F)$ with $Z_p(E)^{c=1}$. On absolute $H^1$ this follows by inflation–restriction since the relative order is two. Local vanishing descends by injectivity of restriction for each decomposition group above $p$ and each inertia group elsewhere, whose relative indices are one or two. Away from $p$ the coefficient is unramified, so vanishing on inertia gives precisely the required factorization. This handles ramification of $E/F$ away from $p$. Likewise taking $c$-invariants of the local direct sum over $E$ gives the sum over $F$, place by place, and the same holds globally. Exactness of $c$-invariants thus gives $R_p(F)\mid R_p(E)$. Consequently
$$
 |S_{p,h}|\,r_p=
 \begin{cases} B_p(F)&k\text{ even},\\ B_p(E)/B_p(F)&k\text{ odd},\end{cases}
 \qquad
 r_p=\begin{cases} R_p(F)&k\text{ even},\\ R_p(E)/R_p(F)&k\text{ odd}.\end{cases}
 \tag{1}
$$
Only the order-two action has been split. The local correction $r_p$ is an integer in both cases.

## The two inputs and the extra Euler factors

Write $w=w_k(E)$ for the product of orders of the global invariants with **positive** twist $k$. For a nonzero rational $a$ put $[a]_p=p^{v_p(a)}$. The exact inputs needed on the right of (1) are

* For even $k\ge2$, $B_p(F)=[w\,\zeta_F(1-k)]_p$. Use the totally real abelian special value formula and the odd integral comparison with even $K$-groups and higher roots of unity. Here $w_k(F)=w_k(E)$ since the lift of $c$ acts trivially on this twist. Archived locators are Burns–de Jeu–Gangl–Rahm–Yasaki (2.4), Theorem 2.3 and Corollary 2.6 with the integral comparisons in the prior note.
* For odd $k\ge3$, $B_p(E)/B_p(F)=[w\,L(1-k,\eta_{E/F})]_p$. Use Kolster's higher relative class number formula in the abelian CM case, as recorded by Voight, Propositions 1.2–1.3 and equations (7)–(8). The higher unit index is one or two. It and every power of two disappear at odd $p$. Here $L(s,\eta_{E/F})$ denotes the relative Artin function, avoiding a quotient of two zero values.

Call the respective primitive special value $V_k$. In each case Artin factorization gives the product of primitive Dirichlet values over characters $\psi$ of $\operatorname{Gal}(E/\mathbb Q)$ with $\psi(c)=\epsilon$. The determinant in the signed Bernoulli calculation uses modulus $N$. Thus
$$
 D=w\,|V_k|\,U,\qquad
 U=\left|\prod_{\psi(c)=\epsilon}\prod_{\substack{q\mid N\ \text{prime}\\q\nmid f_\psi}}
 (1-\psi^*(q)q^{k-1})\right|\in\mathbb Z_{>0}.
$$
Here $\psi^*$ has conductor $f_\psi$. The factors are nonzero algebraic integers permuted by every Galois conjugation, including when $N$ is larger than the field conductor. This proves the asserted integrality. Combining with (1) gives the exact identity
$$
 [D]_p=|S_{p,h}|\,r_p\,[U]_p \qquad(p\text{ odd}). \tag{2}
$$
The valuation statement uses exact odd-primary special value identities. An asymptotic estimate for their logarithms alone would not imply (2).

## The exact consumer and a test of the exponent

Let $B=16N^{k+1}k!$, exactly [`bnd N k`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/BernoulliNumbers/MapGenBChar.lean#L27-L31). The lattice calculation gives $w\le4Nk(k+1)!\le B$ since $k(k+1)\le4N^k$ by induction from $k=2$, $N\ge3$. Each of the $n/2$ eigenvalues has absolute value at most $4(k-1)!N^k\le B$. Thus for every finite set $P$ of odd primes,
$$
 \sum_{p\in P}\log(p)\,\ell_{\mathbb Z_p}S_{p,h}
 \le\log D\le(1+n/2)\log B\le n\log B .
$$
Finiteness follows from (1). The same bound summed over $1\le h<t$ is at most $5nt^2\log(tN)$ for $t\ge2$, since $\log B\le5k\log(tN)$ and $\sum_{k=2}^t k\le t^2$. This supplies the aggregate input to [`thmBc_of`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ThmBcOfPsiBound.lean#L291-L295) under the displayed assumptions. It leaves the stronger individual character statement `PsiBound`, the opposite sign and the full dyadic estimate separate.

**A test on the original hypotheses.** Take $E=\mathbb Q(\mu_{32})$, $N=32$, $k=2$, $p=3$. Here $3\nmid n=16$. Only the trivial character misses the prime two, so $U=|1-2|=1$. The completions of $F$ over three are unramified and the local cyclotomic image contains $-1$, so $r_3=1$ for twist $-1$. One obtains
$$
 (w,D,Q)=(192,1117440,2910),\qquad [D]_3=9,\quad [Q]_3=3.
$$
For reproduction, $w=64\cdot3$ by squaring principal units congruent to one modulo $32$ at two and arbitrary units at odd primes. In the basis of successive powers of $x=[\sigma_3]$ modulo $c=1$, $x^8=1$, the coefficients of $96\Theta$ are
$$
 (419,251,-109,107,-253,-229,-13,-181).
$$
Multiply the circulant for $\Theta$ by the basis columns $192\cdot1$ and $x^j-(35^{-2j}\bmod192)\cdot1$ for $1\le j\le7$, using the lift $35\equiv3\bmod32$. The absolute determinant and least common denominator of the inverse are $D$ and $Q$. The same calculation in the companion program is `signed(32, 2, lambda a: a % 32)`. By (2) the actual order at three is nine under the stated inputs. The matrix calculation alone verifies only the lattice values.
