# Independent inventory of four Lean files

The companion [CSV](blind48.csv) records 147 operations and specification clauses at revision `40e56bab026552e089d7afcfeff08d2defb9c005` of `rh-lean`. I read all 780 lines of the four source files, then checked selected imported definitions and immediate uses in Lean source at that revision. The inventory is independent of study records and commit history.

| Key range | Source basename | Lines | Declarations | Rows | Role |
|---|---|---:|---:|---:|---|
| F01–F39 | FPropGKU.lean | 173 | 11 | 39 | Ten helpers and the conditional proof of PropGK |
| S01–S45 | SChain.lean | 252 | 33 | 45 | Definitions of propositions |
| T01–T24 | TieGlobal.lean | 127 | 13 | 24 | Encodings, compatibility requirements and one projection theorem |
| K01–K39 | KeyMinorDvd.lean | 228 | 8 | 39 | Two polynomial divisibility arguments and their applications |

## Reading the rows

The file field is repository-relative. The first and last lines are one-based and inclusive. Each row inherits the enclosing declaration and its section variables. The inputs column isolates the hypotheses used in that step. The operation column gives the transformation and result. A consumer may be a local proof line, a containing contract, or a named use or proof elsewhere. Bare line numbers refer to the current source. A condition distinguishes side conditions, quantifier scope and unused strength.

| Kind | Count | Interpretation |
|---|---:|---|
| derive | 42 | Local inference, including short supporting identities |
| choice | 12 | Selection or construction of witnesses inside a proof |
| compose | 22 | Application combining earlier results or transporting their outputs |
| construct | 9 | Definition of data or a map, including a supplied instance |
| forward | 2 | Direct projection or specialization |
| contract | 35 | Required equalities, bounds or other joint conditions |
| witness | 8 | Existential requirements in definitions |
| statement | 17 | Implication, equivalence or eventual conclusion specified as a proposition |

These are inventory counts. They do not measure independent theorems or establish relevance to any single final proof. The last three kinds account for 60 specification rows. The other 87 include low-level identities and the two forwarding rows. The choices in the tables include explicit constructions as well as eliminations of existentials. Some compositions contain further witnesses, such as the quotient polynomial in K21. Overlapping spans in F27 and F35 preserve both the nested arguments and the enclosing application. Repeated proofs in the two key applications retain separate spans. Rewrites, casts and rearrangements are grouped with the inference they implement.

## F — order of choices and the two applications of the uniform bound

The conclusion is the proposition in `UnitaryThreeGroups/KatoUse.lean` lines 36–42. Under `NumberU3U_s` and `OneCharU_s`, every number field K admits natural constants c₅ and A. For every e ≥ 1, nonzero natural N, subgroup H of the units modulo N and prime p avoiding 30 N abs(discr K), one integer NN ≠ 0 satisfies

```
log abs(NN) ≤ c₅ · φ(H.index) · (N(e+1))^A · log p.
```

For every characteristic-zero algebraic closure Ω of ℚ with K-algebra structure, prime l ≠ p and coefficient datum c, the existence of a GD character in the exact-kernel orbit implies that every member has Vlen ≠ ⊤ and that the sum of Vn is at most twice padicValInt l NN. In the branch where K fails the degree-two and totally complex conjunction, GD is impossible by its quad and imag fields. Taking NN = 1 is valid even if the orbit itself is nonempty.

For the other branch, F21 fixes the constants before the local data. F24–F28 fix w over p and NN before Ω, l, c or the GD witness. Put q = normV w. The norm divides a power of p, so q represents a unit modulo N. For the complex exact-kernel index set, the values χ(q)⁻¹ are roots of unity permuted by every complex field automorphism. The set can be empty. Its cardinal is bounded by φ(H.index), with equality in the realized case by `HeightAndVanishing/OrbFacts.lean` lines 17–20. An equivalence with the coefficient orbit is only needed after ψ₀ is supplied. Surjectivity uses a power of ψ₀ and reflection of its kernel under the coefficient embedding.

The exact two assumptions appear in `DenseThresholdCases/NumberU3US.lean` lines 30–59. In both uses of hD, ρ is a three-dimensional representation over Qbar l and the alternatives are `Adm3U_s ι e N ρ` and `Adm2A ι e (N * (discr K).natAbs) ρ`. Uniqueness up to RepIso is required separately within each index. The GD witness supplies l ≠ 2. The common choices of ι, B and σ are made once. The two Frobenius evaluations are at σ, but the test for ρ uses σ⁻¹. Writing z = (Eψ)(q)⁻¹, the target is the image under ι⁻¹ of q^(−e)z + 1 + q^e z⁻¹.

1. F34 uses a constant family of singletons for each arbitrary admissible ρ. The exclusion clause at Eψ gives the universal hypothesis for hOne.
2. F35–F37 choose the finite families returned by hOne and transport them along E⁻¹. The joint product inequality applies to that family once. Nonvanishing makes both logarithmic product expansions valid. Since vl is negative log base l, the inequality reverses on negation. F39 reindexes by E and keeps the common factor 2.

## S and T — conditions that travel with the data

In S25, S28, S30 and S40 the two expressions for a fixed u are

