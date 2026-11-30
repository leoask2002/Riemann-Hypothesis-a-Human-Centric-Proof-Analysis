# 2. Constructing a common interval for one primitive character

Fix a primitive Dirichlet character \(\psi\) of conductor \(M\ge1\). Let \(\Lambda\) be its cyclic level. It records the primitive representatives of powers of \(\psi\), including \(\psi\) itself. The function \(G_\Lambda\) in Chapter 1 remains fixed throughout the construction. At different values of \(x\) it will be read from different arithmetic data. This chapter constructs the fields and intervals on which that reading is possible. The size of an allowed loss \(\varepsilon\) is restricted here to \(0<\varepsilon<1/52\). A second, possibly smaller ceiling enters in Chapter 3. [Cyclic level and membership](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L93)

## Fields and prime pairs

An arithmetic *frame* fixes finite group and character data. A *host* realizes the frame over a number field and carries the local, rank and choice data used in the comparison. Call \(E\) eligible for \((\psi,e,q,d)\) when it embeds in a cyclotomic field of order divisible by \(2^{e+2},M,q,d\) and has the following fixing subgroup. On a chosen primitive root, write the cyclotomic automorphism as \(\zeta\mapsto\zeta^a\). It fixes the image of \(E\) pointwise exactly when
\[
 \begin{gathered}
 a\equiv\pm1\pmod {2^{e+2}},\qquad \psi(a)=1,\\
 \left(\frac aq\right)=\left(\frac ad\right)=1 .
 \end{gathered}
\]
The quadratic symbols and dyadic modulus vary. The character defining the cyclic level stays fixed. The field kernel alone could equally identify another generator of that level. The zero-exclusion argument will also use \(\psi\in\Lambda.\mathrm{KEPT}\). [Exact field predicate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L19) · [Target membership](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L93)

{{figure:03-arithmetic-window-1.svg}}

Write \(S_{\ell,h}(E)\) for the length of the kernel of the global-to-local restriction in first cohomology for the prescribed Tate-twisted coefficient module \((\mathbb Q_\ell/\mathbb Z_\ell)(-h)\). The algebraic closure and local data at each coefficient prime are implicit. For a positive cutoff \(t\) and real \(B\), write \(V(E,t,B)\) when, for every allowed choice of these data, each \(S_{\ell,h}(E)\) is finite for \(1\le h<t\) and, for every finite set \(P\) of primes,
\[
 \sum_{\ell\in P}\log\ell\sum_{1\le h<t} S_{\ell,h}(E)\le B .
\]
The separate assertion of finiteness matters because the formal sum converts an extended natural length to a natural number. If \(t'\le t\) and \(B\le B'\), then \(V(E,t,B)\) implies \(V(E,t',B')\). The length condition restricts to fewer twists and each summand removed is nonnegative. [Coefficient module and restriction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L67) · [Definition and monotonicity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12)

