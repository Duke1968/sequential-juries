#define T4BCA_PROBE
#include "swap.cpp"

int main(){
 Cube box;
 I z;
 while(std::scanf("%lld",&z)==1){
    for(int i=0;i<7;i++){
       if(i&&std::scanf("%lld",&z)!=1)return 2;
       box[i]=R(z,z);
    }
    std::printf("%lld\n",t4lower(box));
 }
}
