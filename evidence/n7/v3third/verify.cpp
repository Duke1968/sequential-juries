#define OPENING_TESTS
#include "../seven_first/high.cpp"
namespace v3third {
// Through-four test from seven_thirdinc/verify.cpp with no direct rivals.
struct FirstSwap:Weighted{
 R tangent(R X){
   R T=t*X,k=cut(t*(1-X)/(1-T),0,S);
   auto f=[](R T,R k){R A=1-T,D=4-k*T;return 1-A*(1+k)/D+k*A*(k-T)/sq(D);};
   return R(f(left(T),right(k)).l,f(right(T),left(k)).h);
 }
 I secant(Cube B){
   auto [x,r,w,c,d,e,T0]=B;
   t=T0;Dlt=1-r;
   tail[0]=1;tail[1]=w;tail[2]=c;tail[3]=d;tail[4]=e;
   R T=t*sq(x),m=point(S/2);
   R P=prob(r/2,1,T,1),Q=prob(m,r,T,1);
   R L=(1+1/r)*(8-T*(1+sq(r)))/32;
   R DD=2*(24-T*(2*sq(r)+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1)));
   R DV=2*(8-T*(2*sq(r)+r+2))/((8+T*(1-sq(1-r)))*(8+T*(2*r-1)));
   R Rhi=right(r),Thi=right(T);
   I ans=(sq(x)*(1+r)/32*(1-Thi*(1+(1-Thi)*sq(Rhi))/4)).l;
   high=true;
   {
     check(w.l>0);
     R s=tangent(sq(x*bias(m,r,T,1))),f=tangent(sq(x*bias(m,r,T,-1)));
     R split=DD*sq(x)*(bias(r/2,1,T,-1)+bias(m,r,T,-1));
     ans=((2*s*point(ans)-plus(s-f)*(1-Q)*split)/(2*w)).l;
   }
   for(int i:{1,-1}){
     R u=x*bias(m,r,T,i),v=x*bias(r/2,1,T,i),du=x*(i==1?DV:DD);
     R old=i==1?Q:1-Q,now=i==1?P:1-P;
     for(int j:{1,-1}){
      int g=i<0?1:(j>0?3:-1);
      R a=bias(u,1,t,j),b=bias(v,1,t,j);
      R p=prob(u,1,t,j),q=prob(v,1,t,j);
      R slope=(1-t*mean(a,b)*(1-j*(u+v)))/mean(D(j*u,1,t),D(j*v,1,t));
      R dv=j*du*slope;
      R dp=j*du*(2+t*(1-sq(u)-u*v-sq(v)))/4;
      R dm=meet(now*dp-i*L*p,old*dp-i*L*q);
      R J=old*sq(D(j*u,1,t))/4,JJ=now*sq(D(j*v,1,t))/4;
      ans+=go({a,b,dv},{old*p,now*q,dm},1,g,J,JJ);
     }
   }
   return ans;
 }
};

long long visits,leaves7;
int highest;
bool cut_pair(Cube &b){
 auto &[x,r,w,c,d,e,t]=b;
 x.l=max(x.l,down(S*S/2,r.h));
 r.l=max(r.l,down(S*S/2,x.h));
 d.l=max(d.l,e.l);e.h=min(e.h,d.h);
 return x.l<=x.h&&r.l<=r.h&&d.l<=d.h&&e.l<=e.h;
}
void visit(Cube b,int dep=0){
 if(!cut_pair(b))return;
 if(++visits>20000000||dep>55){
    printf("[FAIL] visits %lld depth %d",visits,dep);
    for(R v:b)printf(" %.7f..%.7f",double(v.l)/S,double(v.h)/S);
    puts("");exit(1);
 }
 highest=max(highest,dep);
 if(FirstSwap{}.secant(b)>0){leaves7++;return;}
 const int wt[]={7,9,6,3,3,1,3};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].h+b[k].l)/2;
 check(mid>b[k].l&&mid<b[k].h);
 Cube a=b;a[k].h=b[k].l=mid;
 visit(a,dep+1);visit(b,dep+1);
}
void panel(int i,int j){
 R lo(0,S/2);
 visits=leaves7=highest=0;
 visit({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),lo,lo,lo,R(0,S)});
 printf("[PASS] x,w %d,%d visits %lld leaves %lld depth %d\n",i,j,visits,leaves7,highest);
 fflush(stdout);
}
}
#ifndef V3THIRD_PROBE
int main(int argc,char**argv){
 check(argc==1||argc==3);
 int i0=4,i1=7,j0=4,j1=7;
 if(argc==3){i0=i1=atoi(argv[1]);j0=j1=atoi(argv[2]);}
 check(i0>=4&&i1<=7&&j0>=4&&j1<=7);
 for(int i=i0;i<=i1;i++)for(int j=j0;j<=j1;j++)v3third::panel(i,j);
}
#endif
