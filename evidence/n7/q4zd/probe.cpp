#define Q4ZD_SAMPLE
#include "verify.cpp"
int main(){
 int k;
 while(scanf("%d",&k)==1){
   A b;
   for(auto&v:b){
     I l,h;
     if(scanf("%lld%lld",&l,&h)!=2)return 1;
     v=R(l,h);
   }
   printf("%lld\n",latehigh::conditional(b,k));
 }
}
