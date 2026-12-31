# From the five conclusions back to right half-plane nonvanishing

## Scope and reading order

This reading covers the 25 declarations in `endpoints.csv`, comprising seven proposition definitions and eighteen theorems. It follows the statements and proof bodies in the original Lean sources. It takes `allChi` and imported mathematical facts as inputs. The proof of `allChi` is outside this review. No fresh kernel check was run.

Line numbers below refer to these files under `src/`.

| Key | File |
| --- | --- |
| M | `Main.lean` |
| S | `Statements.lean` |
| K | `Supplements/Kernels/MainTheorems.lean` |
| E | `Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean` |
| H | `Development/AutomorphicArithmetic/CharacterBoxes/HalfPlane.lean` |
| C | `Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean` |
| V | `Formalism/GammaFactorNonvanishing/CritLine.lean` |
| R | `Formalism/GammaFactorNonvanishing/RhOfRight.lean` |

Write $s\in\mathbb C$, $\sigma=\Re(s)$ and $t=1-s$, so $\Re(t)=1-\sigma$. For the four propositions below, each character ranges over complex Dirichlet characters of any nonzero natural modulus $N$. Let $L$ denote the ordinary function and $\Lambda$ the completed function. A zero of one will require justification before it can be used as a zero of the other.

## What each root requires

| ID and location | Declaration | Required conclusion | Supplied term |
| --- | --- | --- | --- |
| 1022210 · M 4 | `riemannHypothesis` | Imported `RiemannHypothesis` | `rhOfAll` |
| 1022211 · M 6 | `riemannZeta_eq_zero_re` | The explicit zeta statement Z | `rhOfAll` |
| 1022212 · M 8 | `LFunction_ne_zero_of_half_lt_re` | Right half-plane nonvanishing H | `allChi` |
| 1022213 · M 10 | `LFunction_eq_zero_re` | Open strip conclusion D | `claimAll.2.1` |
| 1022214 · M 12 | `LFunction_eq_zero_re_of_isPrimitive` | Primitive open strip conclusion P | `critAll` |

| Public definition | Other definition in the inventory | Conditions and conclusion |
| --- | --- | --- |
| 1063432 · S 3–4 · `RiemannZetaZerosOnLine` | 514615 · H 9–10 · `Claim.Zeta` | Z. A zero of $\zeta(s)$ with $s\ne-2(n+1)$ for every natural $n$ and $s\ne1$ satisfies $\sigma=1/2$. |
| 1063433 · S 6–8 · `DirichletLNonvanishingRightOfHalf` | 514613 · H 3–4 · `Claim.HalfPlane` | H. If $\sigma>1/2$ and $(\chi\ne1\lor s\ne1)$, then $L(\chi,s)\ne0$. |
| 1063434 · S 10–12 · `DirichletLZerosOnLine` | 514614 · H 6–7 · `Claim.Strip` | D. If $0<\sigma<1$ and $L(\chi,s)=0$, then $\sigma=1/2$. |
| 1063435 · S 14–16 · `PrimitiveDirichletLZerosOnLine` | — | P. Assume $\chi$ primitive before quantifying over $s$. The remaining hypotheses and conclusion are those of D. |

The external input at K 7 is `allChi` of type `UpperTheory.EveryCharacter`. Unfolding E 13–14 gives H, including the guard $(\chi\ne1\lor s\ne1)$. Thus H addresses $s=1$ for nonprincipal characters and makes no demand on the principal character at $1$. Each internal use of H below supplies the second alternative. The direct export at M 8 retains the full disjunction.

## Three compositions

| ID and location | Declaration | Construction and consumer |
| --- | --- | --- |
| 1063437 · K 9 | `rhOfAll` | Apply `Formalism.VW.rh_of_every` to `allChi`. M 4 and M 6 accept this same proof without an intervening equivalence theorem. |
| 1063438 · K 11–13 | `critAll` | Supply `allChi`, then $N,\chi$, primitivity, $s$, both strict bounds and the zero to `Formalism.VW.critLine`. This gives P for M 12. |
| 1063439 · K 15–16 | `claimAll` | Form $\mathrm H\land(\mathrm D\land\mathrm Z)$ from `allChi`, `Claim.strip allChi` and `Claim.zeta allChi`. The second projection followed by the first gives D at M 10. |

The third component of `claimAll` is a second derivation of Z. Its presence explains why the zeta argument in C occurs in the dependencies of the general strip export. The projection selects only D. Neither RH export selects this Z component. Likewise P follows logically by restricting D, but K 11–13 uses a separate primitive proof. The source distinguishes these routes even where their conclusions coincide.

