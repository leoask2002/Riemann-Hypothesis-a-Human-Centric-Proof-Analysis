# From one half-plane to the five conclusions

Trace one putative zero. Let $\psi$ be the quartic character modulo $5$ with $\psi(2)=i$, and extend it to a character $\chi$ modulo $35$. Suppose $L(1/4+2i,\chi)=0$. The window argument rules out zeros **to the right** of the critical line for the primitive characters it treats. Our point is on the left, and its character has a redundant prime in the modulus. Three moves bring the point within reach of that argument. They also explain the shapes of the five public statements. [The five released proof terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4) · [The character and strip hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L10)

## First recover the half-plane for every character

Let $H$ say that whenever $N>0$, $\chi$ has modulus $N$, $\Re s>1/2$, and either $\chi$ is nonprincipal or $s\ne1$, one has $L(s,\chi)\ne0$. For a character induced by its primitive character $\psi$ of conductor $f\mid N$, the change-of-level identity multiplies $L(s,\psi)$ by finite Euler factors. For a relevant prime $p$ each factor has the form $1-\psi(p)p^{-s}$. Since $|\psi(p)|\le1$ and $p^{-\Re s}<1$ in positive real part, every factor is nonzero. For example, the extra factor for modulus $35$ is $1-i\,7^{-s}$, since $7\equiv2\bmod 5$. [Primitive-to-general half-plane transfer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/Imprimitive.lean#L5) · [Norm calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L12)

A nonzero primitive value multiplied by those nonzero factors gives a nonzero value at the original level. The change-of-level identity has its own condition at $s=1$. If $\chi$ is nonprincipal, its inducing primitive character must also be nonprincipal because inducing the principal character yields the principal character. The identity therefore applies at every pair covered by $H$. At $s=1$ a nonprincipal character is included. A principal character evaluated away from $1$ is included. It is the **combination** of the principal character and the point $1$ that the public statement exempts. This proves the first of the five claims we need to account for. [Exact disjunction in H](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L6) · [Transport of this disjunction to the conductor](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/Imprimitive.lean#L11)

## Carry a left-half-strip zero to the right

```mermaid
flowchart TD
    X["Alleged zero of chi at one quarter plus 2i, modulus 35"] -->|Remove one nonzero Euler factor| Y["Zero of primitive psi at the same point, modulus 5"]
    Y -->|Complete and apply the primitive functional equation| Z["Zero of inverse psi at three quarters minus 2i, modulus 5"]
    Z -->|Apply H on the right| C["Contradiction"]
```

**Read the arrows.** Descent changes the character and its modulus while preserving the point. Reflection changes the character to its inverse and sends $s$ to $1-s$, reversing the imaginary part. The last arrow calls $H$ at conductor $5$ and real part $3/4$. **Change the case.** Suppose the starting zero instead had real part $3/4$ at modulus $35$. Now $H$ already applies at the original character and point. Neither transformation is needed. [Conductor descent](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L23) · [Reflected character and final call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L67)

![The point one quarter plus two i reflects across the center to three quarters minus two i.](../figures/reflected-zero.svg)

**Read the coordinates.** The move changes both the real and imaginary parts. Pair the point on the right with the inverse primitive character at its conductor. In this drawing the full original modulus belongs only to the initial point.

Why is reflection legitimate? For a primitive character of either parity, the gamma factor multiplying $L(s,\psi)$ in the completed function is regular and nonzero inside the strip. In the even case, the real gamma factor is evaluated at $s$. In the odd case it is evaluated at $s+1$. Both arguments have positive real part. Thus a zero of $L$ gives a zero of the completion. The primitive functional equation transfers it to the completion of $\psi^{-1}$ at $1-s$. Its L-value there also vanishes. Inversion preserves primitivity and $1-s\ne1$ follows from $s\ne0$ inside the strip. Every premise of $H$ has now been recovered at the reflected point. [Parity and gamma factors](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L35) · [Functional equation on the inverse character](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L42)

For any zero with $0<\Re s<1$, split into three cases. Above $1/2$, $H$ gives the contradiction directly. At $1/2$ the result already holds. Below $1/2$, the preceding descent and reflection give the contradiction. A primitive character can enter the reflection step immediately. This yields both the primitive and unrestricted open-strip statements. The strict lower boundary matters. For the principal primitive character of modulus one, the factor $1-p^{-s}$ itself vanishes at $s=0$. Descent from a zero by removing that factor would then be invalid. [General strip split](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L59) · [Independent primitive strip wrapper](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/CritLine.lean#L11)

## Match each output to its exact scope

```mermaid
flowchart TD
    H["H for every positive modulus"] --> R["Output 1 · right-half-plane nonvanishing"]
    H --> P["Output 2 · primitive open-strip zeros on the line"]
    H --> A["Output 3 · all-character open-strip zeros on the line"]
    H --> One["Specialize to the character modulo one"]
    One --> Z["Reflect zeta, checking trivial zeros and the pole"]
    Z --> Four["Output 4 · Mathlib RiemannHypothesis"]
    Z --> Five["Output 5 · explicit zeta zeros-on-line statement"]
```

**Read the arrows.** All five claims use the same right-half-plane assertion $H$. The two open-strip conclusions have different primitivity hypotheses. The two ζ outputs are two formulations with the same proof term, `rhOfAll`. **Change the case.** Would the unrestricted Dirichlet open-strip statement alone dispose of an alleged ζ zero at real part $-1$? That point lies outside its hypotheses. The ζ route uses the modulus-one half-plane and the ζ functional equation to cover it. [Public names and proofs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4) · [Modulus-one specialization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/CritLine.lean#L29)

For the ζ deduction assume $\zeta(s)=0$, $s\ne1$, and $s$ is none of $-2,-4,-6,\ldots$. The cases on and to the right of the line are immediate from the hypothesis and $H$. On the left set $t=1-s$. Then $\Re t>1/2$. Since $\zeta(0)=-1/2$, we have $s\ne0$ and hence $t\ne1$. The modulus-one case of $H$ gives $\zeta(t)\ne0$. The functional equation reads

$$
\zeta(1-t)=2(2\pi)^{-t}\Gamma(t)\cos(\pi t/2)\zeta(t).
$$

The power is nonzero and the gamma factor is nonzero in this range. If the cosine vanished, $t$ would be an odd integer and $s=1-t$ an even integer. A positive even integer cannot lie to the left of $1/2$, zero has already been ruled out, and all negative even integers were excluded in the statement. All factors on the right are therefore nonzero, contradicting $\zeta(s)=0$. At the true trivial zero $s=-6$, the reflected point is $7$ and the cosine does vanish. This single test locates the need for the trivial-zero exception in the proof. [Exact ζ statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3) · [ζ reflection, zero and the cosine](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5)

To reconstruct the final deduction from memory, write three pairs of labels on paper: **primitive / induced**, **left / right**, **open strip / ζ exclusions**. Recover the finite-product inequality for the first pair, the inverse character and reflected point for the second, and the possible cosine zeros for the third. These are the three mathematical reasons that the common half-plane input gives all five stated outputs. [Five statements and independent comparison record](https://math.mit.edu/~drew/grh/)

**Follow the derivation further.** Open the detailed endpoint derivation for both uses of conductor descent and the ζ multiplier. Detailed derivation (workspace edition)
