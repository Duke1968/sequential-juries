#define THIRD_DIRECT_PROBE
#include "verify.cpp"
int main(){
 using namespace third_direct;
 I n[7];
 while(std::scanf("%lld",&n[0])==1){
   B b;
   for(int i=0;i<7;i++){
     if(i && std::scanf("%lld",n+i)!=1)return 2;
     I d=i==6 ? 100000000 : 10000;
     b[i]=R(down(n[i]*S,d),up(n[i]*S,d));
   }
   auto [x,y,w,a,c,d,t]=b;
   R q=half(x),s(min(y.l,w.l),min(y.h,w.h)),h(max(y.l,w.l),max(y.h,w.h));
   I bound=lead(q,y,w,s,h,t);
   if(y.l>=w.h)bound=max(bound,insert(q,y,w,t));
   printf("%lld %lld %lld\n",bound,tail(q,y,1,w,a,c,d,t,true),tail(q,s,h,1,c,d,a,t,false));
 }
}
