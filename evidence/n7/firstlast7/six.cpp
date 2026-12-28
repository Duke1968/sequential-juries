#include "common.hpp"
#include "six.hpp"
namespace firstlast{
I sell(Arr b){
 auto [x,y,z,t,c,d,e]=b;
 auto conv=[](R r){return secant::R(r.l,r.h);};
 return secant::q3up::P2{{conv(x),conv(y),conv(z),conv(c),conv(d),conv(t)}}.run().l;
}


I visits,maxdepth;
void go(B b,int level=0){
 if(!trim(b,1))return;
 b[4].l=max(b[4].l,b[5].l);b[5].h=min(b[5].h,b[4].h);
 if(b[4].l>b[4].h||b[5].l>b[5].h)return;
 if(++visits>120000000||level>=59){
   printf("[FAIL] guard %lld %d",visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 if(sell(b)>0)return;
 const int wt[]={7,6,6,3,6,6};int k=0;
 for(int i=1;i<6;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;
 check(b[k].l<mid&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 go(a,level+1);go(b,level+1);
}
void panel(int j){
 visits=maxdepth=0;
 R h(S/2,S),T(0,S),X(j*S/8,(j+1)*S/8);
 go({X,h,h,T,h,h,T});
 printf("[PASS] firstlast7 six x%d visits %lld depth %lld\n",j,visits,maxdepth);
 fflush(stdout);
}
}
int main(int argc,char **argv){
 check(argc==1||argc==2);
 int j=argc==1?4:std::atoi(argv[1]);check(4<=j&&j<=7);
 for(int b=j;b<=(argc==1?7:j);b++)firstlast::panel(b);
}
