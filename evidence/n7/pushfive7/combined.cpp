#define Q1FOUR_PROBE
#include "../q1four/verify.cpp"

#include "../v3promote/secant.hpp"
namespace qm{
using q1::Id;using q1::eval;using q1::value;using q1::base;using q1::Arr;
int dim;I ccount;
bool center(Arr b){
 Arr a=b;for(auto &v:a)v=pt((v.l+v.h)/2);
 std::array<int,5> rank={0,1,2,4,5};
 std::sort(rank.begin(),rank.end(),[&](int i,int j){return a[i].l==a[j].l?i<j:a[i].l<a[j].l;});
 auto [A,B,C,D,E]=rank;
 Id rivals[]={{C,D,E,3,B,A,6},{B,D,E,3,C,A,6},{B,C,E,3,D,A,6},{C,D,E,3,A,B,6},{0,1,4,3,2,5,6},{5,1,2,3,4,0,6},{1,5,2,3,4,0,6}};
 R old=value(a,base);Id candidate=base;I gap=0;
 for(auto id:rivals){
  I s=value(a,id).l-old.h;
  if(s>gap)gap=s,candidate=id;
 }
 if(gap<=0)return false;
 auto O=eval(b,base),N=eval(b,candidate);
 I worst=0;
 for(int j=0;j<7;j++){
  R grad=j==6?N.de-O.de:N.d[j]-O.d[j];
  I fee=-(grad*(b[j]-a[j])).l;gap-=fee;
  if(fee>worst&&b[j].h-b[j].l>1)worst=fee,dim=j;
 }
 return gap>0;
}

I n,dep;
void go(Arr b,int d0=0){
 auto &[x,y,z,t,c,d,e]=b;
 c.l=max(c.l,z.l);z.h=min(z.h,c.h);d.h=min(d.h,z.h);
 y.h=min(y.h,z.h);x.h=min({x.h,y.h,d.h});y.l=max(y.l,x.l);d.l=max(d.l,x.l);z.l=max({z.l,d.l,y.l});
 e.h=min(e.h,x.h);x.l=max(x.l,e.l);
 for(auto a:b)if(a.h<a.l)return;
 n++;dep=max<I>(dep,d0);
 if(n>65000000||d0>=55){
  printf("[FAIL] guard %lld depth%d",n,d0);for(auto a:b)printf(" %.4f-%.4f",a.l/double(S),a.h/double(S));puts("");exit(1);
 }
  dim=-1;
 if(d0>=6){tight::rel=lo(1,e/d); if(tight::test({x,y,z,c,d,t}))return;}
 if(d0>=7&&center(b)){ccount++;return;}
 int wt[]={4,5,9,3,9,4,2},k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Arr a=b;a[k].h=b[k].l=mid;
 go(a,d0+1);go(b,d0+1);
}
void run(int i,int m){
 ccount=n=dep=0;
 R hi(S/2,S),lo(0,S/2);
 q1::mode=1;go({hi,hi,R(i*S/8,(i+1)*S/8),R(0,S),hi,hi,m?hi:lo});
 printf("[PASS] m%d z%d nodes%lld depth%lld centered%lld\n",m,i,n,dep,ccount);fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc>1){check(argc==3);int i=atoi(argv[1]),m=atoi(argv[2]);check(i>=4&&i<=7&&m>=0&&m<=1);qm::run(i,m);return 0;}
 for(int m=0;m<2;m++)for(int i=4;i<8;i++)qm::run(i,m);
}