## Both RH exports

**719873 · V 29–32 · `Formalism.VW.rh_of_every`.** To feed `Formalism.VW.rh_of_right`, fix $s$ with $\sigma>1/2$ and $s\ne1$. Use H at modulus one and the principal character. The guard follows from $s\ne1$. Rewriting by `LFunction_modOne_eq` produces $\zeta(s)\ne0$. Passing this whole restricted assertion to the next result gives RH, consumed at K 9.

**719874 · R 5–62 · `Formalism.VW.rh_of_right`.** The only supplied hypothesis here is that $\zeta(u)\ne0$ for $\Re(u)>1/2$ and $u\ne1$. Take a zero under the exclusions of Z and split $\sigma$ against $1/2$ (R 6–9). Equality finishes immediately. On the right, apply the hypothesis at $s$ using the stipulated $s\ne1$ (R 61–62). The entire left half-plane requires the following steps, with no lower bound on $\sigma$.

1. **Domain of reflection, R 10–30.** The value of $\zeta(0)$ excludes $s=0$. Thus $t\ne1$, and $\Re(t)>1/2$ excludes $t=-n$ for every natural $n$, including zero. These are the input checks for `riemannZeta_one_sub` at $t$. Since $1-t=s$ and $\zeta(s)=0$, the identity becomes
   $$
   0 = 2(2\pi)^{-t}\,\Gamma(t)\cos(\pi t/2)\,\zeta(t).
   $$
   The supplied hypothesis already excludes a zero of $\zeta(t)$.
2. **Scalar and gamma factors, R 10 and 31–33.** The complex base $2\pi$ is nonzero, hence its complex power is nonzero. The ordinary gamma factor is nonzero because $\Re(t)>0$.
3. **Cosine factor, R 34–59.** A zero would give $t=2k+1$ for an integer $k$ after cancelling $\pi\ne0$. Thus $s=-2k$. A negative $k$ forces $\sigma\ge2$, contradicting $\sigma<1/2$. Zero $k$ forces $s=0$. For positive $k$, Lean takes the natural witness `(k - 1).toNat` and checks its cast, obtaining exactly the excluded $-2(n+1)$.
4. **Contradiction, R 60.** Multiply the four nonvanishing facts and apply the result to the reversed equality. This eliminates the left case and completes the proof supplied to V 30.

## The general open strip export

**514585 · C 59–73 · `Claim.strip`.** H and a zero in the open strip imply D. The strict bounds give $s\ne1$ and $s\ne0$. Trichotomy gives the answer at equality. On the right H contradicts the original zero using $s\ne1$. On the left set $d=\operatorname{cond}(\chi)$ and $\psi=\chi^*$, the primitive character of modulus $d$. Install the instance $d\ne0$ from `χ.conductor_ne_zero` (C 66). First descend the zero to $\psi$ at $s$ (C 67), then reflect it to $\psi^{-1}$ at $t$ using the primitivity of $\psi$ (C 68). Now $\Re(t)>1/2$ and $t\ne1$ by $s\ne0$. H at modulus $d$ contradicts this reflected zero (C 69–71). The downstream consumers are K 16 and C 82.

**514582 · C 23–33 · `Claim.prim_zero`.** The theorem takes $N\ne0$, $d\ne0$, both strict strip bounds and $L(\chi,s)=0$. Since $s\ne1$, apply `LFunction_changeLevel` to $d\mid N$ and $\psi$. Identify the induced character with $\chi$ and insert its zero. In the reversed equality, the primitive $L$-value times the finite Euler correction is zero. The first possibility yields $L(\psi,s)=0$ as needed at C 67. A zero correction would supply a vanishing individual factor, whose prime is certified by membership in the prime factors. C 33 excludes this via the following bound. No division by the correction is needed.

**514581 · C 7–21 · `Claim.factor_ne_zero`.** For any character $\psi$ of modulus $M$, any prime $p$, and $\sigma>0$,
$$
\left|\psi(p)p^{-s}\right|\le p^{-\sigma}<1.
$$
The norm formula for the complex power uses $p>0$. The strict inequality uses $p>1$ and $-\sigma<0$, and the weak bound uses $|\psi(p)|\le1$. Vanishing of $1-\psi(p)p^{-s}$ would give a product of norm one. This argument also allows $\psi(p)=0$ and requires no `NeZero M` instance.

