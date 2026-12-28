#define Q2THIRD_PROBE
#include "high.cpp"
int main(){
 int top;
 while(std::scanf("%d",&top)==1){
    B b;
    for(auto &v:b){
       I l,h;
       check(std::scanf("%lld%lld",&l,&h)==2);
       v=R(l,h);
    }
    qopen::dim=-1;
    I lower=top?sthigh::rotate_lower(b):0;
    std::printf("%lld %d\n",lower,int(qopen::test(b)));
 }
}
