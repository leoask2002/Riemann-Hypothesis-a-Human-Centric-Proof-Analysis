# A case where the total Hodge height can be evaluated

One remaining input in the root comparison is a pure self-intersection of the total Hodge determinant. On the entire Bruinier--Howard unitary model for an imaginary quadratic field of odd discriminant $-D$, it has a pre-existing evaluation. The model is attached to a relevant Hermitian space $V$ of signature $(n-1,1)$ admitting a self-dual lattice, with the compactification, levels, stack degrees and conventions of their Theorem A. We give a form of the evaluation in which the effect of the quadratic character in the present prime window is visible. It applies here as a test of one numerical input.

Let $\eta=\chi_{-D}$, $u=L'(1,\eta)/L(1,\eta)$, and let $v_{\rm ar}$, $v_{\mathbb C}$ be the authors' arithmetic and complex volumes of their Hodge line. Work in their degree normalization throughout. Their norm squared of a top form is the absolute value of its fiber integral against its conjugate divided by $(2\pi i)^n$. For a symplectic period frame with $\Im\tau=Y$ this is $\pi^{-n}\det Y$; it agrees with the determinant of the metric dual to the source Lie metric $\pi H$ for a principal polarization.

For $n\ge2$, write $\psi_0=\Gamma'/\Gamma$ and put

$$
K_n=2\sum_{j=1}^n\bigl(\psi_0(j)-\log\pi\bigr)
   -n\{2\log(4\pi)+2\gamma+(n-4)(\log(2\pi)+\gamma)\}.
$$

In the theorem's local factors let $\epsilon_v\in\{1,-1\}$ denote the signed invariant appearing in the factor $1+\epsilon_v v^{-s-n/2}$ at $v\mid D$ when $n$ is even. Set $R_n=0$ for odd $n$ and $R_n=-\sum_{v\mid D}\epsilon_v\log v/(v^{n/2}+\epsilon_v)$ for even $n$. Then

$$
\frac{v_{\rm ar}}{v_{\mathbb C}}
 =\left(1+\frac{n(n-2)}2\right)\log D
   +(n-2)^2u+K_n
   +4\sum_{j=2}^n\frac{L'(j,\eta^j)}{L(j,\eta^j)}+2R_n .       \tag{V1}
$$

Here an even power means the primitive trivial character and contributes the Riemann zeta function. In particular the coefficient of the potentially large logarithmic derivative at one vanishes for signature $(1,1)$.

To check (V1), use the authors' formula
$v_{\rm ar}/v_{\mathbb C}=2A'_V(0)/A_V(0)-n C_0(n)+\log D$.
The archimedean and global factors in $A_V(s)$ are proportional to
$\Gamma(s+j)L(2s+j,\eta^j)\pi^{-s}$ for $1\le j\le n$; the local factors give $R_n$ upon logarithmic differentiation. Their $C_0(n)$ is
$2\log(4\pi e^\gamma/\sqrt D)+(n-4)(L'(0,\eta)/L(0,\eta)+\tfrac12\log D)$.
The odd quadratic functional equation yields
$L'(0,\eta)/L(0,\eta)=-\log(D/\pi)+\gamma+\log2-u$.
Collecting the coefficients of $u$ gives $4+n(n-4)=(n-2)^2$. The coefficient of $\log D$ is $1+n(n-2)/2$. [Bruinier--Howard, Theorem A and equations (1.1.4)--(1.1.5)](https://arxiv.org/pdf/2105.11274#page=10).

For the quadratic field of a selected good prime $D=d\equiv7\bmod16$ from the preceding chapter, the window supplies $|u|\le4\log Y_0$, where $Y_0$ denotes its lower scale. The absolutely convergent Euler products give

$$
\sum_{j=2}^n\left|L'(j,\eta^j)/L(j,\eta^j)\right|
 \le C_*:=\sum_{m\ge2}\frac{\log m}{m(m-1)}<\infty .
$$

For even $n$, $|R_n|\le\log d/(d^{n/2}-1)$. Hence the difference between (V1) and its displayed $\log d$ and $K_n$ terms has absolute value at most

$$
4(n-2)^2\log Y_0+4C_*+
           {\bf1}_{2\mid n}\frac{2\log d}{d^{n/2}-1}.
$$

The expression is unconditional whenever the specified pair condition has been established. For covers over the same base number ring, pullback to an integral proper generically finite cover with the same metrized determinant multiplies the top arithmetic and corresponding geometric degrees by the cover degree when the projection formula applies. The ratio then stays fixed. Under a pure coefficient-field extension one must also sum the complex degrees over the embeddings above the chosen embedding for this comparison. The general intermediate hosts have several embeddings, sometimes two nonlinear Hodge blocks, and separate integral flag data. Applying (V1) there would require an identification of models or an appropriate volume theorem. Neither the nonconstant flag line nor the mixed Fubini--Study intersection is evaluated by (V1). Preceding calculation for the selected quadratic character; [Guo, modular heights of unitary Shimura varieties III, for related CM settings](https://arxiv.org/abs/2606.19158).
