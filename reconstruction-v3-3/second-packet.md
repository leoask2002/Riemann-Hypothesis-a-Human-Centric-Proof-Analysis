# Type-II witnesses at the split primes 3 and 31

Two further Frobenius elements satisfy the trace inequality for the original positive-length example. Fix $K=\mathbb Q(\sqrt{-11})$, $N=602$, $\ell=19$ and the oriented cubic character $\psi$ of conductor 301. Take any positive $e\equiv114\bmod342$ and any chosen geometric Frobenius over the indicated prime in $G_K$. Both rational primes split, so each has residue degree one. The original normalized length is one. The pinned mark quantifies over all separating elements; the three examples at 3, 13 and 31 verify particular elements and their residual-trace neighborhoods. Of these two split primes, 31 also meets the lower cutoff $p\ge7$ of the distinct counting statement. [Original positive-length computation](detecting-primes.md) · [First packet at 13](positive-trace.md) · [Original quantifiers, lines 30–45 and 49–59](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L30)

## Computed ordinary eigenlines

For the split prime $p$, the target residue is $1+y+y^{-1}$, with $y=\bar\psi(p)p^6$. Reciprocal conventions for the entire $y$ give the same trace. In the convention of the previous certificate $\bar\psi(3)=\bar\psi(31)=11$. The values of $p^6$ are 7 and 1. For a weight-$2e+1$ form and finite Galois twist $\nu$, the trace on the geometric element is $s=1+\nu(\sigma)p^{-e}a_p$. There is no Frobenius square at these split primes.

| $p$ | $\bar t$ | Primitive seed at weight 13 | Ordinary residual Hecke data | $\bar\nu(\sigma)$ |
|---|---:|---|---|---|
| 3 | 3 | Level 43, quadratic character $(-43/\cdot)$ | $T_3=14$, $\operatorname{rank}(T_{19}^{43}\mid\ker(T_3-14))=1$ on a one-dimensional kernel | 1 |
| 31 | 0 | Level 11, order-ten Conrey character 2 | $T_{31}=10z+9$, $T_{19}=12z+4$ on a joint eigenline over $\mathbb F_{19}[z]/(z^2+4z+1)$ | $13z+8$ |

At 3 the exact determinant has $v_{19}(\det(T_3-14))=1$. At 31 the quadratic residue polynomial divides $\Phi_{10}$, and $z$ has order 10. On the indicated line $(10z+9)(13z+8)=-1$. To construct the actual twist, lift the residual characters on the generators $3\bmod7$ and $2\bmod11$ with respective values $8^4$ and $z^2$ to their Teichmüller roots of unity. Since $31\equiv3\bmod7$ and $31\equiv2^6\bmod11$, the product evaluates to $13z+8$, of order 15. Use these values on the geometric Frobenius convention, taking the inverse Dirichlet character for the arithmetic Artin convention. The resulting conductor divides 77. All scalars occur in the same chosen 19-adic embedding as the eigenline. The GP assertions below verify both residue calculations.

