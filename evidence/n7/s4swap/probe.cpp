#define YW_PROBE
#include "high.cpp"
int main(){
 I n;
 while(std::scanf("%lld",&n)==1){
    Cube a;
    for(int i=0;i<7;i++){
       if(i&&std::scanf("%lld",&n)!=1)return 2;
       a[i]=point(n);
    }
    std::printf("%lld\n",Rotate{}.value(a));
 }
}
