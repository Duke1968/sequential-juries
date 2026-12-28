#define FIFTH_CONDITIONAL
#include "../seven_fifth/verify.cpp"
I cnt=0,depth2=0;
#include "thresholds.hpp"
int region;
bool check1(Cell a,int m){
 R v=a[0],b=a[1],T=a[4];
 R val=m==1?(B1[region]*sq(left(v))-A[region])/1000: R(-C[region])/1000;
 R bound=(1-b)*val;
 // The monotone factor bounds the saving in the incumbent moment cost.
 auto q=Compare{};
 I adjust=down(3*down(T.l*down(v.l*v.l,S),S)*down(max<I>(0,b.h*b.h-v.l*v.l),8*S),4*S);
 return q.ok(a,m,bound.h-adjust);
}
void certify(Cell a,int m,int dep=0){
 if(a[0].l>a[1].h||a[3].l>a[2].h)return;
 a[0].h=min(a[0].h,a[1].h);a[1].l=max(a[1].l,a[0].l);
 a[3].h=min(a[3].h,a[2].h);a[2].l=max(a[2].l,a[3].l);
 if(++cnt>65000000||dep>58){printf("[FAIL] m%d nodes%lld d%d",m,cnt,dep);for(auto h:a)printf(" %.5f..%.5f",double(h.l)/S,double(h.h)/S);puts("");exit(1);}
 depth2=max<I>(depth2,dep);
 if(check1(a,m))return;
 int W[]={4,4,6,4,1},k=0;
 for(int j=1;j<5;j++)if(W[j]*(a[j].h-a[j].l)>W[k]*(a[k].h-a[k].l))k=j;
 Cell b=a;I mid=(a[k].l+a[k].h)/2;
 check(mid>a[k].l);a[k].h=b[k].l=mid;
 certify(a,m,dep+1);certify(b,m,dep+1);
}
int main(int argc,char**argv){
 for(int i=0;i<6;i++)if(argc==1||i==atoi(argv[1])){
 region=i/2;R u(0,S);
 cnt=depth2=0;
 certify({R(0,3*S/4),R((9+region)*S/16,(10+region)*S/16),u,u,u},i%2?-1:1);
 printf("[PASS] i%d nodes%lld depth%lld\n",i,cnt,depth2);fflush(stdout);
 }
}
