#define Q2SIXLOW_PROBE
#include "../q2sixlow/verify.cpp"
namespace qst{
using trial::Id;
Id inc{0,1,2,3,4,5};
int split,side;
I n,dep,sw5,sw6,cen;
bool test(B b,int dep){
 if(dep>=6&&b[3].h-b[2].l<=S/7){
   B p=b;R u(b[2].l,b[3].h);p[2]=p[3]=u;
   auto val=trial::score(p,inc,true);
   if(val.d[2].l>val.d[3].h){sw5++;return true;}
 }
 if(!side&&dep>=7&&b[4].h-b[2].l<=S/7){
   B p=b;R u(b[2].l,b[4].h);p[2]=p[4]=u;
   auto val=trial::score(p,inc,true);
   if(val.d[2].l>val.d[4].h){sw6++;return true;}
 }
 B p=b;for(R&v:p)v=pt((v.l+v.h)/2);
 int z[]={0,1,2,3,4,5};
 std::sort(z,z+6,[&](int a,int d){return p[a].l==p[d].l?a<d:p[a].l<p[d].l;});
 int a=z[0],h=z[1],j=z[2],k=z[3],l=z[4],m=z[5];
 Id ids[]={{k,l,m,j,h,a},{j,l,m,k,h,a},{j,k,m,l,h,a},{k,l,m,j,h,a},{k,m,l,j,h,a},{l,m,k,j,h,a},{k,l,m,h,j,a},{0,1,3,2,4,5},{0,1,4,3,2,5},{0,1,3,4,2,5}};
 I old=trial::pointscore(p,inc,true).h,top=0;int best=0;
 for(int i=0;i<10;i++){
   I v=trial::pointscore(p,ids[i],i>=3).l-old;
   if(v>top)top=v,best=i;
 }
 if(top<=0)return false;
 auto O=trial::score(b,inc,true),N=trial::score(b,ids[best],best>=3);
 I high=0;
 for(int i=0;i<7;i++){
   R g=i==6?N.t-O.t:N.d[i]-O.d[i];
   I loss=-(g*(b[i]-p[i])).l;
   top-=loss;
   if(loss>high&&b[i].h-b[i].l>1)high=loss,split=i;
 }
 if(top<=0)return false;
 cen++;return true;
}
void go(B b,int d0=0){

 auto &[x,y,w,c,d,e,t]=b;
 y.l=max(y.l,x.l);x.h=min(x.h,y.h);
 c.l=max(c.l,d.l);d.h=min(d.h,c.h);
 if(!side){d.l=max(d.l,w.l);w.h=min(w.h,d.h);}
 else {c.l=max(c.l,w.l);w.h=min(w.h,c.h);d.h=min(d.h,w.h);w.l=max(w.l,d.l);}
 e.h=min({e.h,x.h,w.h,d.h});x.l=max(x.l,e.l);w.l=max(w.l,e.l);d.l=max(d.l,e.l);
 for(auto a:b)if(a.h<a.l)return;
 n++;dep=max<I>(dep,d0);
 if(n>40000000||d0>=55){
  printf("[FAIL] guard %lld depth%d",n,d0);for(auto a:b)printf(" %.4f-%.4f",a.l/double(S),a.h/double(S));puts("");exit(1);
 }
 int wt[]={5,6,6,5,5,2,3};split=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[split]*(b[split].h-b[split].l))split=i;
 if(d0>=4&&test(b,d0))return;
 int k=split;I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B a=b;a[k].h=b[k].l=mid;
 go(a,d0+1);go(b,d0+1);
}
void run(int i,int m){
 side=m/2;m%=2;n=dep=cen=sw5=sw6=0;
 R hi(S/2,S),lo(0,S/2);
 go({hi,hi,R(i*S/8,(i+1)*S/8),hi,hi,m?hi:lo,R(0,S)});
 printf("[PASS] m%d w%d nodes%lld depth%lld side%d sw5 %lld sw6 %lld center %lld\n",m,i,n,dep,side,sw5,sw6,cen);fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc>1){check(argc==3);int i=atoi(argv[1]),m=atoi(argv[2]);check(i>=4&&i<=7&&m>=0&&m<=3);qst::run(i,m);return 0;}
 for(int m=0;m<4;m++)for(int i=4;i<8;i++)qst::run(i,m);
}
