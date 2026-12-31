# Exactly when restriction loses a class

This refines the [one-field test for G17 and J16](host-transfer.md). There is **no loss at any even weight**. At each odd weight the strict kernel at two has length either zero or one, independently of the number of intervening fields. The second possibility really occurs in the field family. This computes a restriction kernel. The top estimate and a suitable pair of primes still have to be supplied.

## The exact test

Use the fields $E_a\subset E_b$ for one character and one pair as in [IsChiField](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L19-L25), $b\ge a\ge2$. Put $D=[E_b:E_a]$ and $m=b+2$. Set $\delta=1$ precisely if all three conditions hold.

* $D>1$.
* $i\notin E_b$, where $i^2=-1$.
* At every place of $E_a$ above two **with full decomposition group** in $E_b/E_a$, the completion upstairs contains $i$.

Otherwise set $\delta=0$. At a positive weight $h$, the kernel of restriction on the [strict group](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L54-L78) has length $\delta$ for $p=2$ and $h$ odd, and zero in all other cases. Thus the term added in (2) of the one-field test can be replaced by
$$
 {\bf1}_{2\in S}\delta\lfloor t/2\rfloor\log 2.
$$
For all lower fields at once, simply use $\lfloor T/2\rfloor\log 2$ as the reserve in (3). Compared to a bound for the restriction kernel, a bound for the **difference of lengths** can be smaller if restriction is not onto.

## Proof

Pass by [inflation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/GaloisCohomologyLength/ShaLenEqShaInv.lean#L22-L35) to absolute cohomology. Use the [local tests](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/GaloisCohomologyLength/LevelInertiaLeLevelDec.lean#L60-L71) and [independence of presentation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/GaloisCohomologyLength/ShaLenEqShaInv.lean#L54-L89). The extension adds only the real part of the dyadic cyclotomic field of level $2^m$. It is cyclic of 2-power degree. The restriction kernel on full cohomology is $H^1(C_D,U)$ with $U=(\mathbb Q_p/\mathbb Z_p)(-h)^{G_{E_b}}$, with the invariants taken after twisting. The [cocycle argument](host-transfer.md) eliminates odd coefficient primes. Discard the trivial extension and set $p=2$.

Write $\chi_2$ for the cyclotomic character, choose a lift of a generator of $C_D$ and let $z$ be its value under $\chi_2$. Modulo $2^m$ up to sign, $z$ has **exact** order $D$. Write $D=2^d$. Exactly one of $z,-z$ is $1$ modulo four. Its difference from 1 has valuation $m-d$, since squaring a unit congruent to 1 modulo four increases that valuation by one. For $u=z^{-h}$ this gives
$$v_2(u^D-1)=m+v_2(h)=s.$$
The sign has disappeared because $D$ is even. This gives the upper bound $U\subset A[2^s]$, $A=(\mathbb Q_2/\mathbb Z_2)(-h)$, since the lift to the power $D$ fixes $E_b$.

* If $h$ is even or $i\in E_b$, every element of $G_{E_b}$ has cyclotomic value $\pm1$ modulo $2^m$ with the negative sign excluded when $i\in E_b$. Taking the power $-h$ gives 1 modulo $2^s$. Thus $U=A[2^s]$. Put $r=v_2(u-1)$. The norm $1+u+\cdots+u^{D-1}$ has valuation $s-r$, so its kernel on $U$ is exactly $(u-1)U$. Evaluating a cocycle at the generator identifies its possible values with that kernel and its coboundaries with that image. This gives zero.
* If $h$ is odd and $i\notin E_b$, some cyclotomic value upstairs is $-1$ modulo four. Thus $U=A[2]$ exactly. There is one nonzero class, represented by the homomorphism taking a generator to $1/2$. Inflation is injective.

Check the latter class locally. Away from two, inertia maps trivially to $C_D$ because the real dyadic extension is unramified there, also after base change. At a dyadic place with proper decomposition subgroup, every element projects to an even power and the class vanishes. At a place with full group, apply the same computation to the two completions. The order of the generator up to sign stays $D$ because the upper completion is obtained by adjoining the same real cyclotomic elements. If the completion contains $i$ upstairs, the local restriction kernel is zero. Otherwise the upper invariants are still exactly $A[2]$ and inflation preserves the nonzero class. This proves the criterion for every prolongation. The number of positive odd weights strictly below $t$ is $\lfloor t/2\rfloor$.

## Two tests with the prescribed residues

Take the primitive quadratic character of discriminant $-68$. For distinct $q\equiv3\bmod8$ and $d'\equiv7\bmod16$ prime to 68, the fields are
$$
 E_j=\mathbb Q(\zeta_{2^{j+2}})^+(\sqrt{-17},\sqrt{-q},\sqrt{-d'}).
$$
The three radicals remain independent over the full dyadic cyclotomic tower. Every nonempty product has odd valuation at one of the three distinct odd primes, all unramified in that tower. Thus $D=2^{b-a}$ and $i\notin E_b$. Locally at two, 17 is a square, so every lower completion contains $i$. For $b>a$ the nonzero class survives every strict test at every odd weight. At $a=2,b=3,h=1$ a generator acting by 17 modulo 32 makes the class locally a coboundary of $1/32$.

With trivial character instead, the two remaining radicals at two generate just the unramified quadratic extension. Indeed $-q\equiv5\bmod8$ and $-d'\equiv1\bmod8$. That extension is disjoint from the totally ramified full dyadic cyclotomic tower. The local degree remains $D$ and the upper completion lacks $i$. Thus the same nonzero class on full cohomology fails the strict test. The [residue conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L27-L38) hold for example at $q=3,d'=23$ with $q\mid d'+1$. The examples concern the fields for any such pair and do not certify the size or twist estimates for any chosen real window.

[Finite tests](dyadic-cost.py) enumerate cocycles by generator value, test both signs and check the local witness. A closely related earlier [cyclic norm calculation and inflation argument](signed-history.md) occurs in Kedlaya's local-field proof. It supplies neither this parity classification nor this strict local example. No additional whole-use credit follows.
