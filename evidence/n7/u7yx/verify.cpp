#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <ctime>
// The opening exchange uses a different grid and operator family.
namespace flips {
#define N7_FOURINC_HELPERS_ONLY
#include "../seven_fourinc/verify.cpp"
}
#define U7XY_PROBE
#include "../u7xy/verify.cpp"
namespace ex {
I swapCnt;
void setup(int m){
 init(m);
 for(int j=0;j<3;j++)if(order[j]==1)order[j]=2;
}
bool trimB(Arr &p){
 auto &[x,y,z,t,c,d,e]=p;
 for(int j=0;j<3;j++){
  auto sort=[](R&a,R&b){a.h=min(a.h,b.h);b.l=max(a.l,b.l);};
  sort(e,p[5-bca]);sort(p[order[0]],p[order[1]]);sort(p[order[1]],p[order[2]]);
  p[order[2]].l=max(p[order[2]].l,8*S/13);
  x.h=min(x.h,2*y.h); y.l=max(y.l,x.l/2);
  for(auto a:p)if(a.h<a.l)return false;
 }
 return true;
}
bool flip(Arr p){
 static_assert(S==4*flips::S);
 auto [x,y,z,t,c,d,e]=p;
 auto conv=[](R a){return flips::R(a.l/4,up(a.h,4));};
 R r=hi(R(S/2,S/2),lo(1,y/x));
 return flips::increasing::Swap{}.diff({conv(x),conv(r),conv(z),conv(c),conv(d),conv(e),conv(t)})>0;
}
void visitY(Arr p,int dep=0){
 if(!trimB(p))return;
 auto [x,y,z,t,c,d,e]=p;
 if(++n>30000000||dep>67){
   printf("[FAIL] visits%lld dep%d",n,dep);for(auto a:p)printf(" %.5f:%.5f",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 maxdep=max(maxdep,I(dep));
 if(flip(p)){++swapCnt;return;}
 A a{x,y,z,1,c,d};
 Ind rot{1,mode&2?2:0,mode&2?0:2,3,4+bca,5-bca};
 Ind sorted{order[0],order[1],order[2],3,1,5-bca};
 if(uw::direct(a,place(a,sorted),e,t)||uw::direct(a,place(a,rot),e,t)){dirs++;return;}
 dim=-1;
 // The old second ballot must be active on the entire center segment.
 I mx=(x.l+x.h)/2,my=(y.l+y.h)/2;
 if(dep>5&&mx<=2*my){
   if(centeredTest(a,t,rot)||centeredTest(a,t,sorted)){centered++;return;}
 }
 int k=dim;
 if(k<0){
   const int wt[]={6,8,5,2,4,4,1};
   k=0;for(int j=1;j<7;j++)if(wt[j]*(p[j].h-p[j].l)>wt[k]*(p[k].h-p[k].l))k=j;
 }
 I mid=(p[k].l+p[k].h)/2;check(mid>p[k].l);
 Arr b=p;p[k].h=b[k].l=mid;
 visitY(b,dep+1); visitY(p,dep+1);
}
void one(int m){
 setup(m);R lower(0,S/2),high(S/2,S),v(0,S);
 Arr p{high,lower,high,v,bca?lower:high,bca?high:lower,lower};
 n=swapCnt=centered=dirs=maxdep=0;
 visitY(p);
 printf("[PASS] mode %d visits %lld swaps %lld center %lld direct %lld depth %lld\n",m,n,swapCnt,centered,dirs,maxdep);fflush(stdout);
}
}
#ifndef U7YX_PROBE
int main(int argc,char**argv){
 if(argc==1){for(int m=0;m<12;m++)ex::one(m);return 0;}
 for(int i=1;i<argc;i++){
   char *end;
   long m=strtol(argv[i],&end,10);
   if(end==argv[i]||*end||m<0||m>11)return 2;
   ex::one(m);
 }
}
#endif
