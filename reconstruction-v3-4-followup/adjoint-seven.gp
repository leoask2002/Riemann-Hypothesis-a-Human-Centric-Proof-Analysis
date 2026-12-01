\\ PARI/GP 2.19.1, gp -fq adjoint-seven.gp
p=19; degree=7; q=[7,11,43]; ords=[6,10,42]; gens=[3,2,3];
A=ffgen(Mod(1,p)*polcyclo(7),'a);
{
for(c=1,18,
  z5=(A+c)^((p^6-1)/5);
  if(z5!=1,break)
)}
g=8*z5*A; coeff=[175,21,85];
if(fforder(g)!=210 || g^175!=8 || g^21!=-z5 || g^85!=8*A,error("root orientation"));
roots=vector(210,i,g^(i-1));
logs=vector(3,i,my(v=vector(q[i]));for(j=0,ords[i]-1,v[lift(Mod(gens[i],q[i])^j)]=j);v);
seeds=List(); targetCounts=vector(3);
{
for(mask=1,7,
  f=prod(i=1,3,if(bittest(mask,i-1),q[i],1));
  pol=sum(j=0,degree,binomial(degree,j)*bernfrac(j)*Mod(f,p)^(j-1)*'x^(degree-j));
  units=select(a->gcd(a,f)==1,[1..f]);
  exps=vector(#units,n,vector(3,i,if(bittest(mask,i-1),logs[i][units[n]%q[i]],0)));
  weights=vector(#units,n,lift(subst(pol,'x,Mod(units[n],p))));
  tested=0; zeros=0;
  for(i=0,5,for(j=0,9,for(k=0,41,
    if((i+j+k)%2==0 || (i>0)+2*(j>0)+4*(k>0)!=mask,next);
    v=[i,j,k];tested++;buckets=vector(210);
    for(n=1,#units,
      s=sum(h=1,3,coeff[h]*v[h]*exps[n][h])%210;
      buckets[s+1]+=weights[n]
    );
    value=sum(z=0,209,(buckets[z+1]%p)*roots[z+1]);
    if(value==0,zeros++;listput(seeds,v))
  )));
  print([f,tested,zeros])
)}
seeds=vecsort(Vec(seeds));
if(seeds!=[[0,1,14],[0,9,14],[2,5,0],[3,5,35],[4,0,21],[5,5,7]],error("characters"));
print("six characters ",seeds);
tame=select(v->v[2]%5==0,seeds); coverage=[0,0,0,0];
projective(v,b,z)=Mod(z,p)*g^(sum(h=1,3,v[h]*coeff[h]*b[h])%210);
traceAd(y)=1+y+1/y;
{
for(u=0,5,forstep(v=0,9,2,for(w=0,41,foreach([1,7,11],z,
  b=[u,v,w]; chi=Mod(z,p)*Mod(7,p)^(u+w); target=traceAd(chi);
  matched=sum(i=1,#tame,traceAd(projective(tame[i],b,z))==target)>0;
  if(target==0,coverage[1]++;coverage[2]+=matched,coverage[3]++;coverage[4]+=matched);
  if(target!=0,next);
  targetCounts[1]++;
  if(!sum(i=1,#seeds,traceAd(projective(seeds[i],b,z))==0),targetCounts[2]++);
  if(!sum(i=1,#tame,traceAd(projective(tame[i],b,z))==0),targetCounts[3]++)
))))}
print("target zero; six miss; four miss ",targetCounts);
if(targetCounts!=[2520,238,280],error("coset totals"));
print("four adjoints: zero total/covered, three total/covered ",coverage);
if(coverage!=[2520,2240,1260,700],error("all-target coverage"));
P=449; b=vector(3,h,logs[h][P%q[h]]); z=Mod(P,p)^6; tameValue=Mod(7,p)^(b[1]+b[3]);
degrees=vector(#seeds,i,fforder(projective(seeds[i],b,z)));
print("prime,split,logs,omega^6,psi,target,ratio orders ",[P,kronecker(-11,P),b,lift(z),lift(tameValue),lift(traceAd(z*tameValue)),degrees]);
if(!isprime(P)||kronecker(-11,P)!=1||degrees!=[15,15,1,6,2,6]||traceAd(z*tameValue)!=0,error("separating prime"));
{
my(b=[0,0,1],z=11,miss=0);
my(check=vector(#tame,h,traceAd(projective(tame[h],b,z))));
if(check!=[0,18,2,2] || traceAd(Mod(z,19)*7)!=3,error("missed trace at target three"));
forstep(u=0,5,2,forstep(v=0,9,2,forstep(w=1,41,2,
  if(w%3,
    b=[u,v,w];z=lift(Mod(7,19)^(-u-w));
    if(traceAd(Mod(z,19)*Mod(7,19)^(u+w))!=3,error("target"));
    for(h=1,#tame,
      my(t=traceAd(projective(tame[h],b,z)));
      if(t==3||t==-3,error("signed adjoint match"))
    );
    miss++
  )
)));
if(miss!=210,error("class count"));
print("common-miss abelian coordinates ",miss);
}
quit;
