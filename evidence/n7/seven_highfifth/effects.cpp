#include "secants.hpp"

I cnt=0,maxdep=0;
void testInputs(Input a,int dep=0){
 if(a[4].l>a[3].h)return;
 a[4].h=min(a[4].h,a[3].h);
 a[3].l=max(a[3].l,a[4].l);
 if(++cnt>25000000||dep>60){
  printf("[FAIL] nodes %lld depth%d",cnt,dep);for(auto p:a)printf(" %.6f..%.6f",double(p.l)/S,double(p.h)/S);puts("");exit(1);
 }
 maxdep=max(maxdep,I(dep));
 auto [A,B]=Signed{}.low(a);
 if(chart==0){
     I k=up(a[0].h*a[0].h,8*S)-128*S/1000;
     if(A>k&&B>k)return;
 }else if(A>-ranges[chart].m*S/1000&&B>-130*S/1000)return;
 int W[]={4,5,1,4,2},m=0;
 for(int i=1;i<5;i++)if((a[i].h-a[i].l)*W[i]>(a[m].h-a[m].l)*W[m])m=i;
 I mid=(a[m].h+a[m].l)/2;check(mid>a[m].l&&mid<a[m].h);
 Input b=a;b[m].h=a[m].l=mid;
 testInputs(b,dep+1);testInputs(a,dep+1);
}

int main(){
 for(chart=0;chart<6;chart++){
   cnt=maxdep=0;
   auto [c,b,t,m]=ranges[chart];
   testInputs({R(0,3*S/4),b,t,c,U});
   printf("[PASS] effects%d visits%lld depth%lld\n",chart,cnt,maxdep);fflush(stdout);
 }
 return 0;
}
