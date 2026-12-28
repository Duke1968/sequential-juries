#include "exchange.hpp"
namespace q3up{
template<int N>
std::array<I,N> add7(A a,R t,R d,bool old){
 using V=std::array<I,N>;
 auto rec=[&](auto&self,R u,int k,int m)->V{
   V result{};
   if(k+abs(m)>=8||u.l>=a[k].h)return result;
   R p=prob(u,a[k],t);
   if(k==5){
      R w=m>0?km(u,a[k],t):plusK(u,a[k],t);
      I wt=m>0?S-p.h:p.l;
      for(int i=0;i<N;i++){
        I g0=old?4*g(d.l,w.h)-4*gainup(up((i+1)*d.l,N),w.h):4*g(i*d.l/N,w.h);
        result[i]=mul(wt,max<I>(0,g0));
      }
      return result;
   }
   V l=self(self,plusK(u,a[k],t),k+1,1+m),r=self(self,km(u,a[k],t),k+1,1-m);
   for(int i=0;i<N;i++){
      I wt=l[i]<r[i]?p.h:p.l;
      result[i]=down(wt*l[i]+(S-wt)*r[i],S);
   }
   return result;
 };
 return rec(rec,half(a[0]),1,1);
}
I correction(A a,A b,R t){
  constexpr int N=12;
  auto A0=add7<N>(a,t,a[5],true);
  auto B0=add7<N>(b,t,a[5],false);
  I ans=S;for(int k=0;k<N;k++)ans=min(ans,A0[k]+B0[k]);
  return ans;
}
I swaps=0,limit=20000000;
bool trial(A o,int dep){
 split=-1;
 auto [x,y,z,c,d,t]=o;
 A a={x,y,z,1,c,d};
 int roles[][6]={{1,2,4,3,5,0},{0,2,4,3,1,5},{5,2,4,3,1,0},{5,1,4,3,2,0},{5,1,2,3,4,0}};
 auto perm=[&](A p,int k){A q;for(int i=0;i<6;i++)q[i]=p[roles[k][i]];return q;};
 if(dep<14){
  I u=upper(a,t);
  if(lower(perm(a,0),t,4)>u){directs++;return true;}
  for(int i=0;i<5;i++)if(lower(perm(a,i),t)>u){directs++;return true;}
 }
 if(dep>=10&&Proof{x,y,z,c,d,t}.run().l>0){swaps++;return true;}
 if(dep>=8&&tight::passes(o,1)){exempts++;return true;}
 A q;for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 R T=pt((t.l+t.h)/2);
 I best=-1;int rival=0;
 for(int i=0;i<5;i++){I v=lower(perm(q,i),T);if(v>best)best=v,rival=i;}
 I gap=4*(best-upper(q,T));
 A b=perm(a,rival);
 if(dep>=12&&t.l<S*7/8)gap+=correction(a,b,t);
 if(gap<=0)return false;
 auto f=Tree{a,t,true}.go(),g=Tree{b,t,false}.go();
 a[3]=t;q[3]=T;I amount=0;int tr[]={0,1,2,5,3,4};
 for(int i=0;i<6;i++){
   int j=roles[rival][i];
   I v=-((g.grad[i]-f.grad[j])*(a[j]-q[j])).l;gap-=v;
   if(v>amount&&a[j].h-a[j].l>=2){split=tr[j];amount=v;}
 }
 if(gap<=0)return false;centers++;return true;
}
void go(A a,int dep=0){
 auto &[x,y,z,c,d,t]=a;
 d.l=max(d.l,x.l);x.h=min(x.h,d.h);
 z.l=max(z.l,y.l);c.l=max(c.l,z.l);z.h=min(z.h,c.h);y.h=min(y.h,z.h);
 for(auto v:a)if(v.l>v.h)return;
 if(++visits>limit||dep>=60){
  printf("[FAIL] %lld depth%d %lld ctr %lld sw",visits,dep,centers,swaps);for(auto v:a)printf(" %.5f-%.5f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 highdepth=max<I>(highdepth,dep);
 if(trial(a,dep))return;
 if(dep>=28&&tight::passes(a,2)){exempts++;return;}
 if(dep>=32&&tight::passes(a,dep>=45?32:dep>=39?16:dep>=35?8:4)){exempts++;return;}
 int W[]={3,4,8,8,3,3},k=0;
 for(int j=1;j<6;j++)if(W[j]*(a[j].h-a[j].l)>W[k]*(a[k].h-a[k].l))k=j;
 if(split>=0)k=split;
 I m=(a[k].l+a[k].h)/2;check(m>a[k].l);A b=a;a[k].h=b[k].l=m;
 go(a,dep+1);go(b,dep+1);
}
}
int main(int argc,char**argv){
 check(argc==4);
 using namespace q3up;
 int i=atoi(argv[1]),j=atoi(argv[2]),k=atoi(argv[3]);
 check(i>=2&&i<=k&&j>=4&&j<=7&&k>=2&&k<=3);
 go({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),R(8*S/13,S),R(k*S/8,(k+1)*S/8),R(0,S)});
 printf("[PASS] %d %d %d %lld visits %lld center %lld direct %lld secant %lld swaps %lld depth\n",i,j,k,visits,centers,directs,exempts,swaps,highdepth);
}
