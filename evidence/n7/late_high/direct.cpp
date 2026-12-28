#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main othermain
#include "../third_pair/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
namespace late_high {
using namespace weak12;
I cnt,maxD7,ok;
void sweep(B b,int dep=0){
 auto&[x,y,w,c,d,e,t]=b;
 d.l=max(d.l,e.l);e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 if(max({y.h,w.h,d.h})<=2*S/3)return;
 if(w.h<=2*S/3&&d.h<=2*S/3)y.l=max(y.l,2*S/3);
 if(y.h<=2*S/3&&d.h<=2*S/3)w.l=max(w.l,2*S/3);
 if(w.h<=2*S/3&&y.h<=2*S/3)d.l=max(d.l,2*S/3);
 for(R v:b)if(v.l>v.h)return;

 if(++cnt>350000000||dep>65){
    printf("[FAIL] direct visits %lld depth %d",cnt,dep);
    for(auto v:b)printf(" %.6f:%.6f",double(v.l)/S,double(v.h)/S);
    puts("");exit(1);
 }
 maxD7=max<I>(maxD7,dep);
 if(weak12::compare(b)){++ok;return;}
 int wt[]={4,6,8,3,4,1,1};int k=0;
 for(int r=1;r<7;r++)if((b[r].h-b[r].l)*wt[r]>(b[k].h-b[k].l)*wt[k])k=r;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 B g=b;g[k].h=b[k].l=m;
 sweep(g,dep+1);sweep(b,dep+1);
}
}
int main(int argc,char**argv){
 using namespace late_high;
 const R low(0,S/2),high(S/2,S),both(0,S);
 if(argc!=1){puts("[FAIL] no arguments expected");return 2;}
 for(int j:{0,1}){
   R w=j?R(13*S/16,7*S/8):R(S/2,13*S/16);
   B b{low,high,w,j?R(0,S/64):low,high,low,both};
   cnt=ok=maxD7=0;sweep(b);
   printf("[PASS] late high direct %d visits %lld leaves %lld depth %lld\n",j,cnt,ok,maxD7);
 }
 return 0;
}
