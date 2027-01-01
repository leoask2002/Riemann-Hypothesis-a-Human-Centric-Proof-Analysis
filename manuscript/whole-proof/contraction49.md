# What survives a second reduction of the powered pairing?

The [comparison table](contraction49-uses.csv) covers K01–K07 from [the four-file inventory](receipts/focus48.csv). The [target](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L11-L50) is body 203027. Its [caller](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L62-L130) uses the quotient polynomial at line 125 to give divisibility witnesses coefficient by coefficient. The caller supplies the **first** component of [key3Ord](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L222-L224). The minor supplies the second. This distinction matters for the [J20 dependency check](j20-review.md).

## Applied uses before the target

There are eight whole local uses and seven constituents. Five steps have a first whole use and three have a second recorded use. No second derivation is certified independent. Source dates denote [the pinned Mathlib snapshot](https://github.com/leanprover-community/mathlib4/commit/0df444a360eaa60ab8c11dca51a86af692955474). Names follow file headers, which establish attribution at file level only. Each row links the actual inference and its application.

| Step | Whole | What the comparisons show |
|---|---:|---|
| K01 | 1 | The p-adic approximation proof converts divisibility to vanishing, kills the generator and its multiple in a Bézout identity, then uses the survivor to prove divisibility. The two geometric sums kill only the generator. |
| K02 | 1 | Fix the ith CRT quotient. Its kernel contains the complement used to construct the ith selector and every selector with another index. These are precisely the two sets of zeros. Killing an entire matrix of entries in the spanning argument tests only one side. |
| K03 | 2 | CRT projection and Lagrange evaluation isolate one summand under a ring map. Both normalize the surviving multiplier to one. |
| K04 | 2 | Witt Frobenius discards a multiple of p. Arithmetic Frobenius takes an error in the kernel to zero and descends a power identity to the quotient. |
| K05 | 2 | Subfield descent and the general linear group both transport an inverse product entrywise. They use the same matrix multiplication lemma. |
| K06 | 0 | Gram and Gauss sums exchange indices inside a pairing. Neither performs the preceding quotient and power rewrites as part of that calculation. |
| K07 | 0 | CRT pulls back a prescribed residue after subtraction. Smith coordinates give divisibility of a lone term directly. Neither proof kills the survivor and then pulls the resulting vanishing back to divisibility. |

**K01 sensitivity.** The Bézout multiple plays the role of the killed scalar. Requiring the specific ramified square relation removes K01, leaving four first uses and three second uses. The CRT construction appears at three successive steps and receives no credit for the completed contraction. These comparisons supply no joint witness for G31 or J20. The tests below concern mathematical strength, separately from historical priority.

## A correction term valid with zero divisors

Write $q=p^e$, $B=N'$, $M_{ia}^q=B_{ia}+w^2T_{ia}$ and $BN=I$. Take the original hypotheses $p$ prime, $w^2=p$, $w\mid u_i$ for $i>0$ and $w\mid v_0$ in a commutative ring. Put $J=Nv$ and $S=\sum_a(\sum_i u_iM_{ia})^qJ_a$. Then

$$
 S\equiv\sum_i u_i^q v_i+w^2u_0^q\sum_a T_{0a}J_a\pmod{w^3}.
$$

For $q>1$, every mixed multinomial coefficient of a $q$th power is divisible by $p$, by comparing coefficients after Frobenius in the polynomial ring over $\mathbf F_p$. Every mixed term here contains some $u_i$ with $i>0$. Thus it belongs to $(pw)=(w^3)$. For $q=1$ there are no mixed terms. Substitute the given power equations in the pure terms. The $B$ contribution contracts by $BN=I$, and every $w^2 T$ contribution with $i>0$ has a further factor of $w$. This also proves independence of the displayed residue from choices of $T$ without dividing by $w$.

The diagonal term retains **all** indices for $q=1,2$. Even $v_0=0$ need not force a third factor of $w$. Take $M=I$, $B=I+p E_{01}$, $N=I-p E_{01}$, $u=(1,0)$ and $v=(0,1)$. Then $S=-p$ for every $q$, of order two in a ramified DVR with uniformizer $w$. Taking $v=(w,1)$ instead gives $w-p$, of order one.

## Repetition in the actual polynomial frames

Use the [DVR and uniformizer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L9-L17), [prime bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L65-L65) and [positive segment distance](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/NormalWeightCovectorZero.lean#L67-L78) of the caller. Thus $q\ge p\ge5$. By [the weights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/FrobeniusPaths/LiftSubstitutionCoeffDivisible.lean#L245-L246) and [Boolean labels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L224-L226), the two sets of variables are distinct. Write $u=(X_0,wX_1,\ldots)$ and $v=(wZ_0,Z_1,\ldots)$. Let $H=X_0^qZ_0$, the [designated polynomial](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/NormalWeightCovectorZero.lean#L61-L62). The [earlier order calculation](g31.md) gives $S\equiv wH\bmod w^2$. The next residue is

$$
 \overline{(S-wH)/w^2}
 =X_0^q\sum_{j>0}\overline{(TN)_{0j}}\,Z_j.
$$

Indeed the discarded diagonal terms contain $w^q$ and the correction at $j=0$ contains $w^3$. Here division is legitimate in the DVR polynomial ring. Its least coefficient valuation $\nu$ is additive on products, since reductions of primitive polynomials multiply in a domain. The [coefficient predicate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L338-L352) reads these lower bounds after the injective fraction-field map.

Set $\alpha=\nu(S/w-H)\ge1$. For **every** positive integer $r$, the powered difference has exact order

$$
 \nu\big(S^r-(wH)^r\big)=r+\alpha+2v_p(r).
$$

Equality for $\alpha=\infty$ is immediate. Otherwise factor out $w^r$ and expand $(H+(S/w-H))^r$. The linear term has order $\alpha+2v_p(r)$ because $w^2=p$, integers prime to $p$ are units, and $\nu(H)=0$. The term of index $j\ge2$ exceeds this by at least
$(j-1)\alpha-2v_p(j)$ using $j\binom rj=r\binom{r-1}{j-1}$. This is positive. For $v_p(j)=t\ge1$ use $j\ge5^t>2t+1$. Thus the least term cannot cancel.

For $m\ge1$ consider two [invertible](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L323-L323) frames at the **same** position. The [Witt maps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/FrobeniusPaths/LiftSubstitutionCoeffDivisible.lean#L91-L91) fix integer scalars.

* At $g=I$, $S=wH+w^q\sum_{j>0}X_j^q Z_j$, so $\alpha=q-1$.
* At $g=I-pE_{01}$, $g^{-1}=I+pE_{01}$ and $M=B=I+pE_{01}$. We can take $T=(p^{q-1}-1)E_{01}$ and $N=g$. The new residue is $-X_0^qZ_1$, so $\alpha=1$.

These frames even have identical reduction modulo $p$. Transferring the identity frame's extra $q-2$ orders to every frame would fail. The [actual power application](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/NormalWeightCovectorZero.lean#L97-L118) requests the stronger expansion at the identity and an order bound in general. The test preserves that distinction. A sharp local estimate still lacks the nonvanishing and both costs on one repeated global construction needed at [G31](g31.md).

## Boundary tests and replay

The small primes lie outside the caller. They matter for any attempted extension of the binomial argument. At $p=2$, $H=1$, error $w$ and $r=2$, the quadratic term wins with order two. With error $w^2$ the tied terms give $(1+2)^2-1=8$ of order six instead of four. At $p=3$ take the unramified quadratic extension containing $i^2=-1$, then adjoin $w^2=3$. With error $iw$, $(1+iw)^3-1=-9$ has order four instead of three. These examples test the powering lemma for general perturbations.

Run [contraction49.py](contraction49.py) with Python 3 and assertions enabled. It checks 1,536 two-dimensional contractions in $(\mathbb Z/p^2)[w]/(w^2-p)$ for $p=2,3,5,7$ and $e=0,1,2$. It enumerates the ideals, constructs and checks inverse products, and compares the unexpanded expression to the correction formula. Separately it expands every coefficient of the powered difference for 198 cases in the two frames at $m=1$, with $(p,q)=(5,5),(5,25),(7,7)$ and $1\le r\le p^2$. It also checks the three small-prime examples. The general deductions above are paper proofs. No Lean replay or universal historical inference is claimed.
