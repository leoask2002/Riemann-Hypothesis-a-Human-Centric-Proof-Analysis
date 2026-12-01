default(parisizemax,"1G");
test(q) = {
  my(S=mfinit([q,13,-q],0), m=mfdim(S), A=mfheckemat(S,[13,19]));
  my(chi13=kronecker(-q,13), d=13^12, I=matid(m), T=A[1], U=A[2]);
  forstep(j=1,3,1,
  my(twist=[1,7,11][j], M=twist*T^2+(1-2*twist*chi13)*d*I);
  my(V=valuation(matdet(M),19));
  print([q,m,chi13,twist,V,valuation(denominator(T),19),valuation(denominator(U),19)]);
  if(denominator(M)%19 && denominator(U)%19,
    my(B=matker(Mod(1,19)*M), shape=matsize(B));
    print(["local dimension, ordinary rank",shape[2],matrank(Mod(1,19)*U^m*B)]);
  ));
  if(q==7,
    my(H=mfheckemat(S,[3,31]));
    my(B=matker(Mod(1,19)*(11*T^2+(1-22*chi13)*d*I)));
    print(["selected packet",charpoly(matinverseimage(B,Mod(1,19)*H[1]*B)),charpoly(matinverseimage(B,Mod(1,19)*H[2]*B)),charpoly(matinverseimage(B,Mod(1,19)*U*B))]);
    print(["T13mod6859",Vec(lift(Mod(1,19^3)*T))]);
    print(["T19mod19",Vec(lift(Mod(1,19)*U))]);
  );
}
for(i=1,3,test([7,11,43][i]));
quit
