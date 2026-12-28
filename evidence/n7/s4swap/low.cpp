#define LOW_SUCCESSOR_PROBE
#include "../r4third/verify.cpp"
namespace low_successor{
void test(B b,int dep=0){
 auto &[x,y,w,a,c,d,t]=b;
 w.h=min(w.h,y.h);y.l=max(y.l,w.l);x.l=max(x.l,d.l);d.h=min(d.h,x.h);
 if(y.l>y.h||w.l>w.h||!trim(b))return;
 if(++visits>60000000||dep>62){
    printf("[FAIL] visits%lld depth%d",visits,dep);for(auto z:b)printf(" %.6g:%.6g",double(z.l)/S,double(z.h)/S);puts("");exit(1);
 }
 auto v=scores(b);
 if(v.lead+v.fresh>max(v.cba,v.bca)){++accepted;depth=max<I>(depth,dep);return;}
 const int weights[]={3,5,6,3,3,3,1};
 int k=0;
 for(int i=1;i<7;i++)
    if(weights[i]*(b[i].h-b[i].l)>weights[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 B left=b;left[k].h=b[k].l=m;
 test(left,dep+1);test(b,dep+1);
}}
int main(){
 using namespace low_successor;
 constexpr int j=108;
 R w(13*S/16,j*S/128),y(w.l,S),x(0,S/2),t(0,S);
 test({x,y,w,x,x,x,t});
 printf("[PASS] low %d visits%lld depth%lld\n",j,visits,depth);
}
