#define Q2MID_PROBE
#include "../q2middle/verify.cpp"
namespace q1{
using Id=std::array<int,7>;
using ex::G;
using uw::Arr;
I seen=0,cent=0,swaps=0,limit=8000000,deepest=0;
int dim=0,mode;
Id base{0,1,2,3,4,5,6};
G eval(Arr a,Id q){
 A b;for(int j=0;j<6;j++)b[j]=a[q[j]];b[3]=1;
 G out=ex::Tree{b,a[3],a[q[6]]}.go();
 auto g=out;
 for(int j=0;j<7;j++){
    R grad=j==6?out.de:out.d[j];
    if(q[j]==6)g.de=grad;else g.d[q[j]]=grad;
 }
 return g;
}
#include "value.hpp"
I improved=0;
bool rises(Arr p){
 R W(p[0].l,p[6].h);p[0]=p[6]=W;
 G g=eval(p,base);
 return g.d[0].l>g.de.h;
}
bool centered(Arr p){
 Arr a;for(int i=0;i<7;i++)a[i]=pt((p[i].l+p[i].h)/2);
 R old=value(a,base);
 int k[]={1,2,4,5,6};
 std::sort(k,k+5,[&](int i,int j){return a[i].l==a[j].l?i<j:a[i].l<a[j].l;});
 int A0=k[0],B=k[1],C=k[2],D=k[3],E=k[4];
 Id rivals[]={{C,D,E,3,B,A0,0},{B,D,E,3,C,A0,0},{B,C,E,3,D,A0,0},{0,2,1,3,4,5,6}};
 int count=mode==0?4:3;
 I best=-(1LL<<58);Id perm=base;
 for(int j=0;j<count;j++){
   R q=value(a,rivals[j]);I gap=q.l-old.h;
   if(gap>best)best=gap,perm=rivals[j];
 }
 if(best<=0)return false;
 G O=eval(p,base),N=eval(p,perm);I maxloss=0;
 for(int j=0;j<7;j++){
  R grad=j==6?N.de-O.de:N.d[j]-O.d[j];
  I v=-(grad*(p[j]-a[j])).l;best-=v;
  if(v>maxloss&&p[j].h-p[j].l>1)maxloss=v,dim=j;
 }
 return best>0;
}
void panel(Arr a,int dep=0){
 auto& [x,y,z,t,c,d,e]=a;
 if(mode==0)y.l=max(y.l,z.l),z.h=min(z.h,y.h);
 if(mode==1)z.l=max(z.l,y.l),y.h=min(z.h,y.h);
 e.h=min(e.h,min(c.h,d.h));d.l=max(d.l,e.l);c.l=max(c.l,e.l);
 for(R p:a)if(p.l>p.h)return;
 if(++seen>limit||dep>54){
  printf("[FAIL] visits %lld depth %d",seen,dep);for(R p:a)printf(" %.6f~%.6f",double(p.l)/S,double(p.h)/S);puts("");exit(1);
 }
 deepest=max<I>(deepest,dep);
 if(mode==0&&ex::activeY(a)){swaps++;return;}
 int wt[]={4,6,7,2,5,5,4};dim=0;
 for(int i=1;i<7;i++)if(wt[i]*(a[i].h-a[i].l)>wt[dim]*(a[dim].h-a[dim].l))dim=i;
 if(mode==1&&dep>=10&&e.h-x.l<=S/4&&rises(a)){improved++;return;}
 if(dep>=5&&centered(a)){cent++;return;}
 int j=dim;I f=a[j].h,m=(f+a[j].l)/2;check(a[j].l<m&&m<f);
 a[j].h=m;panel(a,dep+1);a[j]={m,f};panel(a,dep+1);
}
}
#ifndef Q1FOUR_PROBE
int main(int argc,char**argv){
 check(argc==3);
 q1::mode=atoi(argv[1]);
 int j=atoi(argv[2]);
 check(q1::mode>=0&&q1::mode<=1&&j>=4&&j<=7);
 R high(S/2,S);
 q1::panel({R(0,S/2),R(j*S/8,(j+1)*S/8),high,R(0,S),high,high,high});
 printf("[PASS] m%d y%d visits %lld center %lld swaps %lld first-last %lld depth %lld\n",q1::mode,j,q1::seen,q1::cent,q1::swaps,q1::improved,q1::deepest);
}
#endif
