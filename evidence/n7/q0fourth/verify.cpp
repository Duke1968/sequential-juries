#define Q2SIXLOW_PROBE
#include "../q2sixlow/verify.cpp"
namespace qfour{
using trial::Id;
Id org{0,1,2,3,4,5};
I seen,classic,centers,deepest,cap=24000000;
int split;
bool test(B b,int dep){
 if(dep>=9&&b[5].h-b[2].l<=S/8){
   B q=b;q[2].h=b[5].h;q[5].l=b[2].l;
   auto val=trial::score(q,org,true);
   if(val.d[2].l>val.d[5].h){++classic;return true;}
 }
 B p=b;for(R&v:p)v=pt((v.l+v.h)/2);
 int z[]={0,1,2,3,4,5};
 std::sort(z,z+6,[&](int a,int d){return p[a].l==p[d].l?a<d:p[a].l<p[d].l;});
 int a=z[0],h=z[1],j=z[2],k=z[3],l=z[4],m=z[5];
 Id ids[]={{k,l,m,j,h,a},{j,l,m,k,h,a},{j,k,m,l,h,a},{k,l,m,j,h,a},{k,m,l,j,h,a},{l,m,k,j,h,a},{0,1,5,3,4,2}};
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
 y.l=max(y.l,x.l);x.h=min(x.h,y.h);
 e.l=max(e.l,w.l); c.l=max(c.l,e.l); d.l=max(d.l,e.l);
 e.h=min({e.h,c.h,d.h}); w.h=min(w.h,e.h);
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
 b[k].h=m;qfour::visit(b,dep+1);b[k]={m,f};qfour::visit(b,dep+1);
}
}
#ifndef Q0FOURTH_PROBE
int main(int argc,char**argv){
 check(argc==3);int j=atoi(argv[1]),i=atoi(argv[2]);
 check(4<=j&&j<=i&&i<8);
 R h(S/2,S);
 qfour::visit(B{h,h,R(j*S/8,(j+1)*S/8),R(i*S/8,(i+1)*S/8),h,h,R(0,S)});
 printf("[PASS] w%d c%d visits %lld centered %lld swaps %lld depth %lld\n",j,i,qfour::seen,qfour::centers,qfour::classic,qfour::deepest);
}
#endif
