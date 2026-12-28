#include "../q2open/old.hpp"

namespace tp {
// Conditional active-third expression, with fourth copying correction.
using uw::G;using arr=std::array<R,6>;
G value(arr b,int m,bool old){
 auto [a,w,c,d,e,t]=b;
 R W=old?w:R(1),H=old?R(1):w;
 G g=qopen::Old{{0,0,H,W,c,d},t,e}.get(a,2,m);
 g.g=g.g+W+a*a/W;
 g.v=g.v+2*a/W;
 g.d[3]=g.d[3]+1-a*a/(W*W);
 return g;
}
int m,idx,dim;R target;
bool test(arr b){
 arr p=b;
 for(auto &v:p)v=pt((v.l+v.h)/2);
 arr c=b,r=p;
 if(b[3].h<=S/128){
   b[3]=b[4]=p[3]=p[4]=0;
   c[3]=c[4]=r[3]=r[4]=pt(S/128);
 }
 auto f=value(p,m,false),g=value(r,m,true),F=value(b,m,false),G=value(c,m,true);
 I y=(f.g-g.g-target*(1-p[1])).l;
 arr grad={F.v-G.v,F.d[2]-G.d[3]+target,F.d[4]-G.d[4],F.d[5]-G.d[5],F.de-G.de,F.t-G.t};
 I worst=-1;dim=-1;
 for(int i=0;i<6;i++){
    I fee=-(grad[i]*(b[i]-p[i])).l;y-=fee;
    if(fee>worst&&b[i].h-b[i].l>1)worst=fee,dim=i;
 }
 return y>0;
}
// Round the necessary lower endpoints for w,c outwards.
bool trim(arr&b){
 auto &[a,w,c,d,e,t]=b;
 e.h=min(e.h,d.h); d.l=max(d.l,e.l);
 if(d.l>d.h)return false;
 if(m==0){
   a.h=min(a.h,km(pt(S/4),w,t).h);
   return a.l<=a.h;
 }
 a.h=min(a.h,plusK(half(lo(w,c)),w,t).h);
 if(a.l>a.h)return false;
 w.l=max({w.l,4*a.l/3,2*a.l-(c.h+1)/2});
 c.l=max(c.l,4*a.l-2*w.h);
 return w.l<=w.h&&c.l<=c.h;
}

I visits,maxdepth;
void branch(arr b,int dep=0){
 if(++visits>20000000||dep>54){printf("[FAIL] dep %d",dep);for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
 maxdepth=max<I>(maxdepth,dep);
 if(!trim(b)||test(b))return;
 int k=dim;check(k>=0);
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 arr h=b;h[k].h=b[k].l=mid;
 branch(h,dep+1);branch(b,dep+1);
}
void run(int j){
 idx=j;
 R w(S/2,5*S/8),c(S/2,S),t(0,S);
 if(j==0)c.h=11*S/16,t.h=S/4;
 if(j==1)c.l=11*S/16,t.h=S/4;
 if(j==2)t.l=S/4;
 if(j==3)w=R(5*S/8,6*S/8);
 if(j==4)w=R(6*S/8,7*S/8);
 target=pt(j==0?(m?-3*S/128:5*S/64):j<=2?(m?-3*S/256:3*S/64):j==3?(m?-3*S/256:13*S/256):0);
 R a=m?R(4*S/11,3*S/4):R(S/8,4*S/9+1);
 visits=maxdepth=0;
 branch({a,w,c,R(0,S/128),R(0,S/128),t});
 branch({a,w,c,R(S/128,S/2),R(0,S/2),t});
 printf("[PASS] q2top low m%d j%d visits %lld max %lld\n",m,idx,visits,maxdepth);fflush(stdout);
}
}
#ifndef Q2TOP_PROBE
int main(){
 using namespace tp;
 for(int j=0;j<=4;j++)
 for(m=2;m>=0;m-=2)run(j);
}
#endif
