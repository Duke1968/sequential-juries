#define U7XY_PROBE
#include "../u7xy/verify.cpp"

namespace high_copy {
using namespace ex;
I count=0, leaves=0, depth=0;
int side;
bool trim_copy(Arr& p){
    auto &[x,y,z,t,c,d,e]=p;
    if(side==0){x.h=min(x.h,z.h);z.l=max(z.l,x.l);}
    else{z.h=min(z.h,x.h);x.l=max(x.l,z.l);}
    for(int i=0;i<2;i++){
        z.h=min(z.h,y.h); y.l=max(y.l,z.l);
        x.h=min(x.h,y.h);y.l=max(y.l,x.l);if(x.l>x.h)return false;
        if(y.l>y.h||z.l>z.h)return false;
        z.h=min(z.h,plusK(half(x),y,t).h);
        if(z.l>z.h)return false;
    }
    return true;
}
void visit_copy(Arr p,int level=0){
    if(!trim_copy(p))return;
    if(++count>5000000||level>60){
        printf("[FAIL] visits%lld depth%d",count,level);
        for(auto q:p)printf(" %.7f..%.7f",double(q.l)/S,double(q.h)/S);
        puts("");exit(1);
    }
    depth=max<I>(depth,level);
    auto [x,y,z,t,c,d,e]=p;
    dim=-1;
    if(level>4&&centeredTest({x,y,z,1,c,d},t,side?Ind{2,0,1,3,4,5}:Ind{0,2,1,3,4,5})){++leaves;return;}
    int k=dim;
    if(k<0){
        const int wt[]={5,6,7,2,5,4};
        k=0;
        for(int i=1;i<6;i++)if(wt[i]*(p[i].h-p[i].l)>wt[k]*(p[k].h-p[k].l))k=i;
    }
    I mid=(p[k].l+p[k].h)/2;
    check(mid>p[k].l);
    Arr b=p;p[k].h=b[k].l=mid;
    visit_copy(b,level+1);visit_copy(p,level+1);
}
void run(){
    init(0);
    R hi(S/2,S),lo(0,S/2);
    visit_copy({hi,hi,hi,R(0,S),hi,lo,0});
    printf("[PASS] high suffix copy visits%lld leaves%lld depth%lld\n",count,leaves,depth);
}
}
int main(){using namespace high_copy;for(side=0;side<=1;side++){high_copy::count=high_copy::leaves=high_copy::depth=0;high_copy::run();}}

