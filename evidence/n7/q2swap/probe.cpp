#define Q2SWAP_PROBE
#include "verify.cpp"
int main(){
 Cube b;
 for(;;){
   for(auto &v:b){
     I l,h;
     if(scanf("%lld%lld",&l,&h)!=2)return 0;
     v=R(l,h);
   }
   printf("%lld\n",sw::Flip{}.margin(b));
 }
}
