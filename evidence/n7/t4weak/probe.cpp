#define T4WEAK_PROBE
#include "verify.cpp"
int main(){
    using namespace deal;
    int f;I w;
    while(scanf("%d%lld",&f,&w)==2){
        rev=f&1;
        second=f&2;
        Cube box;
        I a[]={0,9*S/64,S/2,S/2,9*S/64,0,0};
        I b[]={S/2,S/2,S,S,S/2,S/2,S};
        for(int j=0;j<7;j++){
            I u;
            if(scanf("%lld",&u)!=1)return 2;
            box[j]=R(max(a[j],u-w),min(b[j],u+w+1));
        }
        R r=second?box[1]:box[0];
        bool skip=r.l<S/16&&r.h>S/8;
        printf("%lld %d %d %d",sec(box),int(direct(box)),int(skip),int(!second&&centered(box)));
        for(R v:box)printf(" %lld %lld",v.l,v.h);
        puts("");
    }
}
