# Repeated extrapolation of vanishing orders in two earlier height proofs

## What the sources establish

In the arithmetic case of his survey of work on small points on tori, Francesco Amoroso constructs an auxiliary polynomial of controlled height with an initial vanishing order $T$. Under the auxiliary hypothesis in §4.2, successive prime sets give vanishing on $[p_1\cdots p_k]V$. After excluding the exceptional primes for the relevant subvariety, the estimated degree of a union of prime images has a lower bound proportional to the number of distinct prime images. Equations (17)–(18) and §§4.2.1–4.2.3 put height, prime counts and repeated extrapolation in the same argument. The final bound controls heights of small points. [Amoroso, pp. 19–22](https://www.rivmat.unipr.it/fulltext/2004-3s/pdf/01.pdf#page=20)

Nicolas Ratazzi uses a different arithmetic variety, a CM abelian variety. In §3.6, Proposition 3.2, vanishing with order $T_i$ on one set of points gives vanishing with order $T_{i+1}$ on the next Frobenius images, subject to explicit degree and height conditions. Formula (9) bounds the local norm of a normalized derivative of order $|\kappa|$ by $|\pi_v|_w^{T_i-|\kappa|}$. The argument then applies height estimates to the same points. The induction has length prescribed by the dimension. [Ratazzi (2008), Proposition 3.2 and equation (9)](https://aif.centre-mersenne.org/item/10.5802/aif.2393.pdf#page=17)

## A quantitative test for importing the second recurrence

One step of the displayed sufficient conditions requires
$$
 T_i\log N>2c_\vartheta\bigl(T_{i+1}\log(T_{i+1}+L)+L+h(F)\bigr).
$$
Suppose one proposes to use this same inequality at each of $m$ steps of a different argument at scale $x$. Assume $h(F)\ge0$, $N\le x^A$, $L\ge x^b$, and $c_\vartheta\ge c>0$ across those steps, where $A,b,c$ are fixed positive constants. Then $T_i>rT_{i+1}$ with $r=2cb/A$. If $r>1$ and the final order is at least one, the starting order exceeds $r^m$. A starting order at most $x^D$ therefore requires $m<D\log x/\log r$. In that parameter regime a direct iteration of this sufficient condition cannot support a chain with length growing as a fixed positive power of $x$. The inequality is silent about other parameter regimes or other ways of proving jet divisibility.

These two sources improve the constituent comparison for G31. They give explicit earlier uses of repeated extrapolation together with arithmetic costs. Neither cited passage supplies the required square-root choice of theta-chain length after normalizing a prime-sum bound, or uniform signed heights and determinants for the released covers. The conditional growth test records which constants would have to be checked before trying to transfer Ratazzi's inequality. The historical score for the whole method remains open. Frozen G31 definition
