# 1272636 · From the Hecke index to the last exceptional rank

Fix the data of [SHecke](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/SBridgeAlt.lean#L66-L76). Let $L$ be totally complex, $k\ge0$ integral with $k+1<r_2(L)$, and $\pi$ any prime element of $R=\mathcal O_L$. Set $q=|R/(\pi)|$ and $n=2(k+1)+4$. The nonzero prime ideal is maximal with finite residue field, so $q\ge2$. The separate choice in SPrime gives $q\ge25$ when used. None of the arguments below needs that extra restriction.

## Counting the actual cosets

For $M\ge1$ let $H_M$ be [Gq](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/PHeckeFormal.lean#L57-L58) inside $G_M=\mathrm{GL}_M(R)$, and $i_M=[G_M:H_M]$. The [entry criterion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/PermMatrixMulApply.lean#L71-L73) says that modulo $\pi$ the first column vanishes below its first entry. Invertibility forces that entry to be nonzero. Thus $H_M$ stabilizes the line of $e_0$, and consists of every integral matrix in $G_M$ stabilizing that line.

For the [right cosets in the proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/PermMatrixMulApply.lean#L177-L201), send $H_M g$ to $[\bar g^{-1}e_0]$. Equal images are equivalent to $g'g^{-1}\in H_M$. Every line has a vector with a chosen nonzero coordinate scaled to 1. Swap $e_0$ to that position $i$, then apply the integral transvections $I+c_j E_{ji}$ for $j\ne i$ with $c_j$ lifting the remaining coordinates. This product serves as $g^{-1}$. The construction needs only transitivity on lines. Counting nonzero vectors in packets of $q-1$ gives

$$
 i_M=\frac{q^M-1}{q-1},\qquad
 t_N=\frac{i_N}{i_n}=\frac{q^N-1}{q^n-1}
     =q^{N-n}+\frac{q^{N-n}-1}{q^n-1}>q^{N-n}\quad(N>n).
$$

The [pinned index statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/PHeckeFormal.lean#L74-L77) needs only finiteness and $i_M\ge M$. Rank zero is outside this formula.

## A logarithmic sufficient rank

Use the [original caller's assumptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/SHeckeOf.lean#L9-L12). At rank $n$, [the proof chooses finitely many cycles](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/Assemble.lean#L136-L176) spanning modulo boundaries. For real invariant homogeneous cocycles let $P$ evaluate on these cycles and $Q$ evaluate after one averaged Hecke step. On $V=\operatorname{im}P$ set $A(PF)=QF$. [Preservation and the kernel implication](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/PHeckeFormal.lean#L60-L72) make $A$ a well-defined endomorphism. Take the proof's fixed bound $\|A\|\le K$ with $K\ge0$.

For **every** $N>n$, [PKey](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/PHeckeFormal.lean#L110-L123) and [restriction of the iterates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/Assemble.lean#L197-L239) give $x_{j+1}=B_Nx_j$, where $x_j\in V$ evaluates the $j$th iterate on the stabilized cycles and $B_N=I+(A-I)/t_N$. By [evaluation and stability](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/SBridgeAlt.lean#L19-L44) these cycles span modulo boundaries at rank $N$. Thus the original per-cycle bounds with possibly different constants are equivalent to $\|x_j\|=O((3/5)^j)$, and the conclusion is $x_0=0$.

The reverse triangle inequality gives $\|B_Nx\|\ge(1-(1+K)/t_N)\|x\|$. If $t_N>C=(5/2)(1+K)$, this rate exceeds $3/5$, forcing $x_0=0$ by iteration. Hence a sufficient eventual rank is

$$
 N_0=n+\left\lceil\log_q C\right\rceil.
$$

The strict correction term in $t_N$ handles even an exact power $C=q^j$. The least $N>n$ satisfying the norm inequality $t_N>C$ is $1+\lfloor\log_q(1+(q^n-1)C)\rfloor$. At equality $t_N=C$, the abstract scalar $A=-K$ gives $B_N=3/5$, so the norm estimate alone cannot allow equality. Substituting $5(1+K)$ for $C$ in the sufficient rank retains the [original proof's lower rate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/Assemble.lean#L174-L196) of $4/5$.

## Exact eventual rank given the spectrum

At a fixed $N>n$ the implication in SHecke holds exactly when $|1+(\lambda-1)/t_N|>3/5$ for each complex eigenvalue $\lambda$ of $A$. Indeed, in that case $(3/5)^jB_N^{-j}$ tends to zero by Jordan form, which gives $x_0=0$. For necessity, SSep from the caller supplies separation by group cocycles. By [injectivity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/HeckeDoubleCosets/Assemble.lean#L11-L17), choosing representatives of $G_M h$ in $\mathrm{GL}_M(L)$ with 1 for $G_M$ gives an equivariant retraction of sets onto $G_M$. Coordinatewise pullback [preserves closedness, invariance and evaluation at 1](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KTheoryStability/ReductionBoundsTorsion/ActLPos.lean#L32-L40). At either rank the available functionals form a separating subspace of the finite-dimensional homology dual, hence the full dual. Both directions of SStab identify the two homologies, so every $x_0\in V$ is realizable at rank $N$. If the strict test fails, a nonzero real or imaginary part of an eigenvector realizes the required decay and violates vanishing. This covers equality and requires no diagonalizability.

For each $\lambda$ the failing values of $t=t_N$ satisfy

$$
 p_\lambda(t)=\frac{16}{25}t^2+2(\Re\lambda-1)t+|\lambda-1|^2\le0.
$$

Discard negative discriminants. For the remaining closed root intervals $[L_\lambda,U_\lambda]$ (including singletons) discard $U_\lambda\le1$. Compute

$$
 m_\lambda=\left\lfloor\log_q\big(1+(q^n-1)U_\lambda\big)\right\rfloor.
$$

Keep $m_\lambda$ only if $m_\lambda>n$ and $t_{m_\lambda}\ge L_\lambda$. Strict increase of $t_N$ makes this the last failing rank for that eigenvalue. If the candidate misses the lower endpoint, the entire discrete sequence skips the interval. The least eventual threshold **within ranks greater than $n$** is

$$
 1+\max\big(\{n\}\cup\{m_\lambda\text{ kept}\}\big).
$$

An empty spectrum gives $n+1$. A single successful rank need not certify the tail in the abstract model. For $q\ge3$ and scalar $\lambda=1-t_{n+2}$, ranks $n+1,n+2,n+3$ pass, fail and pass respectively since $t_{M+1}/t_M>q$. This illustrates the discrete test. No such arithmetic eigenvalue is asserted.

[Exact finite checks](indexbound38.py) count 28,419 projective lines over small prime fields, verify the right coset criterion on 232,740 ordered invertible matrix pairs, and test 472 norm bounds and 25,984 spectral cases, including tangencies and equality. The arguments above are supplementary deductions. They give no historical credit, compute no arithmetic spectrum or numerical $K$, and have not been formalized in Lean.
