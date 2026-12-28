#define PUSH_SIX_PROBE
#include "verify.cpp"
int main(){
 using namespace ext;
 int lead;
 while(scanf("%d",&lead)==1){
   m=lead;ext::Box b;
   for(auto&v:b){
     I l,h;check(scanf("%lld%lld",&l,&h)==2);
     v={l,h};
   }
   auto Q=g(b,false),P=g(b,true);
   ext::Box d={P.v-Q.v,P.d[5]-Q.d[2],P.d[2]-Q.d[5],P.d[4]-Q.d[4],P.de-Q.de,P.t-Q.t};
   R s=0;
   for(int i=0;i<6;i++)s=s+d[i]*pt(b[i].h-b[i].l);
   auto H=b;H[1]=H[2]=R(b[1].l,b[2].h);
   auto X=g(H,false);
   printf("%lld %lld %lld %lld %lld %lld %lld\n",Q.g.l,Q.g.h,P.g.l,P.g.h,s.l,s.h,X.d[2].l-X.d[5].h);
 }
}
