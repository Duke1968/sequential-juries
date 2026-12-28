#define V3SIX_PROBE
#include "verify.cpp"

int main() {
    long long a[6];
    while (scanf("%lld",a)==1){
        promoted::Box b;
        for(int i=0;i<6;i++){
            if(i && scanf("%lld",a+i)!=1)return 1;
            b[i]=promoted::R(a[i],a[i]+1);
        }
        if(promoted::test(b)){puts("1");continue;}
        auto conv=[](promoted::R q){return R(4*q.l,4*q.h);};
        bool ok=direct6::test({conv(b[0]*b[3]),conv(b[1]),conv(b[5]),conv(b[4]),conv(b[2]),conv(b[3]),0});
        puts(ok?"2":"0");
    }
}