**514583 · C 35–40 · `Claim.gamma_ne_zero`.** Given a character $\varphi$ of nonzero modulus $M$ and $\Re(u)>0$, parity rewrites its gamma factor to $\Gamma_{\mathbb R}(u)$ in the even case and $\Gamma_{\mathbb R}(u+1)$ in the odd case. Positivity of the relevant real part proves nonvanishing, used at C 51.

**514584 · C 42–57 · `Claim.prim_reflect`.** A primitive character $\psi$ of nonzero modulus, $0<\sigma<1$ and $L(\psi,s)=0$ yield $L(\psi^{-1},t)=0$ for C 68. This lemma needs no H and no comparison with $1/2$.

1. C 45–47 obtain $s\ne0$ and $t\ne0$ using the positive real parts. These are the separate permissions to use the two completed quotients.
2. C 48–51 write $L(\psi,s)=\Lambda(\psi,s)/\gamma_\psi(s)$. Lean's `div_eq_zero_iff` allows a zero denominator as well as a zero numerator. C 51 excludes the denominator case, giving $\Lambda(\psi,s)=0$.
3. C 52–55 transfer primitivity to $\psi^{-1}$ by invariance of the conductor. Use the completed functional equation **for the inverse** at $s$. Double inversion leaves a multiple of $\Lambda(\psi,s)$, so $\Lambda(\psi^{-1},t)=0$. The multiplier need not be cancelled.
4. C 56–57 rewrite the ordinary function at $t$ and use `zero_div`. This direction needs no separate nonvanishing argument for the reflected gamma factor.

## The separate primitive export

**719871 · V 6–9 · `Formalism.VW.gammaFactor_ne_zero`.** The same parity argument as C 35–40 proves gamma-factor nonvanishing for $\sigma>0$. This declaration omits the `NeZero N` assumption. Its consumer V 21 has a nonzero modulus available.

**719872 · V 11–27 · `Formalism.VW.critLine`.** Assume H, $N\ne0$, a primitive $\chi$, both strict strip bounds and an ordinary zero. V 13–16 derive $s\ne0$ and $s\ne1$, assume $\sigma\ne1/2$ and split into strict alternatives. On the right H at $s$ gives the contradiction (V 27). On the left V 17–23 establish inverse primitivity and carry out the completed quotient and inverse functional equation steps inside this proof. V 24 derives $t\ne0$ from $s\ne1$. V 25 applies H at the original modulus $N$ to $\chi^{-1}$ at $t$, using $\Re(t)>1/2$ and $t\ne1$ from $s\ne0$. V 26 supplies the conflicting ordinary zero by the reflected quotient and `zero_div`. The result goes to K 13. No conductor descent or invocation of `Claim.prim_reflect` occurs on this route.

## The other zeta argument inside the conjunction

**514586 · C 75–100 · `Claim.zeta`.** H yields Z for K 16. For a zero satisfying the two exclusions, $\zeta(0)\ne0$ first gives $s\ne0$. The split here is at $0$ and $1$.

- **$0<\sigma<1$, C 78–82.** Convert a zeta zero to an ordinary zero of the principal character of modulus one using `LFunction_modOne_eq`. Apply `Claim.strip h`. This is where H enters this proof.
- **$\sigma\ge1$, C 83.** Use the imported `riemannZeta_ne_zero_of_one_le_re` directly.
- **$\sigma\le0$, C 84–100.** A zero of $\Gamma_{\mathbb R}(s)$ would force $s=-2n$. The case $n=0$ violates $s\ne0$ and a successor violates the trivial-zero exclusion. With $s\ne0$ one can use the ordinary zeta quotient and discard its zero-denominator alternative, yielding a completed zero. Since $\Re(t)\ge1$, also $t\ne0$. Rewrite the quotient at $t$, apply `completedRiemannZeta_one_sub` and use `zero_div` to obtain $\zeta(t)=0$. The same imported nonvanishing result rules this out even on the boundary $\Re(t)=1$.

C 76 binds the hypothesis $s\ne1$ but does not use it. The imported bound at C 83 includes the entire line $\sigma=1$. In contrast R 62 uses this hypothesis directly. The two zeta arguments also make opposite uses of the modulus-one identity, converting nonvanishing to zeta nonvanishing in V and a zeta zero to a character zero in C. These differences and the extra component of `claimAll` explain the apparent mismatches between the listed dependencies and the five conclusions. No unsupported implication was found within the stated boundary.
