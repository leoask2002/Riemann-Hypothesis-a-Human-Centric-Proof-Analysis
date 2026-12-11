# From the common half-plane to the five public theorems

## 1. Where the independent reconstruction stands

The November 2026 release states five theorems about the Riemann zeta function and Dirichlet L-functions. Independent checkers have verified the released Lean proof. The historical question asks for a second derivation, with every substantive input either supplied by mathematics available before 20 November 2026 or proved by a new combination of those tools. This appendix supplies the final deduction under a precise hypothesis. Its proof does not supply that hypothesis.

**Hypothesis H.** For each integer N ≥ 1, each Dirichlet character χ modulo N and each complex s with Re(s) > ½, one has L(s,χ) ≠ 0, except for the principal character at s = 1. A character is extended by zero on integers not coprime to its modulus. The principal character is one on units. The exceptional point is a pole in the usual meromorphic convention.

**Theorem 1.** H implies the following five released statements, in their published order.

| Export | Mathematical statement |
| --- | --- |
| 1 | The Riemann hypothesis in the library's formulation. |
| 2 | If ζ(s) = 0, s ≠ 1 and s is not a strictly negative even integer, then Re(s) = ½. This spells out export 1. |
| 3 | Right-half-plane nonvanishing for every Dirichlet character, with the exception in H. |
| 4 | Every zero of every Dirichlet L-function in 0 < Re(s) < 1 has real part ½. |
| 5 | The same open-strip assertion for primitive characters. |

**What comes before H.** The reconstruction already derives H if, for each fixed primitive target ψ and arbitrarily small admissible ε > 0, arbitrarily large Z admit the prescribed bound Hψ(x) ≤ x^(½+9ε) for every x in [Z,Z^(3/2)]. Here Hψ is the fixed, centered, weighted prime-power sum specified in the analytic manuscript. The arithmetic and geometric estimates must concern compatible data at each x. Establishing that supply on common windows remains the central open proof obligation. The window estimate and H are different statements with different proofs.

**Reading the diagram.** A dotted boundary marks the unresolved supply. The solid implications on its right constitute the endpoint deduction. The graph audit in §6 tests the correspondence with the source independently of the mathematical derivation.

**Reading order.** Common window estimate → half-plane nonvanishing → transfer and reflection → five exports.

