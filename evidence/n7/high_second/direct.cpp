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
namespace high_second {
using namespace weak12;
I cnt,maxD7,ok;
void sweep(B b,int dep=0){
 auto&[x,y,w,c,d,e,t]=b;
 d.l=max(d.l,e.l);e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 y.l=max(y.l,max(x.l/2,min(S/3,(S-x.h)/2)));
 x.h=min(x.h,2*y.h);
 if(y.h<=S/3)x.l=max(x.l,S-2*y.h);
 if(max({x.h,w.h,c.h,d.h})<=2*S/3)return;
 for(R v:b)if(v.l>v.h)return;
 if(x.l>=2*S/3+1&&w.l>=7*S/8)return;
 if(++cnt>350000000||dep>65){
    printf("[FAIL] direct visits %lld depth %d",cnt,dep);
    for(auto v:b)printf(" %.6f:%.6f",double(v.l)/S,double(v.h)/S);
    puts("");exit(1);
 }
 maxD7=max<I>(maxD7,dep);
 if(weak12::compare(b)){++ok;return;}
 int wt[]={6,3,8,4,3,1,1};int k=0;
 for(int r=1;r<7;r++)if((b[r].h-b[r].l)*wt[r]>(b[k].h-b[k].l)*wt[k])k=r;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 B g=b;g[k].h=b[k].l=m;
 sweep(g,dep+1);sweep(b,dep+1);
}
}
int main(int argc,char**argv){
 using namespace high_second;
 if(argc>2||(argc==2&&(argv[1][0]<'0'||argv[1][0]>'3'||argv[1][1]))){
   puts("[FAIL] expected optional panel 0, 1, 2 or 3");return 2;
 }
 const R low(0,S/2),high(S/2,S),both(0,S);
 for(int j=0;j<4;j++){
   if(argc==2&&atoi(argv[1])!=j)continue;
   int q=j%2,p=j/2;
   B b{high,R(S/4,S/2),high,q?low:high,q?high:both,both,both};
   if(p==0)b[2].h=7*S/8;
   else {b[2].l=7*S/8;b[0].h=up(2*S,3);b[4].l=5*S/8;}
   cnt=maxD7=ok=0;sweep(b);
   printf("[PASS] direct %d visits %lld leaves %lld depth %lld\n",j,cnt,ok,maxD7);
   fflush(stdout);
 }
 return 0;
}
