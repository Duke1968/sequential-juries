#define OPENING_TESTS
#include "../seven_first/high.cpp"
namespace front{
struct Exchange:Weighted {
 I margin(Cube b){
  auto [j,y,r,c,d,a,G]=b;
  Dlt=1-r;t=G;high=true;
  tail[1]=1;tail[2]=c;tail[3]=d;tail[4]=a;
  R T=t*sq(y),Z=right(T);
  R F=1-Z*(2-Z+(10-4*Z)*sq(right(j)))/4;
  I out=(sq(y)*(1+r)*F/32).l;
  R P=prob(j,1,T,1),Q=prob(j,r,T,1);
  R dp=j*(2-T*(r+sq(j)))/(4*r);
  for(int e:{1,-1}){
    R V=bias(j,1,T,e),U=bias(j,r,T,e);
    R du=(0-2*(1-T*sq(j)))/(D(e*j,1,T)*D(e*j,r,T));
    R p=prob(V,r,T,1),q=prob(U,1,T,1);
    R dq=(du*(2+T*(1-sq(V)-V*U-sq(U)))-V/r*(2-T*(r+sq(V))))/4;
    R A=e==1?P:1-P,B=e==1?Q:1-Q;
    for(int i:{1,-1}){
      R v=bias(V,r,T,i),u=bias(U,1,T,i);
      R dD=T*(i*(mean(V,U)+mean(r,1)*du)-(V+U)*du);
      R dv=(1+i*du-mean(v,u)*dD)/mean(D(i*V,r,T),D(i*U,1,T));
      if(Dlt.l>0)dv=meet(dv,(u-v)/Dlt);
      int m=e<0?1:(i<0?-1:3);
      R a0=i==1?p:1-p,b0=i==1?q:1-q;
      R J=A*sq(D(i*V,r,T))/(4*r*y),K=B*sq(D(i*U,1,T))/(4*y);
      R dm=meet(e*dp*a0+i*B*dq,e*dp*b0+i*A*dq);
      out+=go({v*y,u*y,dv*y},{A*a0,B*b0,dm},1,m,J,K);
    }
  }
  return out;
 }
};
I cnt,leaves,md;
void visit(Cube b,int dep=0){
 auto &[j,y,r,c,d,a,t]=b;
 j.l=max(j.l,down(S*S/4,y.h));y.l=max(y.l,down(S*S/4,j.h));
 r.l=max(r.l,down(S*S/2,y.h));y.l=max(y.l,down(S*S/2,r.h));
 if(j.l>j.h||y.l>y.h||r.l>r.h)return;
 r.l=max(r.l,bias(j,1,t*sq(y),1).l);
 a.h=min({a.h,c.h,d.h});c.l=max(c.l,a.l);d.l=max(d.l,a.l);
 for(auto q:b)if(q.l>q.h)return;
 if(++cnt>20000000||dep>60){printf("[FAIL] visits%lld dep%d",cnt,dep);for(auto a:b)printf(" %.5f:%.5f",double(a.l)/S,double(a.h)/S);puts("");exit(1);}
 md=max<I>(md,dep);
 if(Exchange{}.margin(b)>0){++leaves;return;}
 int wt[]={5,6,4,4,3,1,2},k=0;
 for(int n=1;n<7;n++)if(wt[n]*(b[n].h-b[n].l)>wt[k]*(b[k].h-b[k].l))k=n;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Cube q=b;q[k].h=b[k].l=mid;
 visit(q,dep+1);visit(b,dep+1);
}
void panel(int i){
 R h(S/2,S),w(0,S/2),u(0,S),X(S/4,S/2),y(max(8*S/13,i*S/8),(i+1)*S/8);
 cnt=leaves=md=0;
 visit({X,y,h,w,w,w,u});
 printf("[PASS] y%d visits%lld leaves%lld depth%lld\n",i,cnt,leaves,md);fflush(stdout);
}
}
#ifndef V3FRONT_PROBE
int main(){
 for(int i=4;i<8;i++)front::panel(i);
}
#endif
