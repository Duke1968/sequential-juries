#include "../q3up/exchange.hpp"
namespace low2{
I n=0,cent=0,swaps=0,limit=4000000,deep=0; int dim;
bool trial(A a,int depth){
 auto [x,y,z,t,c,d]=a; a[3]=1;
 int roles[][6]={{1,2,4,3,5,0},{5,2,4,3,1,0},{5,1,4,3,2,0},{5,1,2,3,4,0}};
 auto perm=[&](A p,int k){A b;for(int i=0;i<6;i++)b[i]=p[roles[k][i]];return b;};
 if(x.l>=S/4&&depth>=8&&q3up::Proof{x,y,z,c,d,t}.run().l>0){swaps++;return true;}
 A q;
 for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 R T=pt((t.l+t.h)/2);I best=-1;int k=0;
 for(int j=0;j<4;j++){I v=lower(perm(q,j),T);if(v>best)best=v,k=j;}
 A b=perm(a,k);
 I gap=4*(best-upper(q,T));
 if(depth>=10)gap+=t4zc_bonus::more7(a,b,t);
 if(gap<=0)return false;
 auto N=Tree{b,t,false}.go(),O=Tree{a,t,true}.go();
 a[3]=t;q[3]=T;
 I weight=0;
 for(int i=0;i<6;i++){
  int j=roles[k][i];I w=-((N.grad[i]-O.grad[j])*(a[j]-q[j])).l;
  gap-=w;
  if(w>weight&&a[j].h-a[j].l>1)weight=w,dim=j;
 }
 if(gap<=0)return false;
 cent++;return true;
}
void explore(A a,int depth=0){
 auto&[x,y,z,t,c,d]=a;
 z.l=max(z.l,max(y.l,d.l));c.l=max(z.l,c.l);
 z.h=min(z.h,c.h);y.h=min(y.h,z.h);d.h=min(d.h,z.h);
 for(R v:a)if(v.l>v.h)return;
 if(++n>limit||depth>=55){
  printf("[FAIL] after %lld depth %d",n,depth);
  for(R v:a)printf(" %.8f:%.8f",double(v.l)/S,double(v.h)/S);
  puts("");exit(1);
 }
 deep=max<I>(deep,depth);int w[]={3,4,5,2,5,4};dim=0;
 for(int i=1;i<6;i++)if(w[i]*(a[i].h-a[i].l)>w[dim]*(a[dim].h-a[dim].l))dim=i;
 if(trial(a,depth))return;
 int j=dim;I f=a[j].h,m=(a[j].l+f)/2;check(a[j].l<m&&m<f);
 a[j].h=m;explore(a,depth+1);a[j]={m,f};explore(a,depth+1);
}
}
int main(int argc,char**argv){
 using namespace low2;
 check(argc==3); int i=atoi(argv[1]),j=atoi(argv[2]);
 check(2<=i&&i<4&&4<=j&&j<8);
 explore({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),R(0,S),R(8*S/13,S),R(S/2,5*S/8)});
 printf("[PASS] i%d j%d %lld visits %lld center %lld swaps %lld depth\n",i,j,n,cent,swaps,low2::deep);
}
