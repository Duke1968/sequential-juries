#define T4ZC_PROBE
#include "../t4zc/verify.cpp"
#include "secant.hpp"
namespace vp{
int mode;
I cap=50000000;
bool test(A o){
 split=-1;
 auto [x,y,z,c,d,t]=o;
 A a={x,y,z,1,c,d};
 int roles[][6]={{1,2,4,3,0,5},{0,2,4,3,1,5},{5,2,4,3,1,0}};
 if(mode)std::swap(roles[0][4],roles[0][5]);
 int n=mode?3:2;
 auto perm=[&](A p,int j){A b;for(int i=0;i<6;i++)b[i]=p[roles[j][i]];return b;};
 I old=upper(a,t);
 if(lower(perm(a,0),t,4)>old){directs++;return true;}
 for(int k=0;k<n;k++)if(lower(perm(a,k),t)>old){directs++;return true;}
 if(tight::passes(o,1)){exempts++;return true;}
 A q;
 for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 R mid=pt((t.l+t.h)/2);
 I best=-1;int rival=0;
 for(int k=0;k<n;k++){I v=lower(perm(q,k),mid);if(v>best)best=v,rival=k;}
 I gap=4*(best-upper(q,mid));
 A b=perm(a,rival);
 if(x.h>=S/4&&z.l<7*S/8&&t.l<S/2&&d.h>=S/4)
    gap+=t4zc_bonus::more7(a,b,t);
 if(gap<=0)return false;
 auto f=Tree{a,t,true}.go(),g=Tree{b,t,false}.go();
 a[3]=t;q[3]=mid;I loss=0;int tr[]={0,1,2,5,3,4};
 for(int i=0;i<6;i++){
   int j=roles[rival][i];
   I v=-((g.grad[i]-f.grad[j])*(a[j]-q[j])).l;gap-=v;
   if(v>loss&&a[j].h-a[j].l>=2){split=tr[j];loss=v;}
 }
 if(gap<=0)return false;centers++;return true;
}
void go(A a,int dep=0){
 auto &[x,y,z,c,d,t]=a;
 if(!mode)x.l=max(x.l,d.l);else d.l=max(d.l,x.l);
 if(!mode)d.h=min(d.h,x.h);else x.h=min(x.h,d.h);
 z.l=max(z.l,y.l);c.l=max(c.l,z.l);z.h=min(z.h,c.h);y.h=min(y.h,z.h);
 for(auto v:a)if(v.l>v.h)return;
 if(++visits>cap||dep>=64){
  printf("[FAIL] %lld depth%d",visits,dep);for(auto v:a)printf(" %.5f-%.5f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 highdepth=max<I>(highdepth,dep);
 if(test(a))return;
 if(dep>=28&&tight::passes(a,2)){exempts++;return;}
 if(dep>=32){
   int parts=dep>=45?32:dep>=39?16:dep>=35?8:4;
   if(tight::passes(a,parts)){exempts++;return;}
 }
 int W[]={2,4,9,9,2,3},k=0;
 for(int j=1;j<6;j++)if(W[j]*(a[j].h-a[j].l)>W[k]*(a[k].h-a[k].l))k=j;
 if(split>=0)k=split;
 I m=(a[k].l+a[k].h)/2;check(m>a[k].l);A b=a;a[k].h=b[k].l=m;
 go(a,dep+1);go(b,dep+1);
}
}
#ifndef V3PROMOTE_PROBE
int main(int argc,char**argv){
 check(argc==4);
 int i=atoi(argv[1]),j=atoi(argv[2]);vp::mode=atoi(argv[3]);
 check(i>=0&&i<=3&&j>=4&&j<=7&&(vp::mode==0||vp::mode==1));
 vp::go({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),R(8*S/13,S),R(0,S/2),R(0,S)});
 printf("[PASS] %d %d %d %lld visits %lld center %lld direct %lld secant %lld depth\n",i,j,vp::mode,visits,centers,directs,exempts,highdepth);
}
#endif
