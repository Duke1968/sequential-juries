// One high opener, low second and third voters, one high suffix voter.
#define N7_FOURINC_HELPERS_ONLY
#include "../seven_fourinc/verify.cpp"

namespace increasing {
void q4(Cube b,int s,int dep=0){
    auto& x=b[0];
    auto& r=b[1];
    // y=xr <= 1/2
    x.h=min(x.h,up(S*S,2*r.l));
    r.h=min(r.h,up(S*S,2*x.l));
    if(x.l>x.h||r.l>r.h||!trim(b,s))return;
    if(++calls>15000000||dep>67){
        printf("[FAIL] sector %d visits %lld depth %d\n",s,calls,dep);
        exit(1);
    }
    depth=max(depth,I(dep));
    if(beat(b)){++done;return;}
    if(Swap{}.diff(b)>0){++swaps;return;}
    constexpr int w[]={5,5,5,3,3,2,2};
    int k=0;
    for(int j=1;j<7;++j)
        if(w[j]*(b[j].h-b[j].l)>w[k]*(b[k].h-b[k].l))k=j;
    I mid=(b[k].l+b[k].h)/2;
    check(mid>b[k].l);
    Cube a=b;
    a[k].h=b[k].l=mid;
    q4(a,s,dep+1);
    q4(b,s,dep+1);
}
}

int main(int argc,char**argv){
    using namespace increasing;
    int first=0,last=47;
    if(argc==2){
        char* e;
        long n=std::strtol(argv[1],&e,10);
        if(e==argv[1]||*e||n<0||n>last)return 2;
        first=last=n;
    }else if(argc!=1)return 2;
    for(int n=first;n<=last;n++){
        int s=n/16,i=4+n/4%4,j=4+n%4;
        R lo(0,S/2),hi(S/2,S),u(0,S);
        Cube b={R(i*S/8,(i+1)*S/8),hi,lo,lo,lo,lo,u};
        b[s==0?3:4]=R(j*S/8,(j+1)*S/8);
        calls=depth=swaps=done=0;
        q4(b,s);
        printf("[PASS] %d/%d/%d visits %lld swaps %lld direct %lld depth %lld\n",
               s,i,j,calls,swaps,done,depth);
        fflush(stdout);
    }
}
