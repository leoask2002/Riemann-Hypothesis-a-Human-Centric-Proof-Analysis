\\ PARI/GP 2.19.1. Run "gp -fq one-char.gp" from a clean directory.
P = x^3 + 65*x^2 - 498*x + 216;
B = bnfinit(P,1);
certificate = [B.disc, B.no, B.cyc, bnfcertify(B)];
if(certificate != [32706961,171,[57,3],1], error("class-group certificate"));
print(certificate);
S = nfgaloisconj(B);
Qtest = [3011, 4903, 2927];
expected = [7, 11, 11];

{
  for(i=1, #Qtest,
    q = Qtest[i];
    if(!isprime(q) || poldisc(P)%q==0, error("bad Frobenius prime"));
    hits = 0;
    for(j=1, #S,
      if(Mod(Mod(1,q)*S[j],P) == Mod(Mod(1,q)*x,P)^q,
        hits++;
        image = nfgaloisapply(B,S[j],B.gen[1]);
        coords = bnfisprincipal(B,image,0);
        scalar = coords[1]%19;
        if(scalar != expected[i], error("wrong Frobenius scalar"));
        print([q, scalar])
      )
    );
    if(hits != 1, error("Frobenius ambiguity"))
  )
}

if(3011%301 != 1 || Mod(3011,19)^(-6) != Mod(7,19) || Mod(3011,19)^(-12) != Mod(11,19), error("local exponent"));
if(4903%7 != 3 || 4903%(19*43) != 1 || 2927%43 != 3 || 2927%(19*7) != 1, error("character generators"));
if(znorder(Mod(3,7)) != 6 || znorder(Mod(3,43)) != 42, error("primitive roots"));
log7 = znlog(Mod(169,7), Mod(3,7));
log43 = znlog(Mod(169,43), Mod(3,43));
psiQ = Mod(7,19)^(log7+log43);
PsiQ = psiQ * Mod(169,19)^6;
last = lift([psiQ, PsiQ, PsiQ+1+1/PsiQ]);
if(last != [7,11,0], error("residual trace"));
print(last);
quit(0);
