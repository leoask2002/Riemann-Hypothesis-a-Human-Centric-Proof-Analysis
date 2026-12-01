\\ Check whether ordinary type-II seeds can pay at the adjoints' missed prime.
\\ The rational prime splits in K, so either prime over it has residue degree one.
default(parisizemax,"1G");
{
my(P=449,ell=19,s=Mod(1,ell),z=Mod(P,ell)^6);
for(i=1,3,
  my(q=[7,11,43][i],space=mfinit([q,13,-q],0),n=mfdim(space));
  my(A=mfheckemat(space,[P,ell]),T=A[1],U=A[2],Id=matid(n));
  if(valuation(denominator(T),ell)>0||valuation(denominator(U),ell)>0,error("nonintegral basis"));
  foreach([1,-1,7,-7,11,-11],twist,
    my(ker=matker(s*Id+twist*T/z),dim=matsize(ker)[2]);
    my(ord=matrank((s*U)^n*ker));
    print([q,twist,dim,ord])
  );
  my(ker210=matker((s*T)^210-s*Id));
  print(["all twists",q,matsize(ker210)[2],matrank((s*U)^n*ker210)])
)
}
subred(A,z)=matrix(matsize(A)[1],matsize(A)[2],i,j,subst(lift(A[i,j]),'t,z)+z^0-1);
{
my(P=449);
for(i=1,3,
  my(q=[7,11,43][i]);
  foreach(divisors(q-1),h,
    if(h%2==0,
      my(S=mfinit([q,13,znprimroot(q)^((q-1)/h)],0));
      my(A=mfheckemat(S,[P,19]),fac=factor(Mod(1,19)*mfparams(S)[5])[,1]);
      if(q==11 && h==10,
        for(k=1,2,for(ii=1,mfdim(S),for(jj=1,mfdim(S),
          if(valuation(denominator(lift(A[k][ii,jj])),19)>0,error("nonintegral seed coefficient"))
        )))
      );
      for(j=1,#fac,
        my(z=ffgen(fac[j],'z),T=subred(A[1],z),Id=matid(mfdim(S))*z^0);
        my(gpoly=gcd(charpoly(T),(z^0*x)^210-z^0),n=poldegree(gpoly),o=0);
        if(n>0,
          my(U=subred(A[2],z),V=matker(T^210-Id));
          o=matrank(U^mfdim(S)*V);
          if(q==11 && h==10 && j==1,
            if(matsize(V)[2]!=1||o!=1,error("ordinary eigenspace"));
            my(y=matinverseimage(V,T*V)[1,1],a19=matinverseimage(V,U*V)[1,1],root=ffprimroot(z)^12);
            my(pair=0);
            for(a=0,9,for(b=0,5,if(pair==0 && root^(18*a+95*b)*y==-1,pair=[a,b])));
            if(pair==0||fforder(root)!=30||a19==0,error("twist or ordinarity"));
            if(lift(fac[j])!=('t^2+4*'t+1) || y!=13*z+6 || a19!=12*z+4 || fforder(y)!=30,error("seed eigenvalues"));
            if(subst(charpoly(T),x,y)!=0 || subst(deriv(charpoly(T)),x,y)!=10 || root!=6*z+11,error("root or derivative"));
            if(root^416*y!=-1 || fforder(root^416)!=15 || mfdim(S)!=11,error("marked twist"));
            print(["witness",lift(fac[j]),y,a19,fforder(y),root,pair,fforder(root^(18*pair[1]+95*pair[2])),
              subst(deriv(charpoly(T)),x,y)!=0,mfdim(S)])
          )
        );
        print(["prime character",q,h,j,n,o])
      )
    )
  )
)
}
quit;
