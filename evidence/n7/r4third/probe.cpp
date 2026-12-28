#define LOW_SUCCESSOR_PROBE
#include "verify.cpp"
int main(){
 using namespace low_successor;
 I n[7];
 while(std::scanf("%lld",&n[0])==1){
   B b;
   for(int i=0;i<7;i++){
     if(i && std::scanf("%lld",n+i)!=1)return 2;
     I d=i==6 ? 100000000 : 10000;
     b[i]=R(down(n[i]*S,d),up(n[i]*S,d));
   }
   if(!trim(b))return 2;
   auto [base,cba,bca,fresh]=scores(b);
   printf("%lld %lld %lld %lld\n",base,cba,bca,fresh);
 }
}
