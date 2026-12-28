#define V3FRONT_PROBE
#include "../v3front/active.cpp"

namespace high_suffix {
I count=0, leaves=0, depth=0;
void visit(Cube b,int level=0) {
    auto &[j,y,r,c,d,e,t]=b;
    j.l=max(j.l,down(S*S/4,y.h)); y.l=max(y.l,down(S*S/4,j.h));
    r.l=max(r.l,down(S*S/2,y.h));
    y.l=max(y.l,down(S*S/2,r.h));
    if(j.l>j.h||y.l>y.h||r.l>r.h)return;
    r.l=max(r.l,bias(j,1,t*sq(y),1).l);
    e.h=min(e.h,d.h); d.l=max(d.l,e.l);
    for(auto q:b)if(q.l>q.h)return;
    if(++count>20000000||level>60) {
        printf("[FAIL] visits%lld depth%d",count,level);
        for(auto q:b)printf(" %.7f..%.7f",double(q.l)/S,double(q.h)/S);
        puts("");exit(1);
    }
    depth=max<I>(depth,level);
    if(front::Exchange{}.margin(b)>0){++leaves;return;}
    int wt[]={5,6,4,4,3,1,2},k=0;
    for(int n=1;n<7;n++)if(wt[n]*(b[n].h-b[n].l)>wt[k]*(b[k].h-b[k].l))k=n;
    I mid=(b[k].l+b[k].h)/2;
    check(mid>b[k].l);
    Cube q=b;q[k].h=b[k].l=mid;
    visit(q,level+1);visit(b,level+1);
}
void panel(int i){
    count=leaves=depth=0;
    R hi(S/2,S),lo(0,S/2);
    visit({R(S/4,S/2),R(i*S/8,(i+1)*S/8),hi,hi,lo,lo,R(0,S)});
    printf("[PASS] high suffix y%d visits%lld leaves%lld depth%lld\n",i,count,leaves,depth);
    fflush(stdout);
}
}
int main(int argc,char** argv){check(argc==2); int i=atoi(argv[1]);check(4<=i&&i<=7);high_suffix::panel(i);}

