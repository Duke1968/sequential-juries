#define OPENING_TESTS
#include "../seven_first/high.cpp"

namespace sw{
struct Flip:Weighted{
 I margin(Cube b){
  auto [x,y,w,c,d,e,g]=b;
  Dlt=1-w;t=g;high=false;
  tail[2]=c;tail[3]=d;tail[4]=e;
  R Z=x/2;
  I vals[2];int n=0;
  for(int j:{1,-1}){
    R v=bias(Z,y,t,j),X=sq(v),U=1-t*X;
    R H=right(X),u=left(t)*H,r=right(t)*(1-left(X))/(1-right(t)*left(X)),A=4-u*upper(r,S);
    R F=H+(1-H)*(1-u)/A,L=4*(1-u)/sq(A);
    auto bound=[&](R z){return ((1-F/z-(1+z)*L)/2).l;};
    I out=min(bound(left(w)),bound(right(w)));
    for(int i:{1,-1}){
      R V=bias(v,1,t,i),W=bias(v,w,t,i);
      R du=(0-2*U)/(D(i*v,1,t)*D(i*v,w,t));
      R dp=i*v*(2-t*(w+X))/(4*w);
      R p=prob(v,1,t,i),q=prob(v,w,t,i);
      R dk=(du*(2+t*(1-sq(V)-V*W-sq(W)))-V/w*(2-t*(w+sq(V))))/4;
      for(int k:{1,-1}){
        int m=1+k*(1+i*(1+j));if(m==4)continue;
        R a=bias(V,w,t,k),z=bias(W,1,t,k);
        R dd=t*(k*(mean(V,W)+mean(w,1)*du)-(V+W)*du);
        R dv=(1+k*du-mean(a,z)*dd)/mean(D(k*V,w,t),D(k*W,1,t));
        if(Dlt.l>0)dv=meet(dv,(z-a)/Dlt);
        R r=prob(V,w,t,k),s=prob(W,1,t,k);
        R dm=meet(dp*r+q*k*dk,dp*s+p*k*dk);
        R J=p*sq(D(k*V,w,t))/(4*w),K=q*sq(D(k*W,1,t))/4;
        out+=go({a,z,dv},{p*r,q*s,dm},2,m,J,K);
      }
    }
    vals[n++]=out;
  }
  return mixlo(prob(Z,y,t,1),vals[0],vals[1]);
 }
};
void checkit(Cube b,int level=0){
 auto &[x,y,w,c,d,e,t]=b;
 for(int i=0;i<2;i++){
  auto asc=[](R&l,R&h){l.h=min(l.h,h.h);h.l=max(l.l,h.l);};
  asc(e,d);asc(x,c);asc(x,w);asc(w,y);
  for(auto q:b)if(q.l>q.h)return;
 }
 ++nodes;deep=max<I>(deep,level);
 if(level>54||nodes>14000000){
  printf("[FAIL] limit %lld depth%d",nodes,level);for(auto q:b)printf(" %.5f-%.5f",q.l/double(S),q.h/double(S));puts("");exit(1);
 }
 if(Flip{}.margin(b)>0)return;
 int wt[]={4,6,6,4,3,1,3},j=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[j]*(b[j].h-b[j].l))j=i;
 I mid=(b[j].l+b[j].h)/2;check(mid>b[j].l);
 Cube a=b;a[j].h=b[j].l=mid;
 checkit(a,level+1);checkit(b,level+1);
}
void panel(int i){
 check(i>=8&&i<16);nodes=deep=0;
 R h(7*S/8,S),l(0,S/2);
 checkit({R(i*S/16,(i+1)*S/16),h,h,R(S/2,S),l,l,R(0,S)});
 printf("[PASS] %d %lld depth%lld \n",i,nodes,deep);fflush(stdout);
}
}
#ifndef Q2SWAP_PROBE
int main(int argc,char**argv){
 if(argc==1)for(int i=8;i<16;i++)sw::panel(i);
 else for(int j=1;j<argc;j++)sw::panel(atoi(argv[j]));
}
#endif
