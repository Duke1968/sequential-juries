#define ADJACENT_CHECKS
#include "../seven_adjacent/verify.cpp"
#include <ctime>

namespace late_exchange {
I visits,depth,swaps,prefixes;
void cover(Cube b,int tail,int dep=0){
    if(reduce2(b,tail))return;
    // On z>=5/6, x,w cannot both reach 5/6.
    if(6*b[0].l>=5*S)b[2].h=min(b[2].h,up(5*S,6));
    if(6*b[2].l>=5*S)b[0].h=min(b[0].h,up(5*S,6));
    if(b[0].l>b[0].h||b[2].l>b[2].h)return;
    if(++visits>140000000||dep>65){
       printf("[FAIL] unresolved tail%d depth%d visits%lld",tail,dep,visits);
       for(auto r:b)printf(" %lld..%lld",r.l,r.h);
       puts("");exit(1);
    }
    depth=max(depth,I(dep));
    if(Adj{}.better(b)){++swaps;return;}
    if(dep>=29&&fast2(b)){++prefixes;return;}
    const int weights[]={5,4,5,4,2,1,2};
    int k=0;
    for(int i=1;i<7;i++)if(weights[i]*(b[i].h-b[i].l)>weights[k]*(b[k].h-b[k].l))k=i;
    I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
    Cube a=b;
    a[k].h=b[k].l=mid;
    cover(a,tail,dep+1);
    cover(b,tail,dep+1);
}

void chart(int i){
    int j=i/3,tail=i%3;
    visits=depth=swaps=prefixes=0;
    R u(0,S);
    I x=(1+j/3)*S/4,w=(5+j%3)*S/8;
    cover({R(x,x+S/4),R(5*S/6,S),R(w,w+S/8),u,u,u,u},tail);
    printf("[PASS] chart%d visits%lld depth%lld swaps%lld prefix%lld cpu%.1f\n",
           i,visits,depth,swaps,prefixes,double(clock())/CLOCKS_PER_SEC);
    fflush(stdout);
}
}
int main(int argc,char**argv){
    if(argc==1)for(int i=0;i<27;i++)late_exchange::chart(i);
    else {
       if(argc!=2||argv[1][0]<'0'||argv[1][0]>'2'||argv[1][1]!='\0')return 1;
       int lane=argv[1][0]-'0';
       for(int j=0;j<9;j++)late_exchange::chart(3*j+(j+lane)%3);
    }
    return 0;
}
