#define Q4Y_TEST
#include "verify.cpp"
int main(){
 using namespace lone;
 int j;
 while(scanf("%d",&j)==1){
    V b;
    for(auto &a:b){
        I lo,hi;
        if(scanf("%lld%lld",&lo,&hi)!=2)return 1;
        a=R(lo,hi);
    }
    auto [x,y,z,w,l,t]=b;
    I g=lead(x,y,z,w,t,j<2);
    R q=half(x),c=j%2?l:w,d=j%2?w:l;
    R C(max(z.l,l.l),max(z.h,l.h)),D(min(z.l,l.l),min(z.h,l.h));
    I a=tail(q,y,z,c,d,t,true), r=tail(q,j<2?w:y,j<2?y:w,C,D,t,false);
    printf("%lld %lld %lld\n",g,a,r);
 }
}
