\\ PARI/GP 2.19.1. Run gp -fq solvable-bernoulli.gp.
\\ For every primitive odd tame character, test B_{13,eta} mod 19.
default(parisizemax,"450M");
p=19;
A=ffgen(ffinit(p,6));
generator=ffprimroot(A);
levelPrimes=[7,11,43];
orders=[6,10,42];
generators=[3,2,3];
roots=vector(210,i,(generator^((p^6-1)/210))^(i-1));
logs=vector(3,i,my(v=vector(levelPrimes[i]));for(j=0,orders[i]-1,v[lift(Mod(generators[i],levelPrimes[i])^j)]=j);v);
expected=[3,5,22,21,102,184,923];
{
for(mask=1,7,
  f=prod(i=1,3,if(bittest(mask,i-1),levelPrimes[i],1));
  pol=sum(j=0,13,binomial(13,j)*bernfrac(j)*Mod(f,p)^(j-1)*'x^(13-j));
  units=select(a->gcd(a,f)==1,[1..f]);
  exps=vector(#units,n,vector(3,i,if(bittest(mask,i-1),logs[i][units[n]%levelPrimes[i]],0)));
  weights=vector(#units,n,lift(subst(pol,'x,Mod(units[n],p))));
  tested=0; zeros=0; represented=0;
  for(i=0,5,for(j=0,9,for(k=0,41,
    if((i+j+k)%2==0 || (i>0)+2*(j>0)+4*(k>0)!=mask,next);
    v=[i,j,k]; tested++;
    m=lcm(vector(3,h,orders[h]/gcd(orders[h],v[h])));
    orbitSize=znorder(Mod(p,m));
    if(sum(h=1,orbitSize-1,lex(vector(3,n,(v[n]*p^h)%orders[n]),v)<0),next);
    represented+=orbitSize;
    buckets=vector(210);
    for(n=1,#units,
      s=sum(h=1,3,(210/orders[h])*v[h]*exps[n][h])%210;
      buckets[s+1]+=weights[n]
    );
    value=sum(z=0,209,(buckets[z+1]%p)*roots[z+1]);
    if(value==0,zeros+=orbitSize;print("vanishing character: ",v))
  )));
  print([f,tested,zeros]);
  if(tested!=expected[mask] || represented!=tested || zeros!=0,error("unexpected enumeration"))
)
}
quit;
