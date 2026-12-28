#include "../six_positions/bounds.cpp"

// Insertion through four, using D and the coarser I from six_highz.
I derivative(I t,I h){
 I a=mulup(t,mulup(h,h));
 return 3*S/4-up(a,4)+mul(a,a)/16;
}
I through4(R x,R z,R t,R H){
 I B=max(x.h,z.h),Q=max(min(x.h,z.h),H.h);
 I M=S/4+up(3*mulup(x.h,x.h),16);
 I lambda=x.l>z.h?down((x.l-z.h)*S,S-z.h):0;
 I cost=up((S-lambda)*up(S+B,4)+lambda*13*S/32,S);
 I D=mul(S-z.h,max<I>(0,S-cost-up(M*S,z.l)))/4;
 return D+mul(derivative(t.h,B),mul(derivative(t.h,Q),mul(H.l,H.l)))/16;
}
I lo(R p,I u,I v){I a=u>=v?p.l:p.h;return down(a*u+(S-a)*v,S);}
// Fifth-vote gain at J. It suffices to retain fourth-vote dissent.
I fifth(R x,R z,R t,R H,R J){
 R b{max(x.l,z.l),max(x.h,z.h)},one{S,S};
 R q{max(min(x.l,z.l),H.l),max(min(x.h,z.h),H.h)};
 R r{min(H.l,min(x.l,z.l)),min(H.h,min(x.h,z.h))};
 R v=half(r);
 I f[2];
 for(int i=0;i<2;i++){
   R u=i?km(v,q,t):plusK(v,q,t);
   I e[2];
   for(int j=0;j<2;j++){
     R V=j?km(u,b,t):plusK(u,b,t);
     e[j]=mul(S-prob(V,one,t).h,g(J.l,km(V,one,t).h));
   }
   f[i]=lo(prob(u,b,t),e[0],e[1]);
 }
 return lo(prob(v,q,t),f[0],f[1]);
}
using C=std::array<R,5>;
bool late;
I old4(R x,R z,R t,R H,R J){
 R one{S,S},v=half(x),u=plusK(v,one,t),a=km(v,one,t);
 R P=prob(v,one,t),Q=prob(u,z,t),R0=prob(a,z,t);
 I y=km(u,z,t).l,b=km(a,z,t).l,c=plusK(u,z,t).l,d=plusK(a,z,t).l;
 I ma=mulup(P.h,S-Q.l),mb=mulup(S-P.l,S-R0.l),best=0;
 I seq[]={J.h,J.h,J.h,H.h};
 do{
  if(late&&seq[0]==H.h)continue;
  I U=future(y,t.l,seq,4),V=future(b,t.l,seq,4);
  I f=mulup(ma,U)+mulup(mb,V);
  if(!late&&c<H.h)f+=mulup(mulup(P.h,Q.h),future(c,t.l,seq,4));
  if(d<H.h)f+=mulup(mulup(S-P.l,R0.h),future(d,t.l,seq,4));
  best=max(best,f);
 }while(std::next_permutation(seq,seq+4));
 return best;
}


bool better(C b){
 auto [x,z,t,H,J]=b;
 I d=through4(x,z,t,H),old=old4(x,z,t,H,J);
 return d>old||d+fifth(x,z,t,H,J)>old;
}
I visits=0,deepest=0;
void checkBox(C b,int dep=0){
 if(b[3].l>b[0].h)return;
 b[0].l=max(b[0].l,b[3].l);
 b[3].h=min(b[3].h,b[0].h);
 if(++visits>8000000||dep>78){
   printf("[FAIL] unresolved at %lld depth %d",visits,dep);for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(better(b)){deepest=max(deepest,I(dep));return;}
 const int W[]={6,8,2,7,late?1:5};
 int k=0;
 for(int i=1;i<5;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;checkBox(b,dep+1);
 b[k]=R(m,h);checkBox(b,dep+1);
}
int main(){
 R u(0,S);
 for(int j=0;j<3;++j){
    visits=deepest=0;late=j==2;
    R h(0,S/4);
    checkBox({R(2*S/3,S),R(5*S/6,S),u,R(j==2?3*S/4:(j?S/2:3*S/8),j==2?S:(j?3*S/4:S/2)),h});
    printf("[PASS] second chart %d, %lld nodes, depth %lld\n",j,visits,deepest);
    fflush(stdout);
 }
 return 0;
}
