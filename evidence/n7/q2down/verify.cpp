#define Q2PROMOTE_PROBE
#include "../q2promote/high.cpp"
#include "first.hpp"

namespace weak_down {
const int ranks[][4]={{5,1,4,2},{5,4,1,2},{4,5,1,2},{1,5,4,2},
                      {4,1,5,2},{1,4,5,2},{4,1,2,5},{1,4,2,5}};
I count=0, exchanged=0, height=0;

I rate(A a){
 auto [x,y,z,t,c,d]=a;
 check(x.l>=S/8||d.l>x.h);
 auto conv=[](R r){return secant::R(r.l,r.h);};
 return secant::q3up::P2{{conv(x),conv(y),conv(z),conv(c),conv(d),conv(t)}}.run().l;
}
void recurse_weak(A a,int depth=0){
 auto L=q2p::hi4[0];
 a[L[3]].l=max(a[L[3]].l,8*S/13);
 for(int j:{1,2,3})a[L[j]].l=max(a[L[j]].l,a[L[j-1]].l);
 for(int j:{2,1,0})a[L[j]].h=min(a[L[j]].h,a[L[j+1]].h);
 for(auto r:a)if(r.l>r.h)return;
 if(++count>12000000||depth>=60){
    printf("[FAIL] visits %lld depth %d",count,depth);
    for(auto r:a)printf(" %.6f..%.6f",double(r.l)/S,double(r.h)/S);
    puts("");exit(1);
 }
 height=max<I>(height,depth);
 if(depth>=7 && a[5].l<3*S/4 && (a[0].l>=S/8||a[5].l>a[0].h)
    && rate(a)>0){++exchanged;return;}
 int wt[]={3,4,5,2,5,5},k=0;
 for(int i=1;i<6;i++)
   if(wt[i]*(a[i].h-a[i].l)>wt[k]*(a[k].h-a[k].l))k=i;
 q2p::dim=k;
 if(q2p::accept(a))return;
 if(a[0].l<3*S/8||a[5].h>5*S/8)k=q2p::dim;
 I mid=(a[k].l+a[k].h)/2;
 check(a[k].l<mid&&mid<a[k].h);
 A b=a;b[k].l=a[k].h=mid;
 recurse_weak(a,depth+1);recurse_weak(b,depth+1);
}
void panel(int i,int j){
 q2p::mode=0;
 std::copy(ranks[i],ranks[i]+4,q2p::hi4[0]);
 count=height=exchanged=q2p::cent=q2p::direct=0;
 R hi(S/2,S),u(0,S);
 recurse_weak({R(0,S/2),hi,hi,u,hi,j?R(5*S/8,S):R(S/2,5*S/8)});
 printf("[PASS] down %d %d visits %lld exchange %lld center %lld direct %lld depth %lld\n",
        i,j,count,exchanged,q2p::cent,q2p::direct,height);
 fflush(stdout);
}
}
#ifndef Q2DOWN_PROBE
int main(int argc,char**argv){
 check(argc==1||argc==3);
 int i=argc==1?0:std::atoi(argv[1]),j=argc==1?0:std::atoi(argv[2]);
 check(i>=0&&i<8&&(j==0||j==1));
 for(int b=j;b<=(argc==1?1:j);b++)
    for(int a=i;a<=(argc==1?7:i);a++)weak_down::panel(a,b);
}
#endif
