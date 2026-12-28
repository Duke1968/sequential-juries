#define N7_THIRDLOW_PROBE
#include "verify.cpp"

int main(){
    using namespace trial;
    for(;;){
        U7 b;
        if(scanf("%lld",&b[0].l)!=1)break;
        check(scanf("%lld",&b[0].h)==1);
        for(int k=1;k<7;k++)check(scanf("%lld%lld",&b[k].l,&b[k].h)==2);
        auto [x,y,w,c,d,e,t]=b;
        check(c.l>0 && 2*x.l>=w.h && w.h<=S/2 && 2*y.l>=x.h);
        R f[]={x,y,w,c,d,e};sortR(f);
        I inc=mul(mul(mul(m0(t.h,S),m0(t.h,y.h)),m0(t.h,x.h)),sqlo(w.l))/4;
        I net=inc-extraold(x,y,w,c,d,e,t)-extranew(x,y,w,c,d,e,t);
        check(extra(x,y,w,c,d,e,t)==(net>0));
        printf("%lld %lld %lld\n",net,sortedGain(b,f),pending(b));
    }
    return 0;
}
