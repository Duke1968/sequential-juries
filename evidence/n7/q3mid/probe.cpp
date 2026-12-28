#define Q3MID_PROBE
#include "verify.cpp"
int main(){
 B b;
 while(scanf("%lld%lld",&b[0].l,&b[0].h)==2){
    for(int i=1;i<7;i++)check(scanf("%lld%lld",&b[i].l,&b[i].h)==2);
    auto [x,y,w,a,c,e,t]=b;
    R h=hull(w,y);
    R rate=trial::rate2(half(x),w,y,t);
    R tail=trial::dtail(half(x),h,h,a,c,e,t);
    bool good=nine::sufficient(b);
    B box=b;
    printf("%d %d %d %lld %lld %lld\n",good,trial::switch24(b),
           midfour::trim(box)&&midfour::test(box),rate.l,tail.l,tail.h);
 }
}