[Independent release checks](https://math.mit.edu/~drew/grh/) · [Five public statements and proof terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L12) · [Window inequality in the release](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L14-L28) · [Historical reconstruction register](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/issues/3#issuecomment-7576542372)

## 2. Transfer to the conductor and reflection

Write σ = Re(s). A character χ modulo N has a unique primitive inducer ψ of conductor f dividing N. Indeed decompose the units into their prime-power groups by the Chinese remainder theorem. On each group choose the smallest exponent through which the local character factors. Their product gives f, and surjectivity of unit reduction gives uniqueness. A conjugate character factors through exactly the same levels. At primes where the characters are nonzero their values are roots of unity.

**Lemma 2.1 (change of level).** Throughout σ > 0, away from a principal pole, χ and ψ have the same zeros with the same multiplicities.

> L(s,χ) = L(s,ψ) ∏(1 − ψ(p) p^(−s)), where p runs over primes dividing N and not f.

In σ > 1 expand each local geometric series absolutely. Unique factorization gives the Euler product, and comparison gives the formula. Analytic continuation then gives the identity. Since |ψ(p) p^(−s)| ≤ p^(−σ) < 1, each added factor is nonzero. Multiplication by a holomorphic unit preserves zero order. At σ = 0 the strict inequality can fail. For example the principal character modulo 2 introduces 1 − 2^(−s), which vanishes at s = 0.

**Lemma 2.2 (reflection).** For primitive ψ, a strip zero s gives a strip zero of L(1−s,ψ̄). For the parity a in {0,1} specified by ψ(−1) = (−1)^a, the completed function is

> Λ(s,ψ) = (f/π)^((s+a)/2) Γ((s+a)/2) L(s,ψ).

The functional equation is Λ(s,ψ) = Wψ Λ(1−s,ψ̄), with |Wψ| = 1. Both gamma arguments have positive real part in the open strip. The power and gamma factors are finite and nonzero there. A zero therefore reflects to the claimed zero. Section 3 proves the functional equation, including the conductor-one case. On units ψ̄ = ψ⁻¹, the convention in the released proof.

**Proof of exports 3–5.** Export 3 is H itself. If σ > ½, H excludes a strip zero of χ directly. If σ < ½, Lemma 2.1 transfers it to ψ and Lemma 2.2 reflects it to real part 1−σ > ½, contradicting H for ψ̄. Hence σ = ½. This proves export 4 and, by specialization, export 5. The Lean implementation also gives export 5 a separate direct proof using only the primitive reflection.

[Change of level, gamma factors and reflection in the released proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L7) · [Apostol's classical identities, DLMF §25.15](https://dlmf.nist.gov/25.15)

## 3. Why a primitive zero reflects

For f > 1 and primitive ψ put θψ(t) = Σ ψ(n) n^a exp(−πn²t/f), summing over all integers, t > 0. The term n = 0 vanishes. Define S(k) = Σ ψ(r) exp(2πikr/f) over residues r modulo f and τ = S(1). If k is a unit, substitution gives S(k) = ψ̄(k)τ. Otherwise put d = gcd(k,f) > 1. Some unit u ≡ 1 modulo f/d has ψ(u) ≠ 1, since otherwise ψ would descend to f/d. Multiplication by u leaves the additive phase unchanged, giving S(k) = 0. Thus the formula for S(k) holds for every k. Summing |S(k)|² over k gives f Σ |ψ(r)|² by the geometric sum for roots of unity. There are φ(f) units on both sides, so |τ|² = f.

**Poisson summation on residue classes.** For g(x) = x^a exp(−πtx²/f) periodize g modulo f. Its Fourier coefficient at k is ĝ(k/f)/f with the transform using exp(−2πixξ). The periodized series and its Fourier series converge absolutely and uniformly on a period by Gaussian decay. For a = 0 the transform is (f/t)^(½) exp(−πfξ²/t), as follows from the Gaussian integral and the differential equation obtained by integration by parts. For a = 1 multiply this transform by −ifξ/t by differentiation. Summing the resulting Fourier series against ψ on residue classes gives

> θψ(t) = Wψ t^(−a−½) θψ̄(1/t),    Wψ = i^(−a) τ/√f.

For σ > 1, termwise Mellin integration gives Λ(s,ψ) = ½ ∫ θψ(t)t^((s+a)/2) dt/t from zero to infinity. Absolute convergence follows by integrating the absolute values, yielding a constant times Σ n^(−σ). At infinity the integrand has Gaussian decay and at zero the transformation gives exponential decay in 1/t. The integral is therefore entire in s, locally uniformly with all derivatives. Substitute t ↦ 1/t to obtain the functional equation in §2.

**The gamma factor.** For Re(z) > 0 the beta integral with integer second argument gives Γ(z) = lim n! n^z/[z(z+1)⋯(z+n)]. Indeed integrate x^(z−1)(1−x/n)^n on [0,n], apply integration by parts and use domination by x^(Re(z)−1) exp(−x). Inverting the limit as a product yields

> 1/Γ(z) = z exp(γz) ∏ (1 + z/n) exp(−z/n),    n ≥ 1.

Here γ = lim (Σₖ₌₁ⁿ 1/k − log n). The logarithms of the tail factors are uniformly O(1/n²) on compact sets. Their product converges to a nonzero limit. The finite factors show the reciprocal vanishes precisely at the nonpositive integers, all simply, and 1/Γ(z) is asymptotic to z at zero. Equivalently one can take the product limit first and multiply the two finite limits to obtain one on the right half-plane.

[Kedlaya, MIT analytic number theory course, 2007, functional equations](https://kskedlaya.org/18.785/funceq2.pdf) · [Gamma product, DLMF §5.8](https://dlmf.nist.gov/5.8)

## 4. The zeta exports, including the edge of the strip

The primitive principal character has f = 1. Write θ(t) = Σ exp(−πn²t), summed over all integers. The Fourier calculation in §3 now gives θ(t) = t^(−½) θ(1/t). The constant term 1 changes the integral at zero. For σ > 1 integrate θ−1 against ½ t^(s/2) dt/t, split at t = 1, transform the lower part and integrate the two elementary powers. With Λζ(s) = π^(−s/2) Γ(s/2) ζ(s) the result is

> Λζ(s) = 1/(s−1) − 1/s + ½ ∫₁^∞ (θ(t)−1)[t^(s/2) + t^((1−s)/2)] dt/t.

The integral is entire by exponential decay. The rational part is invariant under s ↦ 1−s, proving Λζ(s) = Λζ(1−s) away from the displayed poles and then meromorphically. Its residues at 1 and 0 are 1 and −1. Since Γ(s/2) is asymptotic to 2/s, ζ(0) = −½. Dividing by Γ(s/2) gives a continuation with just the simple pole at 1. This also proves Lemma 2.2 for f = 1.

**Proof of exports 1 and 2.** At conductor one, H says ζ(t) ≠ 0 for Re(t) > ½ and t ≠ 1. Suppose ζ(s) = 0, s ≠ 1, and s is not strictly negative even. The preceding calculation excludes s = 0. If Re(s) < ½, then t = 1−s has Re(t) > ½ and t ≠ 1. By §3 the gamma factors are finite and nonzero both at s/2 and at t/2. Thus Λζ(s) = 0 forces ζ(t) = 0, contradicting H. H also excludes Re(s) > ½ directly. The only remaining real part is ½. The literal source terms for the two public statements both return the same proof.

**How the second source argument fits.** The public zeta terms use an equivalent, uncompleted formula, ζ(1−t) = 2(2π)^(−t) Γ(t) cos(πt/2) ζ(t). On Re(t) > ½ the power and gamma factors are nonzero; a cosine zero there requires a positive odd integer t. Its reflection gives s = 0 or a strictly negative even integer. The triple assembled for export 4 also includes a zeta argument. It uses the open-strip theorem at conductor one, the classical zero-free boundary on Re(s) ≥ 1 away from the pole, and the completed functional equation to the left. The projection for export 4 selects only the strip statement.

[Riemann's reflection formulas](https://dlmf.nist.gov/25.4) · [Source proof for the two zeta exports](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5) · [Construction of the triple](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Supplements/Kernels/MainTheorems.lean#L15)

## 5. A converse and a check on the quantifiers

**Theorem 2.** An open-strip assertion for every primitive character suffices to recover H. It suffices, equivalently, to prove nonvanishing on ½ < Re(s) < 1 of each finite product Pₘ(s) = ∏ L(s,χ*), indexed by all characters χ modulo m!, for every integer m ≥ 1. Here χ* is the primitive inducer and the same primitive function may occur across several products.

**The boundary at one.** Absolute convergence of the Euler product gives nonvanishing in σ > 1. For σ > 1 and real t, the product

> ζ(σ)^3 |L(σ+it,χ)|^4 |L(σ+2it,χ²)| is at least 1.

Expand the logarithm of the product prime by prime. At an unramified prime power with phase θ the numerator is 3 + 4 cos θ + cos(2θ) = 2(1+cos θ)² ≥ 0; a ramified prime power contributes 3. If L vanished at 1+it, its fourth power would be O((σ−1)^4). The cubic zeta pole has order three. Unless t = 0 and χ² is principal, the last factor stays bounded by continuation, a contradiction. For χ principal and t = 0, H already excludes this point.

It remains to consider real nonprincipal χ at 1. If L(1,χ) = 0, D(s) = ζ(s)L(s,χ) would be entire by §§2–4. In σ > 1 its coefficients b(n) = Σ_{d|n}χ(d) are nonnegative, and b(k²) ≥ 1. Indeed on prime powers the local sum is 1, the exponent plus one, or an alternating sum starting at 1; multiply across primes. The Taylor coefficients of D(2−z) at z = 0 are Σ b(n)n^(−2)(log n)^j/j!, by absolute convergence locally. Entireness makes its Taylor series finite in value at z = 3/2. Interchange the two nonnegative sums there to obtain Σ b(n)n^(−½) < ∞. Its square terms dominate Σ 1/k, a contradiction. This proves the boundary claim.

**Completion of the converse.** In ½ < σ < 1, transfer a putative zero to its primitive inducer using Lemma 2.1. The primitive strip assertion excludes it. The boundary argument covers σ ≥ 1 with the stated exception. For the product formulation, all factors are holomorphic in the open strip. Any fixed conductor f divides m! for some m, and the corresponding primitive character lifts to that level. A zero persists in that product. Conversely H excludes every factor zero. Reflection then proves the five assertions. The formulation still quantifies over unbounded levels and the whole indicated region.

[Garrett, 2015, positivity and nonvanishing at one](https://www-users.cse.umn.edu/~garrett/m/mfms/notes_2015-16/06b_ugly_nonvanishing.pdf) · [Kedlaya, real and complex characters](https://kskedlaya.org/ant/chap-lfunc.html)

## 6. An exhaustive audit of the conditional endpoint

In the pinned source allChi is a proof of UpperTheory.EveryCharacter, the proposition H. We retained its statement dependency and removed exactly the edge from its proof supplier, UpperTheory.FinalTheorems.everyCharacter. Starting at each export we followed prerequisites in the elaborated type and the proof body, recursively. The union contains 27 source-owned declarations in eight files and 41 directed pairs. Of the 41, seven occur only in a type, 27 only in a body and seven in both. Restricting every path to body edges gives 23 declarations and 31 pairs.

| Public conclusion | With type edges | Body paths only | Released proof term |
| --- | --- | --- | --- |
| Library RH | 6 | 6 | rhOfAll |
| Explicit ζ zeros | 7 | 6 | rhOfAll |
| Right half-plane | 5 | 2 | allChi |
| All strip zeros | 15 | 12 | claimAll.2.1 |
| Primitive strip zeros | 8 | 6 | critAll |

**Why the graph is larger than the argument.** Shore's separate extraction matches 36 directed pairs with the exact same type/body classification between the named declarations. Five further pairs lead to two shared auxiliary constants in Shore. Each is called _proof_1 and is assigned to its source owner in the larger projection. Three displayed dependencies on the definition of the zeta predicate and two on Claim.HalfPlane are explained this way. They supply no inference from one mathematical proposition to another. The replay identifies the names and the direction for each pair.

**What this closes.** All 25 declarations that occur in some but not all of the five full backward closures are accounted for in the endpoint portion. Its two other declarations are allChi and its statement. In the earlier frozen review, 13 of these 27 had no semantic assignment, nine had only an occurrence at an anchor and five were checked public wrappers. Its pair table had examples for eight of the 41. Every one of the other 806,976 declarations in the full union of 807,003 is reached from an export only through the removed proof edge. This localizes the shared work upstream without deciding how many distinct mathematical methods occur there.

**Reproducibility.** The companion Python program reads the two dependency extractions, checks the eight archived source digests and all 27 declaration locations, and emits every surviving pair. The older register counted 803,528 declarations without a semantic assignment. That is a count of graph records in that edition, with no conversion into a percentage of mathematics proved. No new Lean kernel run or new whole-method historical application is credited here. For the subsequent A21 reclassification, consult the accompanying historical register.

[Source-owner graph and extraction conventions](https://proofsandreasons.io/rh-graph.html) · [Shore's independent extraction, v0.2.1](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1) · [Exact public predicates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3-L16)
