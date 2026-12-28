#define Q1OPEN_PROBE
#include "../q1open/verify.cpp"
namespace top {
using qq::dim;using qq::mode;
bool trim(B& b){
 auto &[x,y,z,t,c,d,e]=b;
 c.l=max(c.l,e.l);d.l=max(d.l,e.l);e.h=min({e.h,c.h,d.h});
 return qq::trim(b);
}
I visits,maxdepth,centers,reversals;
void walk(B b,int dep=0){
 if(!trim(b))return;
 if(++visits>18000000||dep>52){
   printf("[FAIL] q0open dep %d",dep);
   for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);
   puts("");exit(1);
 }
 maxdepth=max<I>(maxdepth,dep);
 dim=-1;
 if(dep>=5&&qq::test(b)){++centers;return;}
 if(dep>=12&&ex::flip(b)){++reversals;return;}
 const int wt[]={7,8,6,3,7,7,3};
 int k=0;
 for(int i=1;i<7;i++)if((b[i].h-b[i].l)*wt[i]>(b[k].h-b[k].l)*wt[k])k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B a=b;a[k].h=b[k].l=mid;
 walk(a,dep+1);walk(b,dep+1);
}
void panel(int m,int j){
 mode=m;
 R h(S/2,S),t(0,S),x(j*S/8,(j+1)*S/8);
 visits=maxdepth=centers=reversals=0;
 walk({x,h,h,t,h,h,h});
 printf("[PASS] q0open m%d j%d visits %lld max %lld center %lld reversal %lld\n",mode,j,visits,maxdepth,centers,reversals);
 fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc==1){for(int m:{0,1})for(int j:{6,5,7,4})top::panel(m,j);}
 else{
   check(argc==3);int m=atoi(argv[1]),j=atoi(argv[2]);
   check(0<=m&&m<=1&&4<=j&&j<=7);top::panel(m,j);
 }
}
