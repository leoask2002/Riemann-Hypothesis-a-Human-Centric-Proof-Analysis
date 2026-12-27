# One integer for a choice among quadratic fields

The length $V_{\ell,h,\psi}$ in the ordinary counting inequality is defined over $\mathbb Q$. A quadratic field occurs in the test used to pay for it. This distinction permits different slots $(\ell,\psi)$ to use different fields. It is essential to sum the resulting integers only after their field-dependent sizes have been bounded. Throughout, assume finiteness of the relevant lengths (including zero lengths); it is also available from the strict finite cohomology comparison in the preceding arithmetic chapter. A paid slot means that the sum of normalized trace valuations for isomorphism-distinct admitted systems on its field is at least $V_{\ell,h,\psi}/2$.
[Ordinary scalar count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L58);
[How the original count chooses the comparison field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CountI.lean#L53-L76).

**Theorem 2.**  Fix $N,h,T\ge1$, with $T$ a bound for the absolute quadratic discriminant. Choose $p_1,p_2$ distinct primes between $A$ and $4A$, $A=\max(7,N,T)$, by two applications of Bertrand's postulate (for nonintegral $T$ take its ceiling). For each imaginary quadratic $K$ with $D\le T$ fix one place over each prime. Consider any finite set of odd coefficient primes and one coefficient embedding per prime and any subsets of the characters modulo $N$ in their respective coefficient fields. If each positive slot can be paid on at least one of these fields and one of its two specified probes with $p_i\ne\ell$, then

$$
\sum_{\ell}\log\ell\sum_\psi V_{\ell,h,\psi}
    \ll N^{13}(h+1)^7 T^{11/2}\log(2T)\log(2NT).                    \tag{5}
$$

The same bound works for all such finite sets. It suffices in particular if each slot has a single allowed field paying at all separating marks. Purity makes each good inverse Frobenius separating. The tests over different fields concern the same rational cohomology length; this argument makes no identification of their Galois groups.

*Proof.* For each subgroup $H\subseteq (\mathbb Z/N)^\times$ with cyclic quotient, take the orbit of characters with kernel $H$. It has $m_H=\varphi([(\mathbb Z/N)^\times:H])$ elements, and $\sum_H m_H=\varphi(N)\le N$. At the selected place use their values, with the Frobenius convention of $t_z$, as the Galois-stable multiset in (1). Inversion is harmless when applied consistently to both factors of the target. Denote by $I_{K,H,i}$ the resulting integer; its multiset retains repetitions. Set

$$
\mathcal I=\prod_{D\le T}\ \prod_H\ \prod_{i=1}^2 |I_{K,H,i}| ,
$$

where the first product runs over negative fundamental discriminants of absolute value $D$. This product is independent of $\ell$. Assign each positive slot to one paying choice. For a fixed $\ell,K,H,i$ use its chosen lists in the assigned orbit slots and the empty list elsewhere. Inequality (1) gives $2v_\ell(I_{K,H,i})$ as an upper bound for their sum. Thus $2v_\ell(\mathcal I)$ pays all slots at that $\ell$, including when $\ell=p_1$ or $p_2$. Sum against $\log\ell$ and use the ordinary prime factorization of $\mathcal I$. At most $T$ fields occur, $\sum_{D\le T}D^{9/2}\le T^{11/2}$, and both $\log p_i\ll\log(2NT)$. Applying (1) proves (5). If a family of field/probe choices carries nonnegative real weights fixed across coefficient primes for each field, orbit and probe, the same summation bounds the cost by twice their weighted sum of $\log|I_{K,H,i}|$, provided the weights covering each positive slot sum to at least one. *Q.E.D.*

The literal Count I bound is polynomial in $Nt$, uniformly for $1\le h<t$. Thus it suffices to prove the coverage hypothesis with $T\le (Nt)^b$, for $b$ depending only on the fixed target; no power of the coefficient prime may enter that bound unchecked. Formula (5) also quantifies an alternative direct scale estimate. Summing through $h<t$ changes $(h+1)^7$ into $O(t^8)$. Whenever $\log(2Nt)=o(x^\varepsilon)$, $T\le\exp(\gamma x^\varepsilon)$ with $\gamma<1/11$ costs $o(\exp(x^\varepsilon/2)/x^a)$ for every fixed $a$. This last assertion concerns the displayed scalar sum; transferring it all the way through the window requires the other counting branches and their multipliers.

# A smaller integer from quadratic twists

There is also a direct arithmetic comparison to test. Suppose $\psi$ is a character of parity $\psi(-1)=(-1)^h$. For a negative fundamental discriminant $-D$ put $\eta=(\psi\chi_{-D})^{\rm prim}$, the primitive inducing character, $m=h+1$, and let $f\mid ND$ be its conductor. Then $\eta(-1)=(-1)^m$. Set

$$
b(\psi,D,m)=B_{m,\eta}/m=-L(1-m,\eta).
$$

The value is nonzero by primitivity, parity and the functional equation, including for the trivial inducing character when its parity permits. Let $[u]_+=\max(u,0)$. A sufficient test for the ordinary scalar estimate is that, for an absolute $c$ (or one depending on the fixed target), each slot satisfy

$$
V_{\ell,h,\psi}\ \le\
     c\sum_{D\le T}[v_\ell(b(\psi,D,h+1))]_+.                        \tag{6}
$$

All valuations use the same embedding as the slot. This covers paying with one twist, or several together. It is an additional arithmetic hypothesis. The unitary marked inequality by itself does not identify these particular values.

**Proposition 3.**  Under (6), summed over $1\le h<t$, the total of the normalized lengths weighted by $\log\ell$ is

$$
\ll c\,N t^2 T\log(2NtT).                           \tag{7}
$$

Indeed put $P_m=\prod_{p\le m+1}p$, $U_{m,f}=mfP_m$. The identity $B_{m,\eta}=f^{m-1}\sum_{a=1}^f\eta(a)B_m(a/f)$, the Bernoulli polynomial expansion, and von Staudt--Clausen show that $U_{m,f}b(\psi,D,m)$ is an algebraic integer: its terms involve $P_mB_j f^j a^{m-j}$. Every conjugate has logarithmic absolute value bounded above by $C m\log(2mf)$, using $\log P_m\le (m+1)\log(m+1)$ and the Fourier bound $\sup_{u\in[0,1]}|B_m(u)|\le 2m!\zeta(m)/(2\pi)^m$. In particular its normalized valuation at $\ell$ is at least $[v_\ell(b)]_+$. Multiply these nonzero integral values over all characters of the prescribed parity modulo $N$, all $D\le T$, and the weights. Conjugation permutes the factors, including the conductors and clearing multipliers, so the absolute product is a positive rational integer. Prime factorization, at most $N$ characters at each weight and $\sum_{m\le t}m=O(t^2)$ give (7). This proof makes no choice of an auxiliary form or comparison Frobenius.
[von Staudt--Clausen](https://dlmf.nist.gov/24.10);
[Fourier expansion of Bernoulli polynomials](https://dlmf.nist.gov/24.8);
[Dirichlet $L$-functions, functional equation and special values](https://dlmf.nist.gov/25.15).

If $T$ is polynomial in $Nt$, (7) is polynomial as required. Under the scale assumptions following (5), (7) permits any $\gamma<1/2$ at the exponential cutoff. This larger allowance comes with the more specific divisibility hypothesis (6).

**A positive-length test of (6) at every weight of a progression.** 
Use the positive cubic orientation at $N=602$ and $\ell=19$ treated in the following section. For $D=179$, $\eta=\psi\chi_{-179}$ is fixed and unramified at 19. In the fixed embedding, $v_{19}(B_{7,\eta}/7)\ge1$. The generalized Kummer congruences then give

$$
v_{19}(B_{7+18j,\eta}/(7+18j))\ge1\qquad(j\ge0).
$$

In detail the interpolation values with Euler factor $1-\eta(19)19^{m-1}$ are congruent modulo 19 for all positive $m\equiv7\bmod18$. The interpolation branch is integral: $\eta$ is nontrivial away from 19, so the branch character cannot be the trivial character responsible for the pole. Each Euler factor is a 19-adic unit and equals one modulo 19. The division by $m$ in this argument is important even when $19\mid m$. The subgroup in question has normalized length one, so this single quadratic discriminant pays the entire arithmetic slot in (6) with $c=1$ for every $j$. The other faithful character of this kernel has zero length. This example gives both a critical-value comparison and an independent modular trace witness. It does not imply (6) on arbitrary moving data.
[Sharifi, Theorem 2.4.2, construction and interpolation of $p$-adic Dirichlet $L$-functions](https://www.math.ucla.edu/~sharifi/misc/aws-iwasawa.pdf#page=20);
[Exact normalized length on the progression](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-3/positive-depth.md).
