#define Q2MID_PROBE
#include "verify.cpp"
int main(){
 uw::Arr p;
 int k;
 while(scanf("%d",&k)==1){
   for(auto&r:p)check(scanf("%lld%lld",&r.l,&r.h)==2);
   auto [x,y,z,t,c,d,e]=p;
   A a{x,y,z,1,c,d};
   auto cv=[](R a){return flips::R(a.l/4,up(a.h,4));};
   R j=half(x)/y,r=lo(1,z/y);
   I active=z.l<plusK(half(x),y,t).h?0:flips::front::Exchange{}.margin({cv(j),cv(y),cv(r),cv(c),cv(d),cv(e),cv(t)});
   printf("%lld %d %d",active,ex::activeY(p),ex::centerY(p));
   ex::G old=ex::Tree{a,t,e}.go();
   int s[]={1,2,4,5};
   std::sort(s,s+4,[&](int i,int l){
     I u=(a[i].l+a[i].h)/2,v=(a[l].l+a[l].h)/2;return u==v?i<l:u<v;
   });
   for(ex::Ind id:{ex::Ind{0,2,1,3,4,5},ex::Ind{s[0],s[2],s[3],3,s[1],0},
                   ex::Ind{s[1],s[2],s[3],3,s[0],0},ex::Ind{s[0],s[1],s[3],3,s[2],0}}){
      auto fresh=ex::freshTree(a,t,id[0]&&x.l<S/16?0:e,id);
      R v=fresh.g-old.g,g=k==6?fresh.de-old.de:fresh.d[k]-old.d[k];
      printf(" %lld %lld %lld %lld",v.l,v.h,g.l,g.h);
   }
   puts("");
 }
}
