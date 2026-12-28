// Enclose each rational point in its one-unit grid box.
#define T4BCA_PROBE
#include "../t4bca/swap.cpp"
int main(){
 I x[7];
 while(std::scanf("%lld",x)==1){
   for(int i=1;i<7;i++)if(std::scanf("%lld",x+i)!=1)return 2;
   Cube box;
   for(int i=0;i<7;i++){
      I hi=i==0||i==3||i==4||i==5 ? S/2 : S;
      check(x[i]>=0&&x[i]<=hi);
      box[i]=R(x[i],min(hi,x[i]+1));
   }
   std::printf("%lld\n",t4lower(box,true));
 }
}
