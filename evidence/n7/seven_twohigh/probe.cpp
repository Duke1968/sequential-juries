#define N7_TWOHIGH_PROBE
#include "verify.cpp"
int main(){
 int m;
 while(scanf("%d",&m)==1){
   Box b;
   for(auto& x:b)check(scanf("%lld%lld",&x.l,&x.h)==2);
   printf("%lld\n",Exchange{}.check4(b,m));
 }
 return 0;
}
