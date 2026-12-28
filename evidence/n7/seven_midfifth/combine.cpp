#define SECANT
#include "../seven_latest/verify.cpp"
using Data=std::array<R,4>;
int region;
#include "thresholds.hpp"
I active3(R v,R b,R t){
 R p=prob(v,b,t,-1),q=prob(v,1,t,-1),r=bias(v,b,t,-1),s=bias(v,1,t,-1);
 R k=bias(r,1,t,1),Q=prob(r,1,t,1);
 // Bound continuations on the incumbent's live branch after five.
 R h=p*Q*(1+sq(1+t*k)/4);
 if((h*(1-sq(k))).h>(q*(1-sq(s))).l)return -S;
 // Direct difference and product difference enclose the same lower bound.
 R raw=(gain(v,1)-gain(v,b)+q*gain(s,b)-p*gain(r,1)-h*gain(k,b))/(1-b);
 R dp=v*(2-t*(b+sq(v)))/(4*b);
 R dk=2*(1-t*sq(v))/(D(0-v,b,t)*D(0-v,1,t));
 R base=(1-sq(v)/b)/2;
 R ans=base+dp*gain(s,b)-p*((1-sq(s)/b)/2+(1-mean(r,s))*dk)-h*gain(k,b)/(1-b);
 return max(raw.l,ans.l);
}
I lead(R v,R b,R t){
 I vmin=S;
 if(v.l<=b.h)vmin=active3({v.l,min(v.h,b.h)},{max(v.l,b.l),b.h},t);
 if(v.h>=b.l){
  R h(max(v.l,b.l),v.h),c(b.l,min(b.h,v.h));
  R q=prob(h,1,t,-1),s=bias(h,1,t,-1);
  vmin=min(vmin,((gain(h,1)+q*gain(s,c))/(1-c)).l);
 }
 return vmin;
}
bool combines(Data a){
 auto [u,z,b,t]=a;
 R r=cap(u,z);
 R p=u.l>=z.h?R(1):prob(r,z,t,1);
 R v=big(u,bias(r,z,t,1));
 I g=lead(v,b,t);
 if(g<=0)return false;
 I ag=mixlo(p,g,down(-C[region]*S,1000));
 I cost=((A[region]-B1[region]*sq(left(z))/4)/1000).h;
 I h=max(S/2,u.l);
 return ag*h>cost*(S-h);
}
I visited=0,deepest=0;
void prove(Data a,int dep=0){
 if(++visited>35000000||dep>65){
   printf("[FAIL] region%d n%lld d%d",region,visited,dep);for(auto h:a)printf(" %.5f:%.5f",double(h.l)/S,double(h.h)/S);puts("");exit(1);
 }
 deepest=max(deepest,I(dep));
 if(combines(a))return;
 int W[]={4,3,4,1};int k=0;
 for(int j=1;j<4;j++)if(W[j]*(a[j].h-a[j].l)>W[k]*(a[k].h-a[k].l))k=j;
 I mid=(a[k].l+a[k].h)/2;check(mid>a[k].l);
 Data b=a;a[k].h=b[k].l=mid;
 prove(a,dep+1);prove(b,dep+1);
}
int main(int argc,char**argv){
 for(region=0;region<3;region++)if(argc==1||region==atoi(argv[1])){
  visited=deepest=0;
  prove({R(S/4,3*S/4),R(3*S/8,S),R((9+region)*S/16,(10+region)*S/16),R(0,S)});
  printf("[PASS] region%d count%lld depth%lld\n",region,visited,deepest);fflush(stdout);
 }
}
