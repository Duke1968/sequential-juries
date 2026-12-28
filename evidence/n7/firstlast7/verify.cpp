#include "common.hpp"
namespace firstlast{
I visits,maxdepth,ni,nc;
void go(B b,int level=0){
 if(!trim(b,0))return;
 if(++visits>18000000||level>=59){
   printf("[FAIL] guard %lld %d",visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 if(level>=8&&rate(b,0)>0){ni++;return;}
 dim=-1;
 if(level>=5&&test(b,0)){nc++;return;}
 const int wt[]={7,6,6,3,6,6,5};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim!=-1)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 B a=b;a[k].h=b[k].l=mid;
 check(b[k].l>a[k].l&&b[k].h>b[k].l);
 go(a,level+1);go(b,level+1);
}
void panel(int j){
 visits=maxdepth=ni=nc=0;
 R h(S/2,S),T(0,S),X(j*S/8,(j+1)*S/8);
 go({X,h,h,T,h,h,h});
 printf("[PASS] firstlast7 x%d visits %lld depth %lld exchange %lld centered %lld\n",j,visits,maxdepth,ni,nc);
 fflush(stdout);
}
}
int main(int argc,char **argv){
 check(argc==1||argc==2);
 int j=argc==1?4:std::atoi(argv[1]);check(4<=j&&j<=7);
 for(int b=j;b<=(argc==1?7:j);b++)firstlast::panel(b);
}
