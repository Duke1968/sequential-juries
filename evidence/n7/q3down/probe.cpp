#define Q3DOWN_PROBE
#include "verify.cpp"

int main(){
    long long a[6];
    while(scanf("%lld",a)==1){
        promoted::Box b;
        for(int i=0;i<6;i++){
            if(i&&scanf("%lld",a+i)!=1)return 1;
            b[i]=promoted::R(a[i],a[i]+1);
        }
        auto [X,y,c,d,t,H]=b;
        auto V=X*d/2;
        auto p=promoted::qderiv(promoted::bias(V,y,t,1),H,t,c);
        auto m=promoted::qderiv(promoted::bias(V,y,t,-1),H,t,c);
        auto s=promoted::qslope(V,y,t);
        int test=promoted::promote(b);
        if(!test){
            auto conv=[](promoted::R q){return R(4*q.l,4*q.h);};
            if(direct6::test({conv(X*d),conv(y),conv(H),conv(t),conv(c),conv(d),0}))
                test=y.h<=c.h?2:3;
        }
        printf("%d %lld %lld %lld\n",test,p.l,m.l,s.l);
    }
}
