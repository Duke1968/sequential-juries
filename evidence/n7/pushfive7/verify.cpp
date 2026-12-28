#define T4ZC_PROBE
#include "../t4zc/verify.cpp"
#include "../v3promote/secant.hpp"
namespace pro {
using Box=A;
I n,dep;
void go(Box b,int d0=0){

 auto &[x,y,z,c,h,t]=b;
 x.l=max(x.l,h.l);h.h=min(h.h,x.h); c.l=max(c.l,z.l);z.h=min(z.h,c.h);h.h=min(h.h,z.h);
 y.h=min(y.h,z.h);x.h=min(x.h,y.h);h.h=min(h.h,x.h);y.l=max(y.l,x.l);z.l=max({z.l,h.l,y.l});
 for(auto a:b)if(a.h<a.l)return;
 n++;dep=max<I>(dep,d0);
 if(n>60000000||d0>=55){
  printf("[FAIL] guard %lld depth%d",n,d0);for(auto a:b)printf(" %.4f-%.4f",a.l/double(S),a.h/double(S));puts("");exit(1);
 }

 if(d0>=5&&(tight::passes(b,1)||(d0>=15&&tight::passes(b,d0>=25?8:3))))return;
 int wt[]={3,5,9,9,4,3},k=0;
 for(int i=1;i<6;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Box a=b;a[k].h=b[k].l=mid;
 go(a,d0+1);go(b,d0+1);
}
void run(int i,int j){
 n=dep=0;
 R hi(S/2,S);
 go({hi,hi,R(i*S/8,(i+1)*S/8),hi,R(j*S/8,(j+1)*S/8),R(0,S)});
 printf("[PASS] z%d d%d nodes%lld depth%lld\n",i,j,n,dep);fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc>1){check(argc==3);int i=atoi(argv[1]),j=atoi(argv[2]);check(i>=4&&i<=7&&j>=4&&j<=i);pro::run(i,j);return 0;}
 for(int i=4;i<8;i++)for(int j=4;j<=i;j++)pro::run(i,j);
}
