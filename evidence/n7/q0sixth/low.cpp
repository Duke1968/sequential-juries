#define Q2SIXLOW_PROBE
#include "../q2sixlow/verify.cpp"
namespace qsix{
using trial::Id;
Id org{0,1,2,3,4,5};
I seen,classic,centers,deepest,cap=24000000;
int split;
bool test(B b,int dep){
 if(dep>=9&&b[4].h-b[0].l<=S/8){
   B q=b;q[0].h=b[4].h;q[4].l=b[0].l;
   auto val=trial::score(q,org,true);
   if(val.d[0].l>val.d[4].h){++classic;return true;}
 }
 B p=b;for(R&v:p)v=pt((v.l+v.h)/2);
 int z[]={0,1,2,3,4,5};
 std::sort(z,z+6,[&](int a,int d){return p[a].l==p[d].l?a<d:p[a].l<p[d].l;});
 check(b[5].l>=S/2||z[0]==5);
 int a=z[0],h=z[1],j=z[2],k=z[3],l=z[4],m=z[5];
 Id ids[]={{k,l,m,j,h,a},{j,l,m,k,h,a},{j,k,m,l,h,a},{k,l,m,j,h,a},{k,m,l,j,h,a},{l,m,k,j,h,a},{4,1,2,3,0,5}};
 I old=trial::pointscore(p,org,true).h,top=0;int best=0;
 for(int i=0;i<7;i++){
   I v=trial::pointscore(p,ids[i],i>=3).l-old;
   if(v>top)top=v,best=i;
 }
 if(top<=0)return false;
 auto O=trial::score(b,org,true),N=trial::score(b,ids[best],best>=3);
 I high=0;
 for(int i=0;i<7;i++){
   R g=i==6?N.t-O.t:N.d[i]-O.d[i];
   I loss=-(g*(b[i]-p[i])).l;
   top-=loss;
   if(loss>high&&b[i].h-b[i].l>1)high=loss,split=i;
 }
 if(top<=0)return false;
 centers++;return true;
}
void visit(B b,int dep=0){
 auto &[x,y,w,c,d,e,t]=b;
 x.l=max(x.l,e.l);y.l=max(y.l,x.l);c.l=max(c.l,x.l);d.l=max(d.l,x.l);w.l=max({w.l,c.l,d.l});
 c.h=min(c.h,w.h);d.h=min(d.h,w.h);x.h=min({x.h,c.h,d.h,y.h});e.h=min(e.h,x.h);
 for(R r:b)if(r.l>r.h)return;
 if(++seen>cap||dep>56){
  printf("[FAIL] visits %lld depth %d",seen,dep);for(R p:b)printf(" %.6f:%.6f",double(p.l)/S,double(p.h)/S);
  puts("");exit(1);
 }
 deepest=max<I>(deepest,dep);
 int weights[]={5,6,6,5,5,3,2};split=0;
 for(int i=1;i<7;i++)if(weights[i]*(b[i].h-b[i].l)>weights[split]*(b[split].h-b[split].l))split=i;
 if(dep>=4&&test(b,dep))return;
 int k=split;I f=b[k].h,m=(b[k].l+f)/2;check(b[k].l<m&&m<f);
 b[k].h=m;qsix::visit(b,dep+1);b[k]={m,f};qsix::visit(b,dep+1);
}
}
#ifndef Q0SIXTH_PROBE
int main(int argc,char**argv){
 check(argc==3);int j=atoi(argv[1]),i=atoi(argv[2]);
 check(4<=i&&i<=j&&j<=6);
 R h(S/2,S);
 qsix::visit(B{R(i*S/8,(i+1)*S/8),h,R(j*S/8,(j+1)*S/8),h,h,R(0,S),R(0,S)});
 printf("[PASS] w%d x%d visits %lld centered %lld swaps %lld depth %lld\n",j,i,qsix::seen,qsix::centers,qsix::classic,qsix::deepest);
}
#endif
