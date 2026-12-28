#define N7_DEEP_TEST
#include "verify.cpp"

// Internal exchange with check.py. Values in units of 2^-26.
int main(){
 B b;
 while(scanf("%lld%lld",&b[0].l,&b[0].h)==2){
    for(int i=1;i<7;i++)check(scanf("%lld%lld",&b[i].l,&b[i].h)==2);
    check(contract7(b));
    B c=sorted7(b);R t=b[6];
    A best={c[3],c[4],c[5],1,c[2],c[1]};
    printf("%lld %lld %lld %lld %lld\n",old7(b),lower5(best,t),
        lower5({c[3],c[4],1,c[5],c[2],c[1]},t),
        lower(best,t),lower({c[2],c[4],c[5],1,c[3],c[1]},t));
 }
}
