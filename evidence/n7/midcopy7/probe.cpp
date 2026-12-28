// Exact-profile checks, separate from exhaustive coverage.
#define MIDCOPY7_PROBE
#include "verify.cpp"

int main(){
 int j,threshold;
 I delta;
 while(std::scanf("%d %d %lld",&j,&threshold,&delta)==3){
   B b;
   for(R& v:b){I n;check(std::scanf("%lld",&n)==1);v=pt(n);}
   ex::Ind id;
   for(int& i:id)check(std::scanf("%d",&i)==1);
   if(threshold)b[2]=plusK(half(b[0]),b[1],b[3]);
   B narrowed=b;check(mid::trim(narrowed));
   R old=qq::midpoint(b,{0,1,2,3,4,5}),fresh=qq::midpoint(b,id);
   if(threshold)b[2].l-=delta;
   b[j].h+=delta;
   A a{b[0],b[1],b[2],1,b[4],b[5]};
   auto o=ex::Tree{a,b[3],b[6]}.go();
   auto f=ex::Tree{ex::place(a,id),b[3],b[6]}.go();
   R slope=f.de-o.de;
   if(j<6){
     int k=0;while(id[k]!=j)++k;
     slope=f.d[k]-o.d[j];
   }
   std::printf("%lld %lld %lld %lld %lld %lld\n",old.l,old.h,fresh.l,fresh.h,slope.l,slope.h);
 }
}
