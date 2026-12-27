# Choosing a common field at each scale

A fixed character determines the analytic observable. The auxiliary field can change as the scale changes. The arithmetic and geometric bounds at a particular scale must apply to the same indexed field. Two pre-2026 proofs use this order of choice throughout their own size ranges. In the RH reconstruction, one arithmetic test per dyadic interval would suffice for the full continuous window supplied to the next theorem. Whether the actual cohomology groups pass enough of these tests remains open.

## 1. The quantifiers that determine the construction

Fix the primitive character $\psi$, $0<\varepsilon<1/52$, and the frame normalization $c\ge1$. Write $\nu=2+8\varepsilon$. The output of the published window lemma has the following order of quantifiers. There is a fixed $J\ge1$ such that for every $y$ there is $Z\ge y$ with

$$
\forall x\in[Z,Z^{3/2}]\quad \exists\, Y,q,d,e\quad \mathrm{WinDatum}(\psi,\varepsilon,J,c,x,Y,q,d,e).
$$

Here $q,d$ are auxiliary primes and $e$ indexes a dyadic layer. The record requires $x^{1/J}\le Y\le x$, the analytic prime-pair conditions from $Y$ through $x$, and $x^\nu\le c2^e\le2x^\nu$. It also requires every number field $E$ specified by $(\psi,e,q,d)$ to obey its cohomology budget up to $\lfloor x^{400}\rfloor$. The published construction obtains one pair working throughout its inner interval. The output allows a pair to be selected anew at each $x$. Downstream, the chosen geometric data must still use the field for which the arithmetic estimate holds. [Window statement and choice of primes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L4-L34) · [Six fields of the record](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/TwistForm.lean#L17-L24) · [Use on the geometric host](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L100-L124)

The distinction has a practical consequence. A previous sufficient criterion asked for a positive enough fraction of pairs having an entire arithmetic window. The test below asks for such a fraction at one pair of cutoff and budget values per dyadic layer. Different layers may succeed on disjoint sets of pairs. An earlier interpolation theorem tested the final prime sum at fourth powers. The present construction supplies the actual arithmetic and analytic record at every real scale under the stated arithmetic hypothesis. Previous whole-window criterion · Previous observable sampling theorem

## 2. One arithmetic test for a whole dyadic interval

For $e\ge1$ set $a_e=(c2^{e-1})^{1/\nu}$ and $b_e=(c2^e)^{1/\nu}$. Define $B_\varepsilon(x)=\exp(x^\varepsilon/2)$. Let $V(E,t,B)$ denote the original predicate: the required strict local-global cohomology lengths on $E$ are finite at every coefficient prime and every integer weight $1\le h<t$, and every allowed finite sum of those lengths, weighted by $\log p$, is at most $B$. All auxiliary closure and local-data quantifiers in the predicate are retained. Decreasing $t$ and increasing $B$ preserves $V$. [Definition and monotonicity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L11-L55)

**Dyadic interval lemma.** Suppose $a_e\ge 2^{1/\nu}$ and one eligible pair $q,d$ is analytically good on $[a_e,a_e^2]$. Suppose also that for every $E$ with the specified field data $(\psi,e,q,d)$ one has

$$
V\big(E,\lfloor b_e^{400}\rfloor,B_\varepsilon(a_e)\big).
$$

Then for every $x\in[a_e,b_e]$ the same $Y=a_e,q,d,e$ gives the full window record with $J=2$.

**Proof.** Since $b_e=2^{1/\nu}a_e\le a_e^2$, each $x$ satisfies $\sqrt{x}\le a_e\le x$. Restrict the analytic tests to the shorter interval ending at $x$. This leaves the zero rectangles, the coprimality requirements and the original prime conditions intact. Next $x^\nu\le b_e^\nu=c2^e=2a_e^\nu\le2x^\nu$. Finally $\lfloor x^{400}\rfloor\le\lfloor b_e^{400}\rfloor$ and $B_\varepsilon(a_e)\le B_\varepsilon(x)$. Apply monotonicity on that very $E$. These are all six clauses, including both endpoints. [Restriction of the analytic tests](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean#L15-L36)

The test uses the largest cutoff and smallest allowance of the cell together. It is sufficient. A cost increasing with the cutoff can pass at each actual scale while failing the combined test. If using the source exponent $401$ is easier, the single stronger test at cutoff $\lfloor a_e^{401}\rfloor$ suffices once $a_e\ge 2^{400/\nu}$. This follows from $b_e^{400}=2^{400/\nu}a_e^{400}$. The cutoff in the conclusion stays $400$.

## 3. How many successful layers suffice?

At $Y=a_e$ sample $q$ uniformly among the first eligible progression's primes, then $d$ uniformly among the second progression's primes for that $q$. Let $p_e$ be the probability of the displayed arithmetic test on every admitted $E$. The earlier progression estimates with outer exponent $2$ supply a constant $K$ such that the analytic failure probability on $[a_e,a_e^2]$ is at most $\eta_e=K a_e^{-\varepsilon}\log^4(2a_e)$ at all sufficiently late layers. Call a layer certified when $p_e>\eta_e$. The difference lower-bounds the probability of obtaining both properties on one pair. A direct deterministic pair with both properties also certifies a layer. Neither argument requires probabilistic independence. For instance $p_e\ge a_e^{-\varepsilon/2}$ suffices eventually. Two-stage probability estimate, Theorems 1 and 4

**Block criterion.** Put $\delta=(\log_2 c)/2$. If arbitrarily large integers $m$ have all the layers

$$
m+1,\ldots,\left\lceil 3m/2+\delta\right\rceil
$$

certified, then the published window conclusion holds at $\psi,\varepsilon,c$ with the fixed value $J=2$.

**Proof.** Start the window at $Z_m=(c2^m)^{1/\nu}$. The variable $u=\nu\log_2(x)-\log_2 c$ ranges from $m$ to $3m/2+\delta$ as $x$ ranges from $Z_m$ to $Z_m^{3/2}$. Take $e=\max(m+1,\lceil u\rceil)$. Then $e-1\le u\le e$, equivalently $a_e\le x\le b_e$. Apply the interval lemma with the pair belonging to that layer. If the upper endpoint is an integer in the $u$ variable, the last included layer already contains it. At $u=m$ the first layer contains the lower endpoint. The $Z_m$ are unbounded. There are only $\lceil m/2+\delta\rceil$ layer tests per block. There is no probability union bound over those layers: the witnesses may be different.

**A sharp sufficient counting condition.** Let $D(N)$ be the number of uncertified layers with index at most $N$. Ignore finitely many initial layers. The block criterion follows whenever

$$
\liminf_{N\to\infty}\frac{D(N)}{\log N}<\frac{1}{\log(3/2)}.
$$

If the uncertified layers are finite the result follows immediately. Otherwise list them as $s_1<s_2<\cdots$. If no sufficiently late block were clear, applying that assertion at $m=s_j$ gives $s_{j+1}\le\lceil 3s_j/2+\delta\rceil$. Iteration gives $s_j\le C(3/2)^j$. For $s_j\le N<s_{j+1}$, $D(N)\ge j$ and $\log N\le(j+1)\log(3/2)+\log C$, contradicting the strict inequality. Sharpness for this combinatorial implication follows by setting $s_{j+1}=\lceil3s_j/2\rceil$ with $s_1\ge2$. Every sufficiently late block then contains a listed layer, and $D(N)/\log N$ tends to the stated threshold. These bad layers have natural density zero. Bounds on the actual $p_e$ or $D(N)$ for the global arithmetic groups remain to be supplied.

## 4. Two historical uses of the common indexed field

**A curve with many points and large Jacobian torsion.** Elkies, Howe, Kresch, Poonen, Wetherell and Zieve fix a finite base field and a torsion parameter before prescribing the genus $h$. From a prepared sequence they take the last $C_i$ with $4g(C_i)\le h$ and choose a genus-$h$ double cover $B$. A quadratic twist lets them retain enough rational points. The selected cover is ramified, so the norm on rational Jacobian groups is surjective, retaining the required torsion rank on that same $B$. The inequalities hold together for every sufficiently large genus. Their Proposition 4.3 applies both to construct an infinite class field tower with a specified split point. The torsion estimate here is a lower bound. [Elkies et al. (2002 preprint), Thm. 1.3, Lemmas 4.1–4.2 and Prop. 4.3, especially p. 11](https://arxiv.org/pdf/math/0208060#page=11)

**A field for multiplication in every large extension degree.** Cascudo, Cramer and Xing fix a family of Shimura curves, then for each target degree $k$ choose the first index $s(k)$ with enough places of degree $2t$. In this very function field they use its genus, effective-divisor counts, class number and rational Jacobian two-torsion bound in the Riemann–Roch solvability inequality. The two evaluation conditions on the resulting divisor give a multiplication algorithm. The consecutive genus ratio tends to one, allowing control for all large $k$. Theorem 5.18, which gives a limit-superior bound, supplies the full range. Their separate limit-inferior theorem 5.9 would only guarantee a subsequence. [Cascudo, Cramer and Xing (2012 preprint, revised 2014), Thms. 5.16 and 5.18, Lemma 5.17, pp. 21–22](https://arxiv.org/pdf/1207.2936#page=21)

In both applications a family is fixed first, the requested size selects a field, and a geometric estimate and an arithmetic group estimate meet on that field over the entire stated range of sizes. These are two applications of the complete G17 selection operation in other problems. The estimates have different numerical content, and their scale parameter is integral. Neither source supplies the RH cohomology bound or evidence of authorial influence. The earlier Taylor–Wiles and Harris–Kudla comparisons documented compatibility of auxiliary choices but left the size-by-size field selection unaccounted for. Original G17 scope and earlier comparisons

## 5. A common curve in a finite example

Consider the elliptic curve $C$ given by $y^2=(x-1)(x-2)(x-3)$ over $\mathbb F_{13}$, with origin $O$ at infinity. Counting each affine fiber and $O$ gives eight rational points. The rational two-torsion consists of $O$ and the three points with $y=0$.

For the double-cover construction let $g(x)=(x-4)(x-5)(x-6)$. Over $C$ take the smooth projective models $v^2=g(x)$ and $v^2=2g(x)$. The six geometric points over $4,5,6$ are distinct simple branch points. At infinity the pole order is six and the leading unit is one before twisting. Riemann–Hurwitz gives genus four on each cover. Direct counting gives respectively six and ten rational points; the counts sum to $2\#C(\mathbb F_{13})=16$. The second cover meets the point target of eight. Pullback retains the four rational two-torsion classes on this same cover. Indeed a nontrivial order-two line bundle trivialized by pullback over the algebraic closure would make its associated connected unramified double cover split over our quadratic function-field extension. The two quadratic extensions would coincide, contradicting the six branch points.

For multiplication take the degree-two place $Q$ of $C$ above $x=0$. The two geometric points there are conjugate since $-6$ is a nonsquare modulo 13. Take the four rational two-torsion points as evaluation places and seek a divisor of degree two. In the notation of Theorem 5.16 the sufficient inequality reads $8>A_0+4A_0=5$, since $A_0=1$. In fact the two forbidden sets overlap. Identify $\mathrm{Pic}^2(C)$ with $C$ via $D\mapsto[D-2O]$. The canonical class is zero, $Q\sim2O$, and the sum of the four evaluation points in the group law is $O$. The two failure conditions are therefore $P=O$ and $2P=O$. Exactly four of the eight classes pass. Both the places and the torsion count must be computed on the selected curve. This is a finite illustration of the solvability criterion; the source's family argument supplies its asymptotic application.
