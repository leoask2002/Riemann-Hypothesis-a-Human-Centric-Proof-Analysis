# The price of changing the quadratic field

Write $K$ for an imaginary quadratic field, $D=|\operatorname{disc}K|$, $N\ge1$ for the tame level, and $h\ge1$ for the weight. Take a prime $p\ge7$ with $p\nmid ND$, and a place $w\mid p$ of norm $Q=p^f$, $f=1,2$. For a root of unity $z$, the comparison trace at inverse Frobenius is $t_z=Q^{-h}z+1+Q^hz^{-1}$. The admissible traces come from either a rank-three cuspidal system over $K$ or a modular rank-two system over $\mathbb Q$ with a fixed line added on restriction to $K$. They satisfy the original ordinary and finite-level restrictions.
[Integer and all-prime divisibility in the release](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L27-L45).

**Theorem 1.**  If $\mathcal O$ is a finite Galois-stable multiset of roots of unity, there is a nonzero rational integer $I(K,N,h,w,\mathcal O)$ with

$$
\log|I|\ \ll\ |\mathcal O|\,D^{9/2}\log(2D)\,N^{12}(h+1)^7\log p .       \tag{1}
$$

The constant is absolute. For every odd $\ell\ne p$, after choosing a coefficient embedding, $v_\ell(I)$ dominates the sum of $v_\ell(a-t_z)$ for any list of pairwise nonisomorphic admitted representations for each $z$, where $a$ is their trace at the specified inverse Frobenius. Normalize $v_\ell(\ell)=1$. In particular $D^{9/2}\log(2D)\ll D^5$, and $N^{12}\le N^{18}$; this recovers the field, level and weight powers of the ordinary two-prime inequality once the marked length is supplied. In the earlier construction the implicit constant in the trace count depended on $K$.

