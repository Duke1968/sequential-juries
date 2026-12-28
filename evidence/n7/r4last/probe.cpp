#define SORT_PROBE
#include "sorting.cpp"
int main(){
 using namespace frontier;
 I b,t,h,r,g;
 while(scanf("%lld%lld%lld%lld%lld",&b,&t,&h,&r,&g)==5){
    constexpr I d=S/1024;
    Margins m{R(b-d,b+d+1),R(max<I>(0,t-3*d),min(S/4,t+3*d+1))};
    m.grid(d);
    printf("%lld %lld %lld\n",m.low(m.L,h,h+1),m.low(m.V,r,r+1),m.low(m.V,g,g+1));
 }
}