For each seed the matrices of $T_p,T_{19}$ preserve the displayed local coefficient lattice and commute. The residual common eigenline lifts to simultaneous characteristic-zero eigenvalues after finite extension by the Deligne–Serre lemma. In the corresponding joint eigenspace choose an eigenform for all Hecke operators. The primitive nebentypus at its prime level rules out oldforms. Normalize it by $a_1=1$. Raising weight by multiplication by $E_{18}^{(2e-12)/18}$ preserves its reduction since $E_{18}\equiv1\bmod19$, including the nonzero $q$ coefficient. For each good prime the Hecke $q$-expansion undergoes the same residual transformation at the two weights. The second term vanishes at 19 and the bad prime uses $U_q$. Apply the lifting lemma to the weight-$2e+1$ Fourier lattice to obtain a genuine ordinary eigenform with the same residual eigenvalues. Complex conjugates and the chosen embedding into $\overline{\mathbb Q}_{19}$ are fixed together when realizing a seed. [Deligne–Serre, 1974, §6, particularly Lemma 6.11](https://publications.ias.edu/sites/default/files/Number24.pdf#page=17) · [PARI's Hecke and newspace conventions](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Modular_forms.html#mfheckemat)

## Independent review of the admissibility clauses

Write $r_f$ for the standard representation with arithmetic Frobenius polynomial $X^2-a_pX+\eta(p)p^{2e}$. The *dual* $V_f=r_f^\vee$ has this same polynomial on geometric Frobenius: its value there is the transpose of $r_f(\mathrm{Frob}_{\rm ar})$. Set $W=\nu\kappa_{19}^{e}V_f$ and put the trivial line in the middle of $\rho=1\oplus W|_{G_K}$. Thus $W\kappa_{19}^{-e}$ has the specified attachment to a finite-character twist of the newform; use the primitive newform generating the twisted cuspidal representation. Its equicharacteristic-zero Galois representation is irreducible and continuous. The determinant of $W$ is precisely $\nu^2\eta_{\rm ar}^{-1}$, where $\eta_{\rm ar}$ is the finite Galois character in $\det r_f=\eta_{\rm ar}\kappa_{19}^{2e}$. In particular its cyclotomic weight is zero. These arguments also apply to the quadratic seed at 7 used for the inert prime 13. [Deligne, February 1969, exposé 355, §§1 and 5](https://www.numdam.org/item/SB_1968-1969__11__139_0.pdf) · [Geometric polynomial at pinned Newform.Att, lines 39–47](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/Newform.lean#L39) · [Adm2A, lines 14–20](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/AutomorphyDescent/AutNewformW.lean#L14)

At 19 the arithmetic ordinary representation has an unramified quotient and a stable line of inertia weight $2e$. Dualizing and twisting puts the stable line of $W$ at weight $+e$ and the quotient at $-e$. The twists here are unramified at 19. For every local finite extension, restriction of $\kappa_{19}$ to inertia still has infinite image. The differences between any two weights are $0,\pm2e$, each distinct from 1. Thus raising the putative identity $\kappa_i=\kappa_j\kappa_{19}$ to any common positive power still gives unequal characters on inertia. This supplies the flag order in $\mathrm{LevelAt}$, its last disjunction and $\mathrm{PotUnl}$ for every place over 19 in the universal quadratic-field clause. [Wiles, 1995, pp. 446 and 480](https://mat.puc-rio.br/~nicolau/olimp/Wiles.pdf) · [Exact potential condition, lines 19–30](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/WeakOfAtt.lean#L19)

At its seed prime $q=7,11$ or 43, the form has conductor exponent one and nontrivial tame central character of conductor exponent one. The Weil–Deligne conductor formula forces a one-dimensional inertia-fixed subspace of $\ker N$: the determinant is ramified, while the codimension of that subspace plus the Swan term is one. Finite inertia acts through the characters $1,\eta_{\rm ar}|_I$ up to the chosen dual convention. The two characters differ, so the commuting nilpotent operator vanishes. Frobenius preserves both lines and the local type is principal series. In the unitary normalization both inducing characters are unitary. Indeed each restricts to a unitary character on the units. Equality of the dual and the complex conjugate of this unitary representation identifies the inducing multisets. Distinct restrictions to units force each character's inverse to be its own complex conjugate. At every spherical prime the unitary normalization has unit-modulus parameters by purity, using an auxiliary coefficient prime for the smooth representation at 19. A finite twist preserves these statements. On the original Galois inertia away from 19 one can use the restrictions of the two *global* characters $\nu,\nu\eta_{\rm ar}^{-1}$ at the seed prime and take the same $\nu$ twice at the other primes. Each factors through $\mathbb Q(\mu_{6622})$. This verifies $\mathrm{LevelAway}$ even when twisting raises the resulting automorphic newlevel. [Carayol, 1986, introduction and main comparison, pp. 409–414](https://archive.numdam.org/item/10.24033/asens.1512.pdf) · [Deligne, 1974, Théorème 8.2](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=31) · [Pinned LevelAway and LevelAt, lines 89–114](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L89)

For $\mathrm{WitAQ}$ fix any quadratic CM field $L/\mathbb Q$ for which $W|_{G_L}$ is irreducible. Cyclic base change of the finite twist of the seed is cuspidal: the exceptional quadratic automorphic-induction case would give a reducible restriction by attachment and Chebotarev. Each finite principal-series character base changes by the local norm. Thus the unitary normalization has toral support of absolute value one at every finite place of $L$. The pinned $\mathrm{algSat}$ for rank two multiplies smooth Satake parameters by $q_v^{1/2}$, and the geometric eigenvalues of $W$ have absolute value one. Consequently the base change normalized to the attachment has all smooth inducing values of modulus $q_v^{-1/2}$. The single choice $t=-1/2$ satisfies the strict window at all places. Strong multiplicity one identifies any cusp representation satisfying the same almost-everywhere attachment with this normalization. This proves the universal $\mathrm{WitA}$ conclusion for the stated $L$, including its local implications at primes over 19. [Langlands, 1980, §2, local (e) and global (A)–(C)](https://publications.ias.edu/sites/default/files/base-change-for-gl2_rpl_2.pdf#page=16) · [Pinned $\mathrm{algSat}$, lines 69–82](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L69) · [Pinned $\mathrm{WinAt}$, lines 38–41](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/LeviSmoothLocalization/WinUpDown.lean#L38)

For either split prime, the constructed trace has $s\equiv t$ in a common residual field. Purity gives $|s|\le3$ at every complex embedding, while $|t|\ge p^e-1-p^{-e}>3$. On any other element of the same residual matching set use the stated separating hypothesis to guarantee $s\ne t$. The oriented cubic and the cyclotomic powers take values in $\mathbb Q_{19}$, so $t\in\mathbb Q_{19}$. For each distinct conjugate of $s$ over $\mathbb Q_{19}$, choose an extension of the embedding to the algebraic closure and take the resulting conjugate representation. All the above conditions hold, using the matching conjugate forms and finite characters at the same complex embedding. Their distinct values at $\sigma$ make them pairwise nonisomorphic. The product of differences equals $N_{\mathbb Q_{19}(s)/\mathbb Q_{19}}(s-t)$, which is nonzero and belongs to $19\mathbb Z_{19}$ because $s-t$ is in the maximal ideal. Their normalized valuations therefore sum to at least one, paying the original full length in the inequality with factor two. Taking conjugates of the value field counts each value once even if the full Hecke field is larger.

## PARI/GP replay

The following self-contained calculation passed in PARI/GP 2.19.1. The last two output rows are $[3,43,[11,1,3],14,1]$ and $[31,11,[11,11,0],10z+9,12z+4,13z+8,15]$. The search exponent 210 is the least common multiple of the orders of 31 modulo 7, 11 and 43. The check of the explicit twist uses just 7 and 11. These computations are new, and their inputs derive from the pre-release methods above.

```gp
default(parisizemax, "500M");
must(v,msg) = if(!v,error(msg));
target(p) = {
  my(h=Mod(7,19)^(znlog(Mod(p,7),Mod(3,7))+znlog(Mod(p,43),Mod(3,43))));
  my(y=h*Mod(p,19)^6);
  [lift(h),lift(y),lift(1+y+1/y)]
}
check3() = {
  my(S=mfinit([43,13,-43],0), n=mfdim(S), M=mfheckemat(S,[3,19]));
  my(T=M[1],U=M[2],L=T-14*matid(n));
  must(n==43 && denominator(T)%19 && denominator(U)%19,"nonintegral 3");
  my(V=matker(Mod(1,19)*L));
  must(matsize(V)[2]==1 && matrank((U*Mod(1,19))^n*V)==1,"ordinary 3");
  must(valuation(matdet(L),19)==1,"det 3");
  print([3,n,target(3),14,valuation(matdet(L),19)]);
}
check31() = {
  my(S=mfinit([11,13,Mod(2,11)],0),n=mfdim(S),A=mfheckemat(S,[31,19]));
  must(n==11,"dimension 31");
  for(h=1,2,for(i=1,n,for(j=1,n,must(valuation(denominator(Vec(lift(A[h][i,j]))),19)==0,"nonintegral coefficient"))));
  my(P=Mod(1,19)*(t^2+4*t+1),z=ffgen(P,'z));
  must(fforder(z)==10 && subst(polcyclo(10,t),t,z)==0,"root");
  my(T=matrix(n,n,i,j,subst(lift(A[1][i,j]),'t,z)+0*z));
  my(U=matrix(n,n,i,j,subst(lift(A[2][i,j]),'t,z)+0*z));
  my(V=matker(T^210-matid(n)),a=10*z+9,b=12*z+4,c=13*z+8);
  must(matsize(V)[2]==1 && T*V==a*V && U*V==b*V && b!=0,"eigenline");
  must(c*a==-1 && fforder(c)==15 && (8*z^0)^4*(z^2)^6==c,"twist");
  must(znlog(Mod(31,7),Mod(3,7))==1 && znlog(Mod(31,11),Mod(2,11))==6,"logs");
  print([31,n,target(31),a,b,c,fforder(c)]);
}
must(kronecker(-11,3)==1 && kronecker(-11,31)==1,"splitting");
must(target(3)==[11,1,3] && target(31)==[11,11,0],"target");
check3();
check31();
quit
```

