#define ADJACENT_CHECKS
#include "verify.cpp"

int main(){
 for(;;){
    I n[7],radius;
    int s;
    if(scanf("%d%lld",&s,&radius)!=2)break;
    Cube b;
    for(int i=0;i<7;i++){
        check(scanf("%lld",&n[i])==1);
        b[i]={max<I>(0,n[i]-radius),min(S,n[i]+radius+1)};
    }
    if(n[0]<=S/4)b[0].h=min(b[0].h,S/4);
    else for(int i=0;i<3;i++)b[i].l=max(b[i].l,5*S/6);
    check(!reduce2(b,s));
    Adj test;
    int y=test.better(b);
    R x=b[0],z=b[1],w=b[2];
    I three=test.moment3(x,z).l;
    I four=w.l>=5*S/8?test.moment4(x,z,w).l:0;
    printf("%d %d %lld %lld\n",int(fast2(b)),y,three,four);
 }
}