**Local level.**  Put $M=N$ for rank three over $K$, and $M=ND$ for rank two over $\mathbb Q$. At a place $v$, $a=v(M)$; the smooth inertial characters in the Weil--Deligne parameter factor through the cyclotomic action on $\mu_M$. They extend to local Weil characters. They kill $1+M\mathcal O_v$ when $a>0$: on units, local reciprocity uses the norm to the rational completion, and the norm of $1+M b$ lies in $1+M\mathbb Z_s$ by taking the determinant of multiplication. They are unramified when $a=0$. Away from the coefficient prime the level predicate explicitly diagonalizes inertia. At that prime, the potentially semistable ordinary flag has these same inertial characters after removing its Tate powers. Its monodromy is zero in the potentially crystalline branch. In the other branch nonzero monodromy would link two graded Weil characters by a norm twist. Comparing the Frobenius valuations of their unramified unit factors forces a difference one in the Tate exponents and then equality of the two original graded characters up to one cyclotomic power. The no-link condition excludes this; in rank two the gap is $2h\ge2$. This is the finite-conductor comparison in the preceding trace proof.
[Precise inertia and ordinary predicates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L87-L114);
[Conductor, purity, and denominator argument](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-1/trace.md);
[Barnet-Lamb--Gee--Geraghty--Taylor, Theorem 1.1 for CM fields and Corollary 1.2 for the totally real case](https://arxiv.org/pdf/1105.2242#page=6).

After Frobenius semisimplification, each inertial isotypic space is preserved by Frobenius, as its character extends; diagonalizing Frobenius on it splits the parameter into characters. By local Langlands the local representation is the Langlands quotient of the corresponding standard principal series. These local components are generic, being components of cuspidal $\mathrm{GL}_r$ representations. The standard module theorem therefore identifies them with that principal series. If $a>0$, take $U_v$ to be the inverse image of the upper unitriangular subgroup modulo $M\mathcal O_v$. A nonzero inducing function supported on $B U_v$, prescribed to be one on $U_v$, is well-defined since the diagonal inducing character and the modulus both equal one on $B\cap U_v$. It is $U_v$-invariant. At $a=0$ use the spherical vector. For residue cardinality $q_v$, direct reduction of integral matrices gives

$$
[\mathrm{GL}_r(\mathcal O_v):U_v]
 =q_v^{a r(r+1)/2}\prod_{j=1}^{r}(1-q_v^{-j})
 \ \le\ q_v^{a r(r+1)/2}\qquad(a>0).                              \tag{2}
$$

The formula follows by counting bases over the residue field, lifting each entry through the higher powers, then dividing by the number of strictly upper entries of a unitriangular matrix. In rank three the product over $K$ is at most $N^{12}$ since $\mathrm N_{K/\mathbb Q}(N\mathcal O_K)=N^2$.
[Heiermann--Opdam, standard module theorem](https://arxiv.org/abs/0908.0699);
[Shin on local compatibility and temperedness](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p09-p.pdf#page=3).

**A uniform bound for the number of rank-three systems.** 
Use the finite adelic level $U=\prod_v U_v$ intersected with principal level three. This adds at most $3^{18}$ to the multiplicative index. The associated $\mathrm{GL}_3$ spaces have no torsion: a finite-order automorphism of a rank-six integral lattice that is the identity modulo three is the identity. This follows by the convergent 3-adic logarithm on $1+3M_6(\mathbb Z_3)$. Projective torsion is also excluded: a power acting by a scalar in an integral automorphism group must act by a root of unity, since $K$ has finitely many units.

At maximal level, the components are indexed by the $h_K$ ideal classes, by the determinant and strong approximation for $\mathrm{SL}_3$. The determinant-one stabilizer of a lattice $L=\mathcal O_K^2\oplus\mathfrak a$ has covolume

$$
c_\infty D^4\zeta_K(2)\zeta_K(3)                      \tag{3}
$$

in a fixed Haar normalization on $\mathrm{SL}_3(\mathbb C)$. Indeed the split simply connected group has dimension eight, exponents one and two, and hyperspecial factors at every finite place. Prasad's volume formula has discriminant power $8/2$; the local factors multiply to the two zeta functions. The local groups for a projective lattice are conjugates of the standard hyperspecial groups by elements of $\mathrm{GL}_3(K_v)$; alternatively the same split formula applies to the resulting coherent hyperspecial family. The archimedean constant is independent of the one-complex-place field. The larger full stabilizer changes the effective volume by at most a unit or central factor of bounded order. Each $\zeta_K(j)\le\zeta(j)^2$. Minkowski gives an integral ideal of norm $\le C\sqrt D$ in each ideal class. At norm $b$ there are at most $\tau(b)$ ideals by factoring primes in a quadratic field, so $h_K\ll\sqrt D\log(2D)$ by the divisor sum. Summing (3) over classes and passing to $U$ bounds the total volume by

$$
C D^{9/2}\log(2D)N^{12}.                           \tag{4}
$$

For the level change one may sum over the stabilizer orbits on the finite adelic level cosets: the indices of the stabilizers sum to their total number, the full finite-level index. This counts the extra determinant components too. The center at infinity is removed by quotienting by the positive real scalars and the maximal compact, giving the symmetric space $\mathrm{SL}_3(\mathbb C)/\mathrm{SU}(3)$. The cuspidal systems counted here have fixed cohomological infinity type, so this quotient introduces no continuous family of central twists.
[Prasad, Publ. Math. IHES 69 (1989), Theorem 3.7](https://repository.ias.ac.in/36509/1/36509.pdf);
[Belolipetsky--Lubotzky (2019), split special-linear covolume calculation](https://www.ma.huji.ac.il/~alexlub/PAPERS/Counting%20non-uniform%20lattices.pdf);
[Minkowski ideal bound](https://jmilne.org/math/CourseNotes/ANT.pdf).

These torsion-free arithmetic quotients are noncompact (the field group has rational unipotents). Gelander's Theorem 1.5(1) gives each the homotopy type of a complex with a bounded number of cells per unit volume, uniformly because the symmetric space is fixed. A coefficient local system of rank $r$ contributes at most $r$ cochain dimensions per cell. For our parallel rank-three infinity weights the two coefficient factors each have dimension $h^3$ by Weyl's formula. Cuspidal cohomology injects into ordinary cohomology and distinct cuspidal systems contribute independent summands. Thus the number of possible cohomological rank-three systems is $\ll D^{9/2}\log(2D)N^{12}h^6$, including their coefficient embeddings. For an explicitly Galois-stable indexing set, count the rank-three conjugate-self-dual, cuspidal, parallel algebraic systems whose smooth parameters are sums of characters with the conductor condition above. Galois conjugation preserves their zero monodromy, their conductor bounds and their common infinity type. Their local $U_v$-invariants follow from (2). Every admitted system belongs to this enlarged set.
[Gelander, Theorem 1.5(1)](https://arxiv.org/pdf/math/0111165#page=3);
[Clozel, Motifs et formes automorphes, 1990, §3.5](https://www.jmilne.org/math/Books/AA1988a.pdf).

**Rank two and the integer.**  The conductor of the underlying primitive elliptic form divides $(ND)^2$ by the local conductor bound. The full set of such normalized eigensystems at weight $2h+1$, including conjugates, has size $\ll (h+1)(ND)^4$. Indeed distinct eigensystems give independent forms in $S_{2h+1}(\Gamma_1(3(ND)^2))$; the valence bound controls dimension by a constant times weight times index. The index of $\Gamma_1(b)$ in $\mathrm{SL}_2(\mathbb Z)$ is at most $b^2$, by its action on primitive rows modulo $b$. This estimate is already dominated by the rank-three bound with $h+1$ replacing $h$.

For each $z$ and each system in the enlarged lists, multiply $Q^h(t_z-a)$, with $a$ its centered trace at $w$. The volume bound (4) concerns the number of factors. Their product is a rational integer by Galois stability and integrality. For clarity, away from $p$, stable integral companion lattices give integrality of $a$. At $p$ the unramified automorphic system has a crystalline companion, with centered Hodge--Tate weights in $[-h,h]$. Weak admissibility gives the same interval for Newton slopes, hence $Q^h a$ is integral at $p$. In rank two the same result follows from the integral Hecke polynomial. All complex conjugates of $a$ have absolute value at most three by purity. For $Q\ge7$, $|t_z|\ge Q^h-1-Q^{-h}>3$. Every factor is nonzero and has absolute value at most $Q^{2h}+4Q^h+1\le 2Q^{2h}$. This proves (1). Each chosen isomorphism-distinct admitted system injects into the indexing list (in the modular case choose one inducing system per isomorphism class). All remaining factors are integral, and $Q$ is an $\ell$-adic unit, giving the valuation inequality. For the empty list of roots use $I=1$.
[Deligne, 1974, purity](https://www.numdam.org/item/PMIHES_1974__43__273_0/);
[Local comparison and the integer product, §§1--4](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-1/trace.md).
