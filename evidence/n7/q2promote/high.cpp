#define V3REVERSE_PROBE
#include "../v3reverse/center.cpp"
namespace q2p{
int mode;
I cap=6000000,n=0,hmax=0,cent=0,direct=0;
int hi4[4][4]={{5,1,2,4},{1,5,2,4},{1,2,5,4},{1,2,4,5}};
int dim;
bool accept(A a){
 auto [x,y,z,t,c,d]=a;a[3]=1;R e=pt(S/2);
 R seq[]={y,z,1,c,pt(d.h),e};I u[]={y.h,z.h,S,c.h,d.h,S/2};
 I upper=up(x.h,4)+future(x.h/2,t.l,u,6)-loss(half(x),1,0,seq,t);
 auto L=hi4[mode];
 int order[][6]={{L[1],L[2],L[3],3,L[0],0},{L[0],L[2],L[3],3,L[1],0},{L[0],L[1],L[3],3,L[2],0}};
 auto perm=[&](A p,int j){A b;for(int i=0;i<6;i++)b[i]=p[order[j][i]];return b;};
 for(int k=0;k<3;k++){
  A fresh=perm(a,k);
  if((k==0&&lower(fresh,t,4)>upper)||lower(fresh,t)>upper){direct++;return true;}
 }
 A q;for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 R T=pt((t.l+t.h)/2);
 I best=-1;int k=0;
 for(int j=0;j<3;j++){
  I v=lower(perm(q,j),T);if(v>best)best=v,k=j;
 }
 A r=perm(q,k),b=perm(a,k);
 I gap=(uw::Engine{r,T,0}.go().g-uw::Engine{q,T,e}.go().g).l;
 if(gap<=0)return false;
 auto N=uw::Engine{b,t,0}.go(),O=uw::Engine{a,t,e}.go();
 a[3]=t;q[3]=T;
 I weight=0;
 for(int i=0;i<6;i++){
  int j=order[k][i];
  I w=-((N.d[i]-O.d[j])*(a[j]-q[j])).l;
  gap-=w;
  if(w>weight&&a[j].h-a[j].l>1)weight=w,dim=j;
 }
 if(gap<=0)return false;
 cent++;return true;
}
void explore_box(A a,int depth=0){
 auto L=hi4[mode];a[L[3]].l=max(a[L[3]].l,8*S/13);
 for(int j:{1,2,3})a[L[j]].l=max(a[L[j]].l,a[L[j-1]].l);
 for(int j:{2,1,0})a[L[j]].h=min(a[L[j]].h,a[L[j+1]].h);
 for(R p:a)if(p.l>p.h)return;
 if(++n>cap||depth>=56){
   printf("[FAIL] %d %lld %d",mode,n,depth);for(R v:a)printf(" %.5f~%.5f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 hmax=max<I>(hmax,depth);
 int w[]={3,4,5,2,5,5};dim=0;
 for(int i=1;i<6;i++)if(w[i]*(a[i].h-a[i].l)>w[dim]*(a[dim].h-a[dim].l))dim=i;
 if(accept(a))return;
 int j=dim;I f=a[j].h,m=(a[j].l+f)/2;check(a[j].l<m&&m<f);
 a[j].h=m;explore_box(a,depth+1);a[j]={m,f};explore_box(a,depth+1);
}
}
#ifndef Q2PROMOTE_PROBE
int main(int argc,char**argv){
 using namespace q2p;
 check(argc==4);
 mode=atoi(argv[1]);int i=atoi(argv[2]),j=atoi(argv[3]);
 check(mode>=0&&mode<=3&&i>=0&&i<=3&&j>=4&&j<=7);
 I low=mode<2&&i>=2?5*S/8:S/2;
 explore_box({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),R(0,S),R(S/2,S),R(low,S)});
 printf("[PASS] m%d i%d j%d %lld visits %lld center %lld direct %lld depth\n",mode,i,j,n,cent,direct,hmax);
}

#endif
