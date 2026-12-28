#define Q2SIXHIGH_PROBE
#include "verify.cpp"

int main(){
 using namespace mix2;
 B b;
 for(;;){
   for(auto &v:b){
      I l,h;
      if(scanf("%lld%lld",&l,&h)!=2)return 0;
      v=R(l,h);
   }
   G o=score(b,{0,1,2,3,4,5},true),p=score(b,{1,2,4,0,3,5},false);
   R d(0,0);
   for(int i=0;i<7;i++){
     R slope=i==6?p.t-o.t:p.d[i]-o.d[i];
     d=d+slope*pt(b[i].h-b[i].l);
   }
   bool s=b[4].h<=13*S/16&&b[3].l>=S/16&&(b[6]*b[4]*b[4]).h<=3*S/4&&mix2::extras::sorting(b);
   printf("%lld %lld %lld %lld %lld %lld %d %d\n",o.g.l,o.g.h,p.g.l,p.g.h,d.l,d.h,s,mix2::swap34(b));
 }
}
