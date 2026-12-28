#define V3FRONT_PROBE
#include "../v3front/active.cpp"
namespace middle{
I n,dep,leaves;
void go(Cube b,int d0=0){
 auto &[j,y,r,c,d,e,t]=b;
 j.l=max(j.l,down(S*S/4,y.h));y.l=max(y.l,down(S*S/4,j.h));
 r.l=max(r.l,down(S*S/2,y.h));y.l=max(y.l,down(S*S/2,r.h));
 if(j.l>j.h||y.l>y.h||r.l>r.h)return;
 r.l=max(r.l,bias(j,1,t*sq(y),1).l);
 e.h=min({e.h,c.h,d.h});c.l=max(c.l,e.l);d.l=max(d.l,e.l);
 for(auto a:b)if(a.h<a.l)return;
 n++;dep=max<I>(dep,d0);
 if(n>20000000||d0>=55){
  printf("[FAIL] guard %lld depth%d",n,d0);for(auto a:b)printf(" %.4f-%.4f",a.l/double(S),a.h/double(S));puts("");exit(1);
 }
 if(d0>=6&&front::Exchange{}.margin(b)>0){++leaves;return;}
 int wt[]={5,4,4,4,3,d0<34?0:2,3},k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Cube a=b;a[k].h=b[k].l=mid;
 go(a,d0+1);go(b,d0+1);
}
void run(int i){
 check(i>=16&&i<32);
 n=dep=leaves=0;
 R hi(S/2,S);
 go({R(S/4,S/2),R(i*S/32,(i+1)*S/32),hi,hi,hi,R(0,S),R(0,S)});
 printf("[PASS] panel %d visits %lld depth %lld leaves %lld\n",i,n,dep,leaves);
 fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc==1)for(int i=16;i<32;i++)middle::run(i);
 else for(int j=1;j<argc;j++)middle::run(atoi(argv[j]));
}
