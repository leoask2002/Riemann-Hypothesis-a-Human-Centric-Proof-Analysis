# Appendix D. Arithmetic and geometric proofs

Throughout this appendix the symbols \(x,\varepsilon,\psi,\Lambda\) have the meanings fixed in Chapters 2–3. A statement marked *imported* is used with the hypotheses of the cited declaration. The proofs below expand the arithmetic and algebraic deductions that use it. In particular, D.1 distinguishes finding a common interval from controlling a sum over arbitrarily many coefficient primes.

## D.1. Exceptional twists, an interval lemma and the prime budget

**Tower inputs for G1 (imported).** For an abelian Galois number field \(K/\mathbb Q\) containing a primitive \(\ell\)-th root of unity, with a primitive fourth root required at \(\ell=2\), the tower theorem gives \(r\) such that
\[
 |\mathrm{Cl}(K')/\mathrm{Cl}(K')^\ell|\le\ell^r
\]
for every specified cyclotomic layer \(K'/K\). This is a consequence of Ferrero–Washington in the source formulation. In the cohomology step Poitou–Tate provides both a nine-term exact sequence and duality of the local-global kernels, for finite discrete modules over \(\mathbb Z/\ell^r\) with continuous action and the prescribed local data. The relevant version assumes \(\ell\ne2\) or a totally complex base. Local finiteness, local Tate duality and a separate bound on tower generators also enter. The resulting tower estimate, called \(\mathrm{ABound}\), gives at most \(R\) centers \(s_i\) in a normed ultrametric extension of \(\mathbb Q_\ell\). Other clauses transfer invariants between two tower layers. [Ferrero–Washington](https://annals.math.princeton.edu/1979/190-2/p05) · [Formal tower consequence](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PublishedTheorems/FerreroWashington.lean#L7) · [Joint tower inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/ThmBabOfLemmaK.lean#L9) · [Precise bounds before selecting exceptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/SecondBound.lean#L19)

**Separation lemma.** Put \(Z\ge1,\ a=\lfloor\log_\ell Z\rfloor\), with \(|\ell|_\ell=\ell^{-1}\). The set of integers \(1\le h\le Z\) satisfying \(|h-s_i|_\ell<\ell^{-a}\) for at least one center has size at most \(R\).

*Proof.* If \(h_1,h_2\) belong to the same strict ball, the ultrametric inequality gives \(|h_1-h_2|_\ell<\ell^{-a}\). For unequal integers this says \(v_\ell(h_1-h_2)\ge a+1\), so their ordinary distance would be at least \(\ell^{a+1}>Z\). Thus each ball contributes at most one integer. Taking the union gives the result even when different centers capture the same twist. For an integer outside the union all distances are at least \(\ell^{-a}\). Substitute this in \(\mathrm{ABound}\). Writing \(j_0=\lfloor\log_\ell R\rfloor+3\) with the source's convention for its integer base-\(\ell\) logarithm at zero, the resulting bound at layer \(m\) is
\[
 \mathrm{shaInv}(K_m,\ell,h)
 \le R\bigl(\max(m,j_0)+c+a\bigr).
\]
Here \(c\) is the root-of-unity parameter supplied before \(Z\); \(\mathrm{shaInv}\) is the tower invariant in the source estimate. [Exceptional set and first bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Exc.lean#L7) · [Definition of each bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/SecondBound.lean#L19)

**Common-interval lemma.** Let \(U>0,\ B\ge1\), and let \(T\subset\mathbb R\) be finite, with \(|T|\le R\). There exists \(y\) such that
\[
 \frac{U}{2^{R+2}B^R}\le y,\qquad 2y\le U,
 \qquad [y,2y]\cap[a,Ba)=\varnothing\quad(a\in T).
\]

*Proof.* For \(R=0\) take \(y=U/2\). If there is \(a_0\in T\) with \(U/(2B)<a_0\le U\), apply induction to \(T\setminus\{a_0\}\) with upper endpoint \(U'=U/(2B)\). Its conclusion has \(2y\le U'<a_0\), so the discarded interval adds no constraint. The induction lower bound with \(U'\) is exactly the required lower bound with \(R\). Otherwise take \(y=U/2\). If \(a\le u\) for \(a\in T\) and \(u\in[y,U]\), then \(a\le U/(2B)\), hence \(Ba\le U/2\le u\). Thus \(u\notin[a,Ba)\). The displayed lower bound holds since \(B\ge1\). [Induction in the release](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Window1.lean#L6)

For example, for a fixed exceptional integer \(h>1\), the condition that \(h\le z^{C_t}\) forces \(h\le z^\eta\) precisely when \(u=\log z\) avoids \([\log(h)/C_t,\log(h)/\eta)\), assuming \(0<\eta<C_t\). Here \(B=C_t/\eta\). The shared logarithmic interval exponentiates to \([W,W^2]\). It may contain small exceptional twists; it excludes the range where such a twist is below the cutoff but too large for the small-twist estimate. [Definition of a good scale](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/SecondBound.lean#L44)

**Summing over coefficient primes.** A bound on each separate length still leaves the unrestricted finite set \(P\) in G1. One exterior case groups characters by their kernel. With fixed field, twist, modulus, kernel and auxiliary prime, a specialist counting theorem constructs a nonzero orbit integer \(N_*\) with size control before a coefficient prime \(\ell\) and its realization are chosen. The orbit consists of characters with the prescribed kernel, and complex automorphisms permute it. The source supplies the local comparison to valuations of \(N_*\). The aggregation step is elementary:
\[
 \prod_{\ell\in P}\ell^{v_\ell(N_*)}\mid |N_*|,
 \qquad
 \sum_{\ell\in P}v_\ell(N_*)\log\ell\le\log |N_*| .
\]
This integer is shared for the specified orbit data; the argument later sums over those data. In a complementary exterior case \(\ell-1\mid2h\) and \(1\le h<t\) imply \(\ell\le2t\), so even the number of contributing primes is bounded. The source uses the four inputs called CountI, CountZ, CountII and CountIII to recombine these estimates. The aggregation and the small-prime observation explain two ways uniformity across \(P\) is obtained. They do not construct the orbit integer. [Orbit integer and uniform quantifier](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L131) · [Counting by character kernels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CountI.lean#L19) · [Complementary primes and exterior bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L50)

**Final assembly of G1.** The two-adic bound, the odd minus-part bound and the odd plus-part bound are evaluated at one \(E\), one cutoff and the same scale. Writing their upper bounds as \(B_2,B_-,B_+\) with \(B_2\) before its prime weight, their combined cost is \(B_2\log2+B_-+B_+\). The conductor inequalities and eventual growth estimate bound this by \(\sqrt{\exp(z^\varepsilon)}\). The proof first obtains a common \(W\) and only then introduces \(E\). An attached semisimple \(\ell\)-adic Galois representation for the in-scope polarized automorphic data, local compatibility away from \(\ell\), and the Hodge–Tate and conditional crystalline clauses above \(\ell\) enter the modularity branch supplying these inputs. Its unitary descent, open-image and base-change theorems are imported. Shin's theorem over CM fields gives a classical realization of the local-global comparison; the release uses its own assembled row. [Recombination at one field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/AdmissibleOfPageN.lean#L110) · [Galois-row producer and use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L4) · [Shin, Theorem 1.2](https://annals.math.princeton.edu/2011/173-3/p09) · [Compatibility above the coefficient prime](https://arxiv.org/abs/1105.2242)

## D.2. A dense set with no short relation and feasible ranks

**Digit and sphere lemma.** Fix integers \(L\ge1,d\ge1,S\ge1\). For a digit vector \(v\in\{0,\ldots,d-1\}^S\) set
\[
 B=4Ld,\qquad b(v)=\sum_{a=0}^{S-1}v_a B^a.
\]
Restrict to vectors on a sphere \(\sum_a v_a^2=k\). Three distinct images cannot satisfy
\[
 j\bigl(b(v_2)-b(v_1)\bigr)=i\bigl(b(v_3)-b(v_1)\bigr)
\]
for distinct nonzero integers \(i,j\) of absolute value at most \(L\).

*Proof.* The coefficient \(c_a=j(v_{2a}-v_{1a})-i(v_{3a}-v_{1a})\) has absolute value at most \(2L(d-1)<B\). If \(\sum_a c_aB^a=0\), reduction modulo \(B\) implies \(c_0=0\). Divide by \(B\) and repeat. Hence \(v_2-v_1=(i/j)(v_3-v_1)\) over the rationals. Put \(\lambda=i/j\). Expanding the squared norms of \(v_1\) and \(v_1+\lambda(v_3-v_1)\), and using \(\|v_3\|^2=\|v_1\|^2\), gives
\[
 0=\lambda(\lambda-1)\|v_3-v_1\|^2 .
\]
Since \(\lambda\notin\{0,1\}\), this forces \(v_3=v_1\). The same digit argument makes \(b\) injective. At most \(S(d-1)^2+1\) squared radii occur, so a radius contains at least \(d^S/(S(d-1)^2+1)\) vectors. These are the three steps behind the Behrend construction used here. [Digit relation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean#L85) · [Injectivity and quantitative theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean#L146) · [Behrend's original construction](https://pubmed.ncbi.nlm.nih.gov/16578230/)

**Quantitative transfer.** The release optimizes digit parameters and proves the thick-set estimate; that optimization is imported here. Under \(2\le L\le C_L\log x\), bounded \(\phi.o\), and the stated two-sided frame-order bounds, it produces \(T_2\) with the preceding avoidance, \(4Ls<\phi.n_0\) for each selected \(s\), and both
\[
 \frac{\phi.n_0}{L}\exp\!\left(-C_T\sqrt{\log(\phi.n_0)\log L}\right)
 \le |T_2|,\qquad x^{-\varepsilon}\phi.\mathrm{ord}\le |T_2|.
\]
For fixed \(\varepsilon\), \(C_T\) is fixed before the large-\(x\) choice. The second lower bound is the one used in the final division by \(d_T\). Rank admission also provides the simultaneous brackets
\[
 \begin{aligned}
 x^{2+8\varepsilon}&\le n\le 2x^{2+8\varepsilon},\\
 \sqrt{x\delta_1}&\le m\le2\sqrt{x\delta_1},
       &\delta_1&=x^{-\varepsilon/8},\\
 x^{9/2+10\varepsilon}&\le k\le2x^{9/2+10\varepsilon}.
 \end{aligned}
\]
The full rank predicate includes the additional exact rank identity stated at the source. The brackets immediately give \(m\ge x^{1/2-\varepsilon}\) for \(x\ge1\). Eventually \(2x^{1/2-\varepsilon/16}\le x^{1/2+\varepsilon/2}\), \(xm\le k\), and
\[
 \frac{k}{n^2}\le2x^{1/2-6\varepsilon}\le x^{1/2-\varepsilon}.
\]
Thus the rank \(k\) can be sufficiently large for one error and sufficiently small after division by \(n^2\) for another. [Quantitative set on the frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThickFrames/ThickFrame2Large.lean#L29) · [Rank bounds and identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L28)

## D.3. The stable graph, its scalar and the common evaluation grid

**Stable graph lemma (G4).** Let \(V\ne0\) be a complex vector space of at most countable algebraic dimension. Let the acting family of linear operators on \(V\) be irreducible. Suppose \(S\subseteq V\oplus V\) is a linear subspace invariant under the diagonal actions, the first projection of \(S\) is onto, and both intersections with the coordinate axes are zero. There is \(c\ne0\) with \(S=\{(v,cv):v\in V\}\).

*Proof.* For each \(v\), choose \(T(v)\) such that \((v,T(v))\in S\). Two possible second coordinates would give \((0,T(v)-T'(v))\in S\), so the choice is unique. Linearity of \(S\) makes \(T\) linear, and diagonal stability gives \(TA=AT\) for each acting operator \(A\). For any \(\lambda\), the kernel and image of \(T-\lambda\) are invariant. If \(T-\lambda\) is nonzero, irreducibility implies its kernel is zero and its image is all \(V\). It is therefore invertible.

Suppose this happened for every \(\lambda\in\mathbb C\). For \(v\ne0\), set \(w_\lambda=(T-\lambda)^{-1}v\). A finite relation \(\sum_{j=1}^s a_jw_{\lambda_j}=0\) with distinct \(\lambda_j\) gives \(P(T)v=0\) after multiplication by \(\prod_j(T-\lambda_j)\), where
\[
 P(X)=\sum_{j=1}^s a_j\prod_{i\ne j}(X-\lambda_i).
\]
If \(P\ne0\), its linear factors act invertibly by assumption, which contradicts \(P(T)v=0\). Thus \(P=0\). At \(X=\lambda_j\) all but the \(j\)-th summand vanish, implying \(a_j=0\). The vectors \(w_\lambda\) would be uncountably linearly independent in \(V\), a contradiction. We conclude \(T=c\,\mathrm{id}\), and \(c=0\) would put every \((v,0)\) in \(S\). This proves the lemma. In the application one checks stability for the specified finite-place group operators and archimedean Lie algebra operators. [Resolvent independence](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/LinearIndependentResolvent.lean#L41) · [Application to the two actions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/EqSmulOfStableGraph.lean#L19)

**What matching supplies.** The opposite-parabolic comparison and the local representation theorems provide the graph hypotheses in the square of theta kernels. They also connect the graph relation to the specific quotient maps \(p,p'\). The model integral identity introduces another nonzero scalar, and choice of a convergent representative differs by a finite group-action relation. These hypotheses explain both the scalar and the order of the quantifiers in G4. In a simpler, earlier quaternionic setting Du–Yang match Schwartz functions through an induced representation to compare representation numbers and Hecke degrees. The regularized Siegel–Weil second-term identity of Gan–Qiu–Takeda is an earlier integral comparison. Neither example alone supplies the whole square comparison for this family. [Opposite parabolic and kernel comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedSquareThetaIntegralsEq.lean#L18) · [Quantifiers of the resulting identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/ThetaIntegralsAgree.lean#L36) · [Du–Yang](https://people.math.wisc.edu/~tonghaiyang/2013-Du-YangFinal.pdf) · [Gan–Qiu–Takeda](https://arxiv.org/abs/1207.4709)

At the normalized Siegel–Weil input the direction of the constant is
\[
 E((m-n)/2,h)=\begin{cases}
 1\cdot\mathrm{Av}_\Theta(h)& n<m,\\
 2\cdot\mathrm{Av}_\Theta(h)& n\ge m .
 \end{cases}
\]
Here \(m,n>0\) are dimensions in the doubling data, local to this formula. The theta average uses the stipulated Haar fundamental domain, definite signature on the first side and compact-finite Schwartz vector. For equal dimensions the value at zero equals twice the average. The continuation input agrees with the defining Eisenstein series far to the right. Near each \(s_0\) it supplies a nonnegative \(k\) such that off \(s_0\) the product \((s-s_0)^k E(s)\) agrees with a moderate-growth family which is holomorphic after applying every allowed growth functional. These two specialist statements are imported at their normalized hypotheses. [Normalized value](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/LatticeBasics/HypothesesS.lean#L11) · [Weak continuation and test class](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/LatticeBasics/HypothesesE.lean#L43)

**Grid and family witnesses (G5).** With two conclusions eventually valid on a *specified compatible grid*, take a parameter beyond the maximum of their thresholds. For each selected row lift the selection along the supplied surjective compatibility data and evaluate the point estimate and the covolume estimate on that same lift. Existence is used in another direction: the independent bundle theorem supplies an inhabitant to which those universal estimates apply. Within closure let \(\varepsilon_c,\varepsilon_e\) be the two ceilings. For \(0<\varepsilon<\min(\varepsilon_c,\varepsilon_e)\) the quantifiers now read
\[
 \text{obtain }K;\qquad
 \text{choose }(F,CH)\text{ meeting }K;\qquad
 \text{apply the bounds to }(F,CH).
\]
Finally take \(x\ge\max(x_E,x_G,x_1)\). The geometric chain gives \(i\) and \(T\); injectivity of the frame-coordinate embedding identifies \(T\) with the host set in both directions. The arithmetic hypothesis is universal in \(i\), so taking this index supplies it with the required \(T\). [Grid thresholds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L57) · [Linked-bundle existence and use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MemberBundlesLargeUnramifiedExponents.lean#L43) · [Family thresholds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L23) · [Identification at each scale](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelGmLeOnFamilyScales.lean#L13)

## D.4. Denominators, local multiplicity and the slope cost

**Toric denominator contract (imported).** Fix a permitted CM field \(E\) abelian Galois over \(\mathbb Q\), the required CM embeddings, the auxiliary discriminant prime \(d\) and \(s\ge1\). There is a single family \(z_C\in\mathbb Q\) of class zeta values at \(1-2s\), chosen before the weights \(\kappa\), the base conductor \(\mathfrak f\), the integral period lattice and the eligible Hecke character. For each prime \(\ell\) and allowed finite set of added split places prime to the conductor and away from \(\ell\), the contract applies to a normalized class term and to a normalized toric character sum \(A\). With \(g=[E^+:\mathbb Q]\), the bound uses
\[
 \begin{aligned}
 c_E(\ell)&=\max_C\max\{0,-v_\ell(z_C/2^g)\},\\
 r_\ell&=12\bigl(c_E(\ell)+n_\ell+
             \mathrm{wtM}(2s,\kappa)\,a_0(\mathfrak f,\ell)\bigr).
 \end{aligned}
\]
In the displayed valuation use the release's rational valuation convention at zero. Here \(a_0\) is the maximum of the conductor exponents at places over \(\ell\). The local expression \(n_\ell\), defined from weights, conductor and discriminant data, vanishes when the specified local conductor/discriminant contribution is zero. For every \(m\in\mathbb Z\) and integer \(j\ge1\),
\[
 m/j\ge r_\ell\quad\Longrightarrow\quad
                \ell^m A^j\text{ is integral at }\ell .
\]
For instance \(j=1,m=\lceil r_\ell\rceil\) clears the allowed denominator at \(\ell\); \(r_\ell=0\) gives integrality there directly. This exact local assertion is the arithmetic content missing from a bare instruction to clear denominators. The production of the zeta values, comparison with toric periods and the bound on \(n_\ell\) form specialist inputs. [Valuation convention, weights and conductor](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/VpBounds.lean#L15) · [Valuation bound for both kinds of term](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/VpBounds.lean#L69) · [Toric denominator with its quantifier order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/VpBounds.lean#L77)

The producer exhibits how the three arithmetic inputs combine. Choose \(\Omega\) with \(\Omega^{12}=\operatorname{latDisc}(\Lambda_{\mathrm{per}})\), where \(\Lambda_{\mathrm{per}}\) is the period lattice. If \(w=\mathrm{wtM}(2s,\kappa)\), set \(X(T)=C_0T/\Omega^w\). Then the normalized value is \(X(T)^{12}\). Changing an adelic class representative to one trivial above \(\ell\) writes \(X(T)=uX(S'(0))\) with \(u\) integral at \(\ell\). The ramified and unramified lattice-integrality inputs apply in the cases \(c_\ell(\mathfrak f)\ne0\) and \(c_\ell(\mathfrak f)=0\), respectively. The finite-sum valuation lemma for twelfth powers transfers their bound to the class term and the toric sum. The zeta-denominator and two lattice-integrality assertions remain imports. The host-specific bridge chooses a natural ceiling of \(r_\ell\) and evaluates the result at \(j=1\). [Producer and twelfth-power identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ToricDenominatorOfZetaDenominators.lean#L39) · [Specialization to the realized host](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ClassTermBoundBetaOfToricDenominator.lean#L122)

**Local minor lemma.** Let \(A\) be a commutative ring, \(p\) prime, \(w^2=p\) in \(A\), and \(e\ge0\). Let rows \(u,u'\) be divisible by \(w\) away from coordinate zero. Let matrices \(M,N'\) satisfy \(M_{ba}^{p^e}=N'_{ba}+pT_{ba}\). Put \(U_a=\sum_bu_bM_{ba}\), \(V_a=\sum_bu'_bN'_{ba}\). For any column \(c\),
\[
 w\mid V_c U_0^{p^e}-V_0 U_c^{p^e}.
\]
*Proof.* In \(A/(w)\) one has \(p=0\), \(U_a=u_0M_{0a}\), \(V_a=u'_0N'_{0a}\), and \(M_{0a}^{p^e}=N'_{0a}\). The first product reduces to \(u'_0u_0^{p^e}N'_{0c}N'_{00}\); the second has the same factors in reversed order. Their difference is zero in the quotient, which is the desired divisibility. This gives one exact local gain under the stated congruences. The theorem that accumulates the necessary gains and costs along the whole compatible chain is imported in G5. [Minor divisibility](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132) · [Use of divisibility in the slope implication](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L23)

**Metric cost and arithmetic volume.** For an integral lattice injection \(L\to M\) with operator norm bounded by \(C>0\), the determinant norm on a rank-\(r\) exterior power is at most \(C^r\). The covolume of the image as a lattice in its real span is at most \(C^r\operatorname{covol}(L)\). Its saturation has covolume no larger than the image, giving the normalized estimate \(\mu(L)\le\mu_{\max}(M)+\log C\) for the slope convention \(\mu=-\log(\operatorname{covol})/r\). In the release the geometric volume supplier has two further inputs on the *same model*. For admissible metrics, a full lattice, generically generating ratios and positive image degree \(d'\), the shifted arithmetic self-intersection \(a\) satisfies
\[
 a\le [K:\mathbb Q](D+1)d'(h+t).
\]
Here \(D\) is the model's dimension parameter, \(h\) its image height, and \(t\) the metric shift. The count theorem gives, for \(i\ge1\), an injection from the weight-\(8i\) small lattice set into the small sections of the shifted bundle to power \(8i\). Hence its extended cardinality is at most that of these sections. These height, generation, integrality, injectivity and volume statements enter the geometric bound jointly. A metric estimate by itself cannot supply the integral injection. [Lattice slope inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/SlopeInequality.lean#L111) · [Height comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/ChowFormHeightComparison.lean#L11) · [Small-section inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/SmallSectionsInjective.lean#L13) · [Covolume supplier](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean#L16)

Alpöge explicitly traces the chain idea to Stepanov's use of multiplicity to bound rational points over finite fields. There a nonzero auxiliary function of degree \(D\) vanishing to order at least \(m\) at each of \(N\) rational points gives \(mN\le D\). The preceding local divisibility and global slope inequalities describe some of the extra work required in the arithmetic setting. The release's aggregate per-index theorem, rather than that historical example, supplies the error \(x^{C_*\varepsilon}B\). [Alpöge's account, p. 1](https://alpo.ge/remark.pdf) · [Stepanov's hyperelliptic bound](https://www.mathnet.ru/eng/im2197) · [Per-index geometric bound and its inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37)

## D.5. Two finite Fourier identities and all prime cases

**Proof of the orthogonality used in G6.** For a finite abelian group \(B\), its complex characters have unit-modulus values. If \(h=0\) every term in \(\sum_{\eta\in\widehat B}\eta(h)\) equals one. If \(h\ne0\), the decomposition of \(B\) into cyclic factors supplies a character \(\eta_0\) with \(\eta_0(h)\ne1\). Multiplication by \(\eta_0\) permutes \(\widehat B\), so the sum equals itself times \(\eta_0(h)\); it is zero. Each cyclic factor has as many characters as group elements, whence \(|\widehat B|=|B|\). Using \(\overline{\eta(g)}=\eta(-g)\) proves the orthogonality relation in G6.

To see its arithmetic content, write \(f=f_p,\ I=I_p\). The input for primitive values is
\[
 v_\eta(p^j)=\frac1{|I|}\sum_{h\in I}\eta(jf+h)
 \qquad(j\ge1).
\]
A character ramified on \(I\) has zero average there; an unramified one gives \(\eta(jf)\). For the project group \(\mathcal A\), exchanging sums as in G6 gives mass \(2/|I|\) at each of the \(|I|\) members of \(jf+I\), hence total mass two. As a finite check, take \(\mathcal A=(\mathbb Z/2)^2\times\mathbb Z/3\), \(I=\langle(1,0,0)\rangle,\ f=(0,0,1)\), and \(j=1\). Six characters survive restriction to \(I\); after division by \(|\Phi_*|=6\) the kernel equals one at \((0,0,1),(1,0,1)\), and zero elsewhere. With \(I=0\) the same normalization gives two at the single class \(f\). [Primitive values on inertia cosets](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L223) · [Inversion after dividing by the number of test classes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L274)

**Finite weighted count.** Fix the host data of G6, \(a>0\), and a translate \(t\). Suppose \(w(\rho)>0\) and \(a/w(\rho)\le N\) for \(\rho\in\Phi_*\). For \(g\notin\Phi_*\) write \(w_t(g)=w(\mathrm{partner}(t,g))\), which evaluates \(w\) on \(\Phi_*\). Define \(R_{t,g}(n)=(a/n-w_t(g))_+\). Then \(R_{t,g}(n)=0\) when \(n>N\), and
\[
 \mathrm{ASK}=
 \sum_{p\le N}\sum_{j=1}^{N}\log p
 \sum_{g\notin\Phi_*}K_{p,j}(g)R_{t,g}(p^j),
\]
where the outer sum is over primes. To obtain the identity from the character expansion, interchange the finite sums over the integer \(n\), \(g\), and \(\eta\). The von Mangoldt weight vanishes unless \(n=p^j\), in which case it equals \(\log p\). Unique prime-power representation gives the reindexing and the cutoff kills newly included \(p^j>N\). [Exact finite expansion and reindexing](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L122) · [Prime-power reindexing lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L332)

There are three disjoint prime calculations.

1. At \(p\) outside the excluded set \(S_0\) and with \(p\ne d\), inertia is trivial and the inner sum is \(2R_{t,jf_p}(p^j)\) when \(jf_p\notin\Phi_*\), zero otherwise.
2. At \(p\in S_0\), the host conditions put \(f_p\) and \(I_p\) inside the distinguished subgroup \(\Phi_*\). The entire coset \(jf_p+I_p\) is inside it. The sum over \(g\notin\Phi_*\) therefore vanishes.
3. At the distinguished \(d\), inertia has order two. The inner sum is taken over the admissible members of \(jf_d+I_d\), each with coefficient one. It is the separate \(\mathrm{askD}\) term with weight \(\log d\). If \(N<d\), every ramp there vanishes by the cutoff.

[Unramified formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L55) · [Excluded split primes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L77) · [Distinguished prime](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L99) · [Truncation at \(d\)](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L18)

For each fixed \(g,\eta\), putting \(w=w_t(g)\) and \(y=a/w\) gives \(R_{t,g}(n)=w(y/n-1)_+\). Thus its inner prime sum is \(w\) times the uncentered character sum at \(y\). From the definition of the centered sums, the correction to \(wG_\eta(y)\) is \(-a\,\ell(\eta)\) for a nontrivial character. At the trivial character it is
\[
 a\log a-a\log w-(1+\gamma_{\!E})a,
\]
where \(\gamma_{\!E}\) is Euler's constant. Indeed \(wy=a\) and \(wy\log y=a(\log a-\log w)\). Summing these corrections with their Fourier weights recovers \(\mathrm{MAIN}\) exactly. Consequently \(\mathrm{ASK}-\mathrm{MAIN}=\mathrm{De}\), the centered character expression to be averaged. [Centered balance identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L200) · [Main term on the geometric side](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L11)

**Second projection.** Define \(e_1(t)=((1,0),t)\in\mathcal A\) and
\[
 \Psi(A_0)=\{\eta\in\widehat{\mathcal A}:
                 \eta(0,h)=1\text{ for every }h\in A_0\}.
\]
Here \(0\) in the first coordinate denotes \((0,0)\). If \(s\in T_2\subseteq A_0\), then
\[
 \sum_{r\in A_0}\eta(-e_1(s+r-t))
  = |A_0|\eta(e_1(t))\,\mathbf1_{\{\eta\in\Psi(A_0)\}} .
\]
Indeed the argument splits as \(e_1(t)+(0,-s)+(0,-r)\). A nontrivial restriction to \(A_0\) has zero character sum by translation; a trivial one takes value one on both \(-s,-r\). This proves the identity. Summation over \(s\in T_2\), followed by division by \(|\Phi_*|=2|A|\), supplies \(d_T/2=|T_2|/(2|A|)\) in G7. For instance in \(A=\mathbb Z/8,\ A_0=\{0,4\}\) the average of the character \(e^{2\pi ijh/8}\) is \((1+(-1)^j)/2\). If the designated retained indices are \(0,4\), the surviving extras are \(2,6\). The restriction test alone cannot discard them. [Translation identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L28) · [Exact density factor](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L56) · [Bounds on the actual extra characters](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/SigALe.lean#L38)

## D.6. From per-translation estimates to the averaged inequality

Let \(y_t=a_t/b\); the size condition gives \(|y_t-x|\le1\). In the expression after the first Fourier inversion the individual local weights still vary with the translate and the chain index. The analytical estimate \(\mathrm{th\_le}\) compares it to
\[
 \mathcal T(y,r,t)=
 \frac b{|\Phi_*|}\sum_{s\in T_2}\sum_{\eta}
        \eta(-e_1(s+r-t))\,G_\eta(y).
\]
For a single pair \((t,j)\), the error before simplifying it is bounded by
\[
 2f_{\mathrm{pl}}\{3(x+1)(\eta_0+1)+(x+1)b\vartheta\}.
\]
Here \(f_{\mathrm{pl}}\) is the source's finite count parameter, \(\eta_0\) the allowed weight spread and \(\vartheta\) the thin-scale error. The inequality uses \(x\ge3,\ b>0,\ \eta_0,\vartheta\ge0,\ b'X'\le xb\), positive test weights, weights in \([b,b+\eta_0+1]\) on the thick set and at most \(2b'\) on the remaining test classes. It invokes the imported Lipschitz bound for the weights and the supplied smallness of the thin-scale contribution. The two cost-window inequalities bound the displayed error by \(2b/x\). Thus, for every translation \(r\in A_0\),
\[
 \sum_{t\in T}\sum_{j=1}^m\Re\mathcal T(y_t,r,t)
       \le \mathrm{Err}+2umb/x .
\]
Here \(\mathrm{Err}\) is the geometric upper bound for the exact excess at each \(r\). The factor \(um\) counts the number of individual errors. [Pointwise comparison under the weight hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L75) · [Summing and using the cost windows](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283)

Sum the last display over \(r\) and apply D.5's second projection. The left becomes
\[
 |A_0|\,mb\frac{d_T}{2}
       \sum_{t\in T}\Re\sum_{\eta\in\Psi(A_0)}
                         \eta(e_1(t))G_\eta(y_t).
\]
Cancel the positive \(|A_0|\). The remaining comparison at \(y_t\) uses the source's derivative-integral and class-share estimates: moving the arguments with \(|y_t-x|\le1\), bounding discarded terms by their norms at \(x\), and estimating the retained class shares gives
\[
 \sum_{t\in T}\Re\sum_{\eta\in\Psi(A_0)}
       \eta(e_1(t))G_\eta(y_t)
 \ge u\bigl(G_\Lambda(x)-\Sigma-4x^{1/2+\varepsilon}\bigr)
\]
for sufficiently large \(x\) under the source's character bound, derivative and size predicates. To see the summation, define \(v_\eta\) to be the weighted real retained contribution at \(x\) for a retained \(\eta\), and \(-|G_\eta(x)|\) for an extra survivor. Their sum is exactly \(G_\Lambda(x)-\Sigma\). The single-character estimate bounds each translated sum below by \(u(v_\eta-R)\). For the trivial character this uses the derivative bound. For a retained nontrivial character it also uses the approximation of its class share. For an extra survivor, the triangle inequality bounds its displacement and its remaining value from below by minus its norm. With \(s=x^{1/4},\, e=x^\varepsilon\), the source takes \(R=A_1se\) for a constant \(A_1\) independent of \(x\). In particular \(\log x\le4s\) and \(\log(x+1)\le5s\) for large \(x\). The bounded character count, and then \(x^{1/4}\) exceeding that count's fixed factor times \(A_1\), absorb the sum of errors into the stated \(4x^{1/2+\varepsilon}\). The single-character movement and derivative inequalities remain inputs to this summation. [Three single-character cases](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L202) · [Uniform estimates and summation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L409) Substitution proves the averaged inequality stated in G7. Its additive error \(2Q/x\), the displacement allowance \(4x^{1/2+\varepsilon}\), and the extra-character allowance \(\Sigma\) enter in three different steps. [Averaging and division by \(|A_0|\)](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L319) · [Complete comparison with its hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343) · [Restoring the omitted characters](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L61)

## D.7. The four-term error and the constant 26

**Derivation of the bracket.** The per-index result starts with the divisibility, comparison, counting, slope, loss and height hypotheses grouped in \(\mathrm{SizeData}_2\). Its source first bounds the pointwise slope expression using \(\mathrm{Ga\_bound5}\). A weighted-mean inequality bounds the mean of a lower slope expression by \(c_{\mathrm{Sl1}}\,\mathrm{IO}+K_7\). The loss bound controls the \(\mathrm{IO}\) term. The normalizing factor involving \((1-\bar\delta)^{-1}\) is positive because \(\bar\delta<1\), so multiplication preserves the upper bounds. Collecting these inequalities gives \(\mathrm{ErrX5at}\). In the next comparison \(a_t\le2a_E\) yields \(\sum_t a_t\le2ua_E\), bounds on \(k\) and the height give logarithmic losses, and the large-\(x\) hypotheses control the reciprocal and these logarithms. The conclusion used by G5 is
\[
 \mathrm{gap}(r)\le \mathrm{ErrX5at}(r)
   \le x^{C_*\varepsilon}\mathrm{ErrText}
   \le x^{C_*\varepsilon}B .
\]
The stated inequalities invoke the geometric hypotheses; they identify the supplier of the error bracket. Their underlying period, lattice and height estimates are independent prerequisites to the calculation below. [Pointwise slope and loss deduction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L175) · [Bounding the intermediate error](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L613) · [Final identification with the explicit bracket](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37)

For \(Q=umb>0\), the unnormalized bracket from the source is
\[
 \begin{aligned}
 B={}&u a_E(1+m^2/k)\\
 &+m\left(2nmbx^\varepsilon+
       \frac{vkb x^\varepsilon}{n(nx^{-\varepsilon})}\right).
 \end{aligned}
\]
Divide by \(Q\). In the fourth term, dividing by \(x^{-\varepsilon}\) in its denominator adds an \(\varepsilon\) to the exponent. Use \(a_E\le2xb\), \(x^{1/2-\varepsilon}\le m\le x^{1/2+\varepsilon/2}\), \(xm\le k\), \(k/n^2\le x^{1/2-\varepsilon}\), \(v\le n\), and \(n/u\le2x^{\varepsilon/8}\). The rank inequalities were checked in D.2; the remaining size and density inequalities are assumptions furnished at this scale. Term by term,
\[
 \begin{aligned}
 a_E/(mb)&\le 2x/m\le 2x^{1/2+\varepsilon},\\
 a_Em/(bk)&\le 2xm/k\le 2,\\
 2(n/u)mx^\varepsilon&\le4x^{1/2+13\varepsilon/8},\\
 (v/u)(k/n^2)x^{2\varepsilon}&\le2x^{1/2+9\varepsilon/8}.
 \end{aligned}
\]
The third exponent adds \(1/8+1/2+1=13/8\) in units of \(\varepsilon\). The fourth adds \(1/8-1+2=9/8\). For \(x\ge3\) the largest power dominates each term and the coefficients sum to ten. [Bracket definition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L133) · [Termwise arithmetic](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507)

Put \(P=x^{C_*\varepsilon}\), \(Y=x^{1/2+13\varepsilon/8}\), and \(X=x^{1/2+\varepsilon}\). Then \(P,Y\ge1\) and the per-translation error \(\mathrm{Err}\le10PQY\). D.6 yields
\[
 \frac{d_T}{2}(G-4X)\le10PY+2/x\le11PY.
\]
Since \(d_T>0\) and \(d_T^{-1}\le x^\varepsilon\), it follows that
\[
 G\le4X+22PYx^\varepsilon
   \le26 x^{1/2+(C_*+21/8)\varepsilon}.
\]
Enlarging the start of the window until \(26\le x^{3\varepsilon/8}\) proves the stated \(G\le x^{1/2+(C_*+3)\varepsilon}\). For fixed \(o\), enlarge it once more so that \(1+4o\le x^\varepsilon\). Because \(C_*\ge0\),
\[
 \begin{aligned}
 G_\Lambda(x)
   &\le x^{1/2+(C_*+3)\varepsilon}+4o\,x^{1/2+\varepsilon}\\
   &\le x^{1/2+(C_*+4)\varepsilon}.
 \end{aligned}
\]
Inserting \(C_*=e_D+e_L+3=5\) gives \(1/2+9\varepsilon\). The factor of two in G6, the divisor \(d_T/2\) in D.6, and the numerical coefficient 26 here can now each be checked independently. [Density and absorption](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L551) · [Restoring the fixed level](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L61)

**Scope of the derivation.** G8 follows in this manuscript from the named cohomological window and prime-pair producers, field and rank admission, the comparison of theta models, existence of matched test vectors and linked bundles, toric denominator and covolume bounds, per-index geometry, and the indicated derivative and weight estimates. The archive contains further proofs of these specialist inputs. The finite projections, interval selection, local divisibility, conditional choices and error arithmetic above show how their precise conclusions interact. Readers wishing to remove an import can start at its declaration and keep the particular hypothesis used here in view. [Window producer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L4) · [Geometric assembly](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L810) · [Comparison at the final host](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L12)
