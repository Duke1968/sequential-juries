#define Q2OPEN_PROBE
#include "../q2open/verify.cpp"
namespace one{
using namespace qopen;
void scan(B b,int level=0){
 auto &[x,y,w,c,d,e,t]=b;
 x.l=max(x.l,y.l);y.h=min(y.h,x.h);
 if(max({x.h,w.h,c.h,d.h})<=2*S/3)return;
 if(x.l>2*S/3&&w.l>=7*S/8)return;
 if(w.l>=7*S/8)x.h=min(x.h,2*S/3+1);
 for(R v:b)if(v.h<v.l)return;
 if(++qopen::visits>20000000||level>=56){
   printf("[FAIL] guard %lld %d",qopen::visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 dim=-1;
 if(level>=3&&inc(b)){ni++;return;}
 if(level>=3&&test(b)){nc++;return;}
 int wt[]={7,8,6,6,5,3,4},k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 scan(a,level+1);scan(b,level+1);
}
void run(int i,int j){
 qopen::visits=maxdepth=ni=nc=0;
 R h(S/2,S),l(0,S/2),T(0,S),X(i*S/8,(i+1)*S/8),Z(j*S/8,(j+1)*S/8);
 scan({X,h,Z,h,h,l,T});
 printf("[PASS] x%d w%d visits %lld depth %lld swap %lld centered %lld\n",i,j,qopen::visits,maxdepth,ni,nc);
 fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc==3){
   int i=atoi(argv[1]),j=atoi(argv[2]);check(i>=4&&i<=7&&j>=4&&j<=7);
   one::run(i,j);return 0;
 }
 check(argc==1);
 for(int i=4;i<=7;i++)for(int j=4;j<=7;j++)one::run(i,j);
}
