default(parisizemax,"1000M");
default(parisize,"128M");
must(v,msg)=if(!v,error(msg));
verify()={
  my(q=77,p=103,b=lift(chinese(Mod(4,7),Mod(-1,11))),G=znstar(q,1),ch=znconreychar(G,b));
  must(b==32 && znconreyconductor(G,b)==77 && charorder(G,ch)==6 && chareval(G,ch,-1)==1/2,"character");
  must(kronecker(-11,p)==1 && Mod(p,19)^6==1,"Frobenius degree/weight");
  my(y=Mod(7,19)^(znlog(Mod(p,7),Mod(3,7))+znlog(Mod(p,43),Mod(3,43)))*Mod(p,19)^6);
  must(y==7 && 1+y+1/y==0,"target");
  my(S=mfinit([q,13,Mod(b,q)],0),n=mfdim(S),A=mfheckemat(S,[p,19]));
  must(n==94,"dimension");
  for(h=1,2,for(i=1,n,for(j=1,n,must(valuation(denominator(Vec(lift(A[h][i,j]))),19)==0,"nonintegral entry"))));
  my(z=Mod(12,19)); must(z^2-z+1==0,"residue embedding");
  my(T=matrix(n,n,i,j,subst(lift(A[1][i,j]),'t,z)+Mod(0,19)));
  my(U=matrix(n,n,i,j,subst(lift(A[2][i,j]),'t,z)+Mod(0,19)));
  my(V=matker(T+matid(n)),C=matinverseimage(V,U*V));
  must(matsize(V)[2]==2 && V*C==U*V && matdet(C)!=0 && matrank(U^n*V)==2,"ordinary eigenspace");
  print([version(),b,n,lift(y),matsize(V)[2],matrank(U^n*V),lift(charpoly(C))]);
}
verify();
quit