**G1. A field budget and twist bounds on one interval.** Put \(\nu=2+8\varepsilon\) and choose \(e(z)\) for \(z\ge1\) with \(z^\nu\le2^{e(z)}\le2z^\nu\). There exist \(J\ge1\) and \(X_0\) such that, for all sufficiently large \(X\ge X_0\), there are primes \(q,d\) and \(W\) satisfying
\[
 Y=X^{1/J}\le W,\qquad W^2\le X .
\]
For every \(z\in[W,W^2]\) and every eligible \(E\) for \((\psi,e(z),q,d)\),
\[
 V\!\left(E,\lfloor z^{401}\rfloor,\sqrt{\exp(z^\varepsilon)}\right).
\]
For this same pair the good-pair character estimates hold throughout \(Y\le y\le X\). More explicitly, let \(\xi\) be any Dirichlet character modulo \(M\) and let \(i,j\in\{0,1\}\) with \(i+j>0\). At integers coprime to \(2Mqd\), consider
\[
 a\longmapsto \xi(a)\left(\frac aq\right)^i
                         \left(\frac ad\right)^j .
\]
For every character \(\chi\) satisfying the source's induction relation for this twist, the centered sum of Chapter 4 and the prescribed logarithmic derivative satisfy
\[
 |g_\chi(y)|\le y^{1/2+\varepsilon/2},
 \qquad |\mathrm{logDerivativeAtOne}(\chi)|\le4\log y .
\]
The prime pair also supplies the zero boxes for real primitive base characters of conductor dividing \(8M\) in the definition of \(\mathrm{PairGood}\). [Cohomological window with arbitrary input pair](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L42) · [Twist bounds and zero boxes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean#L18)

*Proof.* Take \(e(z)=\lceil\log_2(z^\nu)\rceil\). The imported theorem \(\mathrm{vwin\_of\_row}\) and its Galois input give \(VWinAt(\psi,401)\). Specializing to \(\varepsilon,e(\cdot)\) gives \(J,X_0\) **before** the choice of \(q,d\). The imported prime-pair theorem \(\mathrm{pairEx}\), at \(M,\varepsilon,A=J\), gives for sufficiently large \(Y=X^{1/J}\) a pair good on \([Y,Y^J]=[Y,X]\). This pair has \(q\equiv3\bmod8,\ d\equiv7\bmod16,\ q\mid d+1\); the prescribed odd small primes also divide \(d+1\). Forgetting the stronger analytic assertions leaves exactly the prime-pair hypothesis of \(VWinAt\), so that theorem furnishes \(W\) for this pair. Its universal quantifier over fields allows us to choose a host field later. The local cohomology estimates, the argument selecting the common interval, and what enters them as an imported theorem are detailed in Appendix D.1. [Galois row at its actual use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean#L7) · [Prime-pair producer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/MeanSquareBounds/pairEx.lean#L112) · [Order of application](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L27)

## Transport to the host scale

**G2. Transport of the interval, cutoff and dyadic order.** For any fixed \(c\ge1\) and requested lower endpoint \(y_0\), there is \(Z\ge y_0\) such that for every \(x\in[Z,Z^{3/2}]\) one can obtain G1 data with
\[
 \begin{gathered}
 x^\nu\le c2^e\le2x^\nu,\qquad x^{1/J}\le Y\le x,\\
 V\!\left(E,\lfloor x^{400}\rfloor,\sqrt{\exp(x^\varepsilon)}\right)
 \quad\text{for every eligible }E .
 \end{gathered}
\]
The pair has its twist estimates on \([Y,x]\).

*Proof.* Set \(\kappa=c^{1/\nu}\). Choose \(X\) sufficiently large that \(Y=X^{1/J}\ge\max(1,y_0,\kappa^3,\kappa^{400})\), as well as meeting the thresholds in G1. Set \(Z=\kappa W\) and \(z=x/\kappa\). Because \(W\ge\kappa^3\), one has \(x\le(\kappa W)^{3/2}\le W^2\le X\). Also \(W\le z\le W^2,\ Y\le x\), and \(x\le X\) implies \(x^{1/J}\le Y\). Use \(e=e(z)\). Multiplying its order bounds by \(c\) gives the desired bracket. Since \(z\ge W\ge\kappa^{400}\),
\[
 x^{400}=\kappa^{400}z^{400}\le z^{401}.
\]
Floors preserve the inequality and \(z\le x\) enlarges the budget. Apply monotonicity of \(V\). The pair remains good on the shorter interval \([Y,x]\). All assertions hold for every \(x\) in the chosen window. [Transport lemma and thresholds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L7) · [Cutoff and field specialization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L74)

{{figure:scale-transport.svg}}

## Realizing an admissible host

**G3. Character estimates and cohomological bounds on the chosen host.** The release supplies hosts for the requirement \(G_\psi\) at exponent \(3/2\). At each required scale the two conclusions on the host \(H\), with selected classes \(T\) and rank cutoff \(t\), are
\[
 \mathrm{EAtH}(\Lambda,H,T,x,\varepsilon,4),
 \qquad V(H.E,t,\sqrt b).
\]
Here \(b=\exp(x^\varepsilon)\). The first predicate ties retained characters and their shares to the level, supplies bounds for the nonretained characters specified by the host, and controls the logarithmic derivatives. The second is evaluated on the underlying field of this very host. [Host requirement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/Supply.lean#L42) · [Admission and host supply](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostOfField.lean#L17)

*Proof from the field and rank constructions.* G2 fixes the allowable dyadic size. The field constructor gives a frame of order \(c2^e\), its specified fixing subgroup, and expressions for the required characters as products of powers of \(\psi\) and the quadratic twists at \(q,d\). The imported rank-admission result extends this frame to ranks satisfying the window bounds. The extension theorem takes these ranks, the field rows, the good pair and the admitted host frame. It returns a full host whose underlying arithmetic frame is the given one. Its proof invokes short-interval prime norms, primes in progressions and a dense set avoiding short additive relations. Appendix D.2 proves the elementary relation-avoidance step and the ensuing scale estimates. [Fixed kernel and moving twists](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/TwistForm.lean#L14) · [Rank admission](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CoprimeRanks/AdmChi.lean#L11) · [Prime estimates for the extension](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/Primes.lean#L5)

There are two checks after extending the frame. First, every prime divisor of the retained auxiliary modulus divides \(2M\), because that modulus divides \(\mathrm{lcm}(2^{e+2},M)\). The bounded-twist lemma therefore applies with the same \(q,d\), and the resulting estimates together with the class shares supply \(\mathrm{EAtH}\). Second, the host's kernel identifies \(H.E\) with an eligible field in G2. Its cutoff \(t\) is at most \(\lfloor x^{400}\rfloor\); monotonicity gives the second conclusion. This last application is precisely where a statement about a separately chosen field would fail. [Both checks on the returned host](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L110) · [Applying the budget to its field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L129)

# 3. From periods to a bound for the level sum

The host constructed in Chapter 2 permits an estimate on characters outside the target level. The retained characters themselves occur in a different calculation. A geometric inequality bounds the excess of a weighted count over its main term. Writing this excess as a finite character sum and averaging will retain \(G_\Lambda(x)\) and a controlled remainder.

## Period identity and choice of a family

For the unitary spaces and Weil representations in the source, let \(\Phi\) denote a Schwartz test vector. A theta kernel sums its Weil translates over rational points. Suppressing the space-dependent realizations, the integral on a specified Haar fundamental domain has the form
\[
 \Theta_\Phi(g,h)=\sum_{\xi}[\omega(g,h)\Phi](\xi),
 \qquad I(\Phi)(h)=\int_{\mathcal F}\Theta_\Phi(g,h)\,d\mu(g).
\]
The result is still a function of \(h\). On side A and side B the domains, measures and test-vector spaces are different. The matching maps \(p,p'\) take values in the same representation. [Theta summation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/HilbertNinetyQuotientHomEqIff.lean#L107) · [Model integral](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L288)

**G4. Uniform scalar for matched periods.** Fix the infinite family, admissible triple of spaces and characters, two Haar domains, and matching data of \(\mathrm{ThetaIntegralsAgree}\). There is \(\gamma\in\mathbb C^\times\) such that for every admissible B-vector \(\Phi'\) there exists an admissible B-vector \(\Phi_0\) with \(\Phi'-\Phi_0\) in the span of finite-action differences. The integral for \(\Phi_0\) satisfies the required moderate-integrability condition. For every admissible A-vector \(\Phi\),
\[
 p\Phi=p'\Phi_0\quad\Longrightarrow\quad I_A(\Phi)=\gamma I_B(\Phi_0).
\]
The constant depends only on the fixed comparison data. [Quantified period theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/ThetaIntegralsAgree.lean#L36)

*Proof from the model comparison.* The imported local matching and kernel theorems give a stable subspace of pairs in the common irreducible representation. It has full first projection and meets both coordinate axes only in zero. Appendix D.3 proves that such pairs have the form \((v,sv)\) for one \(s\ne0\) under the countable-rank hypothesis. The global model integral identity gives another nonzero scalar \(c\). Passage to coinvariants supplies \(\Phi_0\) representing \(\Phi'\); decay of its model representative proves moderate integrability. For compatible \(\Phi\), transport of the measures and domains gives the model identity with the B-vector multiplied by \(s\). Pull this scalar out of the integral to get \(\gamma=cs\) as functions of \(h\). Local Howe comparison, Siegel–Weil identities and Eisenstein continuation in their specified ranges are specialist inputs. [Stable-pair theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/EqSmulOfStableGraph.lean#L36) · [Construction, convergence and transport](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedSquareThetaIntegralsEq.lean#L17) · [Use of the specialist inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L561)

{{figure:04-geometric-comparison-1.svg}}

**G5. Compatibility of the two counts.** For the fixed level and sufficiently small fixed \(\varepsilon>0\), choose a family and its choice data so that at every eligible sufficiently large \(x\) a geometric witness supplies a host at which G3 holds. At this host the geometric excess agrees with the arithmetic excess. The conditional geometric bound on the former therefore applies to the latter. [Choosing the family](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L23) · [Identifying its finite set](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelGmLeOnFamilyScales.lean#L13) · [Comparison at the chosen index](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L17)

*Proof from the geometric suppliers.* The period theorem is used with separation of row functionals, fitted Fourier coefficients and transfer of toric ratios. One theorem supplies grid evaluations at every parameter above \(C_1\), another gives row conditions at every parameter above \(C_0\). Both hold at a common parameter at least \(\max(C_0,C_1)\) meeting their inequalities. On this extension, compatible lifts of a selection provide pointwise and covolume bounds on that same selection. Existence of linked bundles is supplied separately by the member theorem. The height and small-section inequalities, a local divisibility calculation and the origin of the denominator cost are given in Appendix D.4. [Common grid](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L57) · [Compatible selections](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkedBundlesL3OfOpen.lean#L33) · [Independent existence input](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HypothesesNonemptyOfUnramifiedExponents.lean#L41)

Take the minimum of the positive ceilings from closure and existence. For each smaller \(\varepsilon\), closure supplies \(K\); existence at that \(K\) gives a family \(F\) and choice \(CH\). Applying closure to \(F,CH\) supplies the rank, divisibility and global estimates. Divisibility is used directly and again in the slope estimate. At a given \(x\) the geometric predicate chooses an index \(i\). The arithmetic predicate holds for every eligible index, hence at \(i\). Identifying the chosen finite set \(T\) with the native set of \(F(x,i)\) by membership in both directions leaves all subsequent quantities on the same host. [Order of choices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L23) · [The two predicates at one index](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L20)

Write \(A\) for the finite host group, \(u_0\) for a geometric index, \(r(u_0)\in A\) for its translation, \(a_t\) for a threshold and \(w_{r(u_0),j}\) for its weights. The identification includes equivalences from the top indices to \(T\) and from the \(f\) test indices to a set \(\Phi_*\) of classes. They preserve the data. In particular \(f=|\Phi_*|\) and
\[
 \mathrm{Main}_{\mathrm{geom}}(u_0)=
 \sum_{t\in T}\sum_{j=1}^m
   \Re\mathrm{MAIN}\bigl(\ell,a_t,w_{r(u_0),j}\bigr).
\]
Here \(\ell\) is the compatible family of analytic coefficients. Reindex the finite sums by both equivalences, including the sum of logarithmic weights in the main term. The identification of the count itself is another clause of the supplied data. Subtraction now gives precisely the geometric count minus its own main term. The imported per-index slope and error estimates bound that difference by \(x^{C_*\varepsilon}B\), with \(B\) as in G7. [Reindexing and geometric inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L11) · [Eleven geometric size and slope hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17)

## Fourier projection onto Frobenius classes

**G6. Finite Fourier inversion at a prime power.** Put \(\mathcal A=(\mathbb Z/2)^2\times A\) and let \(\Phi_*\) be the distinguished half of \(\mathcal A\). At a prime \(p\), write \(I_p\) for inertia and \(f_p\) for the Frobenius representative. For \(j\ge1\), let \(v_\eta(p^j)\) denote the primitive local value of the additive character \(\eta\). Then
\[
 \begin{aligned}
 K_{p,j}(g)&=\frac{1}{|\Phi_*|}\sum_{\eta\in\widehat{\mathcal A}}
       \overline{\eta(g)}\,v_\eta(p^j)\\
 &=\frac{2}{|I_p|}\,\mathbf1_{\{g-jf_p\in I_p\}} .
 \end{aligned}
\]

*Proof.* The local value is the average of \(\eta\) on \(jf_p+I_p\). Interchange the two finite sums. At \(h\in I_p\) the inner sum of characters evaluates to \(|\mathcal A|\) if \(jf_p+h=g\) and zero otherwise. There is at most one such \(h\), and \(|\mathcal A|=2|\Phi_*|\). Divide by \(|I_p||\Phi_*|\). Appendix D.5 proves the character orthogonality, identifies the three kinds of prime in the weighted sum, and derives the second projection by the translations. [Coset sum and ramified inversion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean#L277) · [Unramified term](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L42)

Inside the count each value is multiplied by a ramp \((a/n-w)_+\), where \(u_+=\max(u,0)\). Character inversion followed by subtraction of the common main term produces the centered \(G_\eta(a/w)\). Averaging the translation over a subgroup \(A_0\subseteq A\) keeps precisely the characters trivial on that translation action among those in the expression. Some survivors lie outside the retained cyclic level. Write \(\Sigma\) for the sum of the norms of those contributions at \(x\). For each of them the character identity and G3 give \(x^{1/2+\varepsilon}\) as an upper bound. There are at most \(4o\) candidates, where \(o\) is fixed by \(\Lambda\). Thus
\[
 0\le\Sigma\le4o\,x^{1/2+\varepsilon}.
\]
The trivial character and retained partners assemble with the weights of \(G_\Lambda\). [Centered identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L200) · [Sum of surviving extra terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/SigALe.lean#L38)

## Exponent and common window

**G7. The geometric error implies a square-root scale.** Write \(n=|A|,\ u=|T|,\ v=|T_2|\), where \(T_2\subseteq A_0\), and put \(Q=umb,\ d_T=v/n\). The chain length is \(m\), the auxiliary rank is \(k\), and \(a_E\) is the size parameter. For the permissible data, after enlarging the lower threshold on \(x\),
\[
 G_\Lambda(x)\le x^{1/2+(e_D+e_L+7)\varepsilon}.
\]
The released family sets \(e_D=2,\ e_L=0\). [Geometric exponents](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean#L50) · [Pointwise conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L12)

*Proof.* Define \(G=G_\Lambda(x)-\Sigma,\ C_*=e_D+e_L+3\). The geometric estimate at each translation, G6, and the comparison from \(a_t/b\) to \(x\) give
\[
 Q\frac{d_T}{2}\bigl(G-4x^{1/2+\varepsilon}\bigr)
 \le x^{C_*\varepsilon} B+2Q/x .
\]
The evaluation-point comparison uses thin-scale, derivative, weight and size estimates on the host. Appendix D.6 identifies these inputs to the average. The four terms of \(B/Q\) are
\[
 \frac{a_E}{mb},\quad \frac{a_Em}{bk},\quad
 2\frac{n}{u}mx^\varepsilon,\quad
 \frac vu\frac{k}{n^2}x^{2\varepsilon}.
\]
The first and third account for the competing leading scales \(x/m\) and \(m\). The admissible ranks place \(m\) between \(\sqrt{x\delta_1}\) and \(2\sqrt{x\delta_1}\), where \(\delta_1=x^{-\varepsilon/8}\). Appendix D.7 bounds the four terms together by \(10x^{1/2+13\varepsilon/8}\), divides by \(d_T\ge x^{-\varepsilon}\), and absorbs \(26\le x^{3\varepsilon/8}\). Thus \(G\le x^{1/2+(C_*+3)\varepsilon}\). Restore \(\Sigma\) and absorb \(1+4o\le x^\varepsilon\) to obtain G7. [Averaging inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283) · [Exact error bracket](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L133) · [Scalar proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507)

{{figure:chain-balance.svg}}

**G8. One-sided bound on arbitrarily late windows.** For the given primitive \(\psi\), there exists \(\varepsilon_0>0\) such that, for each \(0<\varepsilon<\varepsilon_0\), there are arbitrarily large \(Z\) with
\[
 G_\Lambda(x)\le x^{1/2+9\varepsilon}
       \qquad (Z\le x\le Z^{3/2}).
\]
The ceiling includes the arithmetic restriction of Chapter 2.

*Proof.* Fix \(\varepsilon\) before choosing the family in G5. Its windows reach beyond any requested start. Let \(x_E,x_G,x_1\) respectively be thresholds for the arithmetic property, recovery of the geometric witness and the scalar estimate. Request a window starting beyond their maximum. For any \(x\) in it choose the geometric index, invoke G3 there and apply G7. The index may vary with \(x\); the level, family and exponent are fixed. Given \(1/2<\theta<\min(1,\beta)\), choose admissible \(\varepsilon<(\theta-1/2)/9\). The resulting windows give the strict exponent gap needed for a hypothetical zero with real part \(\beta>1/2\). [Common threshold](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L17) · [Passage to the criterion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean#L26)
