# Replacing the cusp integral by a smooth projective height

For the remaining stages, (RC5) contains an integral of the positive part of a logarithmic metric ratio. A theorem of Freixas i Montplet makes this comparison uniform over cycles of fixed dimension in a single model. The auxiliary ample line below is important because the Hodge line itself can contract the flag directions.

**Hypotheses and estimate.**  Use the regular projective common model and cut, extension and arithmetic intersection hypotheses of (RC1)--(RC5) and (CUT1)--(CUT5). Assume its reduced boundary has complex simple normal crossings, the canonical determinant metric is pre-log-log there, and $Z$ is an effective integral horizontal cycle of absolute dimension $e+2$ meeting the boundary properly. If a resolution is used, these conditions and the indicated pullbacks are required on that model. Let $\bar A$ be a smooth arithmetically nef polarization with ample generic fiber. Let $C,\Lambda$ denote the smooth Fubini--Study and Hodge metrics on the same algebraic determinant $\lambda$; thus $C^a$ in multiplicative notation is the pullback of the metrized hyperplane line. In additive notation set

$$
B_0=\bar A+C,\qquad B_H=\bar A+\Lambda,\qquad
 h_0=\langle B_0^{e+2}\rangle_Z,\qquad M=[K:\mathbb Q]\deg_{Z_K}(B_{0,K}^{e+1})>0 .
$$

The underlying line of $B_0,B_H$ is ample on the generic fiber because it is the product of an ample and a semiample line. Write $y=\log(\|\cdot\|_{\rm Hodge}/\|\cdot\|_{\rm FS})$ using ordinary norms. Suppose $y\ge-b$, $b\ge0$, as supplied by the fixed-model determinant bound of the preceding section. Define $P_e=\sum_{j=0}^{e-1}d^jc^{e-1-j}$ for $d=c_1(\Lambda),c=c_1(C)$. On this model there exist $\alpha,\beta,\gamma>0$ and an integer $l\ge0$, independent of $Z$, such that

$$
\sum_\sigma\int_{Z_\sigma} y_+\,d^2P_e
 \ \le\ M\left\{(e+2)b+\alpha+
                    \beta\log^{l}(h_0/M+\gamma)\right\}.         \tag{F1}
$$

The constants can be chosen with $h_0/M+\gamma\ge1$. For a good metric in Mumford's sense one can take $l=1$ under the good-metric clause of the cited theorem.

*Proof.* Put $a_0=c_1(\bar A)$. All three forms $a_0,c,d$ are semipositive on the open locus. Since $y+b\ge y_+$, the integral in (F1) is bounded by the integral of $y+b$ against the sum of all the following measures:

$$
\sum_{j=0}^{e+1} (a_0+d)^j(a_0+c)^{e+1-j}.
$$

Indeed its terms with $2\le j\le e+1$ contain $d^j c^{e+1-j}$ and every other term is nonnegative. Each summand has total archimedean mass $M$, counting all embeddings. This follows from metric-independent geometric intersections and the stated pre-log-log calculus. The integral of $y$ against this sum is precisely $h_0-\langle B_H^{e+2}\rangle_Z$, by the telescoping metric-change formula. Apply Freixas i Montplet's Theorem 1.3 to $B_H,B_0$. His normalized height is the arithmetic height divided by the field degree times the generic degree (Notation 6.8). The absolute difference of the normalized heights is bounded by $\alpha+\beta\log^{l}(h_0/M+\gamma)$. These statements give (F1). [Freixas i Montplet, Theorem 1.3 (2007 preprint)](https://arxiv.org/pdf/0704.1046#page=3);
[metric change and Notation 6.8](https://arxiv.org/pdf/0704.1046#page=42).

**A fixed-model bound for the whole signed term at the root.** 
The same comparison on $\lambda$ gives $\langle\Lambda^{e+2}\rangle_Z\le\langle C^{e+2}\rangle_Z+(e+2)b\,v_Z$, where $v_Z=[K:\mathbb Q]\deg_{Z_K}(\lambda_K^{e+1})$. Both smooth $\bar A$ and $C$ are arithmetically nef. Their mixed arithmetic numbers are nonnegative, hence the binomial expansion gives $\langle C^{e+2}\rangle_Z,\langle \bar A^2 C^e\rangle_Z\le h_0$. Similarly $v_Z$ and $[K:\mathbb Q]\deg_{Z_K}(A_K\lambda_K^e)$ are at most $M$. For common generating exponents and norm bounds on the fixed model define

$$
\begin{split}
 K_h&=T r m_1^2/2,\qquad
 K_v=(m_1+m_2)^2\!\sum_{r_i>1}t_i r_i(r_i+1)/2,\\
 K_0&=Tr\{m_0\log\operatorname{rd}(F)/2+
                    m_1(J_P+b_1+B_2^+/4)\},
\end{split}
$$

where $T=\max_i t_i$, $r=\sum r_i$, and $g=\dim A_{\rm ab}$ is the relative dimension of the abelian family. At horizontal leaves (HI6) gives $K_h H+K_0 n$. At vertical leaves (RC4) gives $K_v H$ including the residue logarithm, and (RC3) bounds the subtracted scalar by $k_+g\log(2\pi)$ times the horizontal geometric Hodge degree. Proper cuts preserve the sum of the relevant generic degrees. By (CUT3) the weighted aggregate of the nonnegative leaf values of $H$ is at most the single mixed root height $\langle\bar A^2 C^e\rangle_Z$. To retain the smaller curvature constant, start with (RC2). The comparison of $\Lambda^2C^e$ with $C^{e+2}$ costs at most $2b v_Z$, by $y\ge-b$. In restoring the remaining $e$ metrics directly on $\Delta$, the discrepancy is the integral of $-y\,\omega(\Delta)P_e$. For $y\ge0$ this is bounded by $k_-y\,d^2P_e$; for $-b\le y<0$ it is at most $bk_+d^2P_e$. The mass of $d^2P_e$ is $e v_Z$. Thus the positive logarithmic moment is charged only at the lower curvature constant. Equations (RC2) and (F1) give

$$
\begin{aligned}
 \langle\Delta\Lambda^e\rangle_Z
 \le{}&(k_++\max(K_h,K_v))h_0\\
 &+M\{K_0+k_+g\log(2\pi)+k_+(e+2)b\\
 &\hspace{28mm}+k_-[(e+2)b+\alpha+
                       \beta\log^{l}(h_0/M+\gamma)]\}.             \end{aligned}\tag{F2}
$$

Thus one ordinary projective height and degree suffice even at the stages with two nonlinear blocks. For fixed model and weights the bound is $O(h_0+M)$, since $h_0/M\ge0$ and a fixed power of a logarithm grows sublinearly. On the final rank-one tail, (RC7) avoids the Freixas comparison entirely. Uniform estimates for $h_0/M$, the model constants, twists, and the specified integral section system on the moving hosts still require proof.
