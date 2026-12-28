#define HIGH_SIXTH_PAIR
#define Q2TOP_PROBE
#include "../q2top/high.cpp"
namespace tp{
void walk(Arr b,int dep=0){
 auto &[a,w,c,d,t]=b;
 d.h=min(d.h,c.h);c.h=min(c.h,w.h);
 c.l=max(c.l,d.l);if(c.l>c.h||d.l>d.h)return;
 if(m){
  a.h=min(a.h,bias(c/2,1,t,1).h);
  c.l=max(c.l,4*a.l-2*S);
#ifdef LOWER_INPUT
  a.h=min(a.h,bias(d/2,d,t,1).h);
 }else a.h=min(a.h,(d.h+3)/4);
#else
  a.l=max(a.l,bias(d/2,d,t,1).l);
  d.h=min(d.h,(3*a.h+1)/2);
 }else a.l=max(a.l,d.l/4);
#endif
 for(auto x:b)if(x.h<x.l)return;
 if(++nh>95000000||dep>=45){printf("[FAIL] m%d dep %d",m,dep);for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
 maxdep=max<I>(maxdep,dep);
 if(dep>=4&&score(b,m)>0)return;
 int k=0;
 for(int i=1;i<5;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Arr p=b;p[k].h=b[k].l=mid;
 walk(p,dep+1);walk(b,dep+1);
}
}
int main(int argc,char**argv){
 using namespace tp;
 check(argc==1||argc==3);
 for(m=0;m<=2;m+=2)for(int i=4;i<8;i++){
   if(argc==3){int f=atoi(argv[1]),j=atoi(argv[2]);check((f==0||f==2)&&j>=4&&j<=7);if(f!=m||i!=j)continue;}
   R a=m?R(4*S/11,3*S/4):R(S/8,4*S/9+1);
   Arr b={a,R(7*S/8,S),R(i*S/8,(i+1)*S/8),R(S/2,S),R(0,S)};
   nh=maxdep=0;
   walk(b);
   printf("[PASS] m%d c%d visits %lld depth%lld\n",m,i,nh,maxdep);fflush(stdout);
 }
}