```
J(u) = ∑ j ∈ Fin m, (1/f) ∑ ρ ∈ Fin f, log(D0.w u j ρ)
A(u) = D0.Main u + C.cDiv · D0.nT · D0.a · D0.La
       + C.cDiv · m · (D0.B0 + D0.Nc) · D0.x^(C.eDiv · D0.ε) + D0.LoP C.
```

The visible-data completion asks for Unit fibers and three zeroed barred fields. SizesTextAt instead requires etaBar = x⁻¹ for its own input model. The model statements do not supply every premise of ChainCoreOfTop. In particular, the two log bounds do not include the separate ASK upper bound. The proofs named PChain in the CSV are in `Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean`. Its lines 28–79 illustrate the separate losses eD+eL+3 in reduced data and eD+eL+6 in growth.

ChainInputs binds K, cHH, eK and CL at one x. Several eventual statements bind them outside the universal quantifier on x. The weak logarithmic derivative version replaces CL by x^ε/log x. ChainEpsG and ChainEpsHalfPlane have no explicit ε > 0 input. PChain lines 692–716 extract positivity from a core and use a separate case when the exponent reaches 1. SChain defines these implications, including the conditional RH propositions. It supplies no proof of those implications.

The reversed sign order in gcode agrees with recOf. The weight relation in TieArith is conditional on matching codes. Its derivative condition quantifies over every nonzero modulus and every primitive character satisfying the indicated identities. It makes no choice of conductor. ChainTied fixes one base index and an indexed family of selected points with dependent Word fibers. In T24 the four compatibility proofs are discarded. The retained twelve conditions become ChainCore after inserting the separately assumed HostFacts at the base index. Another consumer, `Development/AutomorphicArithmetic/PrimitiveCosets/LevelGmLeOnFamilyScales.lean` lines 13–26, uses parts of TieArith directly. Dropping a conjunct locally does not make it redundant everywhere.

## K — two distinct cancellations

K10 and K27 share the hypotheses from lines 62–66 and 157–161. X is a Loc, p = X.p is prime, O is a commutative domain and DVR with a WF p X.n′ algebra structure, S is a UniformizedDVR satisfying S.SqP, and D1num means p prime, p ≥ 5, n′ ≥ 2 and n′ even. The indices j and i range over segments and positions within the chosen segment. The square matrix g of size X.m+1 over WF p X.n′ has unit determinant. K27 permits every c in Fin(X.m+1).

Both generic lemmas work in a commutative ring A. Write r = p^e and reduce modulo w with w² = p. Now p = 0 in the quotient. The hypothesis M(b,a)^r = N′(b,a)+pT gives the powered-entry equality there. The calculation uses only row zero. It never needs a general identity for a power of a sum.

- In K01–K07 the collapsed vector row is paired with v through N. Reordering gives u(0)^r times the sum over b of v(b)(N′N)(0,b), hence u(0)^r v(0) = 0.
- In K23–K26 both vector rows collapse. The terms of the minor are u′(0)u(0)^r times the same product N′(0,c)N′(0,0) in opposite orders. Commutativity suffices.

In each application first apply frobCong between s0 and s0+d. The position s1 can be smaller than s0. Reduce the Frobenius indices modulo n′ only after obtaining the congruence with exponent p^d. Pass through the integral coefficient ring, choose the quotient Q, then use Q.coeff at each monomial after extending scalars. This proves divisibility by at least one power. K38 restricts the minor bound to successor columns. K39 invokes an existing result whose identity formulas come from `CoarseMultiplicity/KeyOne.lean` lines 129–131.

## Independent checks and limits

- Parsed the CSV and checked 147 unique keys, ten populated fields, numeric inclusive spans, declaration membership and representation of all 65 source declarations. The spans cover all nonblank declaration and proof lines. Imports, options, namespace scaffolding and section variables are context.
- For N from 1 through 24, enumerated homomorphisms of the unit group into roots of order φ(N) by extending along cyclic cosets. Checked multiplicativity of 180 characters, sizes and power descriptions of 101 realized kernel classes, and 376 power permutations. This tests the finite character identities only.
- For (p,w,n) equal to (2,4,14), (3,3,6), (5,5,10) and (7,7,14), worked in ℤ/n with w² = p and gcd(w,n) = p. Enumerated 27,360 invertible two-by-two matrices N′ with entries a,b,c,d in row order. Took N its inverse, M = N′ + p times the matrix with rows (1,2),(3,4), u = (a+c+1,w(b+d+1)), v = (w(a+c+1),b+d+1), u′ = (d+a+2,w(b+c+3)). For e = 0,1,2 checked the entry congruences and divisibility of both expressions with minor column 1. All 82,080 cases passed. The contraction was nonzero in 38,226 and the minor in 37,440. These tests address the generic ring lemmas.
- With moduli f from 1 to 20, 0 ≤ s0 < f and 0 ≤ d ≤ 3f, checked the remainder and distance arithmetic, including 3,990 cases with s1 < s0. The check concerns integer indices only.

This was a source review with finite consistency checks. I did not rerun Lean or independently prove imported theorems. No inference about an unconditional proof of RH follows from the inventory.
