#define ADJACENT_CHECKS
#include "../seven_adjacent/verify.cpp"

int main(){
 int s;
 I radius;
 while(scanf("%d%lld",&s,&radius)==2){
    Cube b;
    for(R& r:b){
       I k;check(scanf("%lld",&k)==1);
       r=R(max<I>(0,k-radius),min(S,k+radius+1));
    }
    b[0].l=max(b[0].l,S/4);
    b[1].l=max(b[1].l,5*S/6);
    b[2].l=max(b[2].l,5*S/8);
    check(!reduce2(b,s));
    if(6*b[0].l>=5*S)b[2].h=min(b[2].h,up(5*S,6));
    if(6*b[2].l>=5*S)b[0].h=min(b[0].h,up(5*S,6));
    for(R v:b)check(v.l<=v.h);
    Adj test;
    int swap=test.better(b);
    I moment=test.moment4(b[0],b[1],b[2]).l;
    printf("%d %d %lld",swap,int(fast2(b)),moment);
    for(R r:b)printf(" %lld %lld",r.l,r.h);
    puts("");
 }
}
