#define Q1FOUR_PROBE
#include "../q1four/verify.cpp"
namespace lower_z{
using q1::Arr;
bool trim(Arr&b){
 auto &[x,y,z,t,c,d,e]=b;
 for(int j=0;j<2;j++){
    x.h=min(x.h,e.h);e.l=max(e.l,x.l);
    y.l=max(y.l,x.l);d.l=max(d.l,e.l);
    z.l=max({z.l,y.l,d.l});c.l=max(c.l,z.l);z.h=min(z.h,c.h);
    y.h=min(y.h,z.h);d.h=min(d.h,z.h);
    e.h=min(e.h,d.h);x.h=min(x.h,y.h);
    for(R a:b)if(a.l>a.h)return false;
 }
 return true;
}
I visits,maxdepth,ni,nc;
void go(Arr b,int level=0){
 if(!trim(b))return;
 if(++visits>18000000||level>=59){
   printf("[FAIL] guard %lld %d\n",visits,level);exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 if(level>=8&&q1::rises(b)){ni++;return;}
 q1::dim=-1;
 if(level>=5&&q1::centered(b)){nc++;return;}
 const int wt[]={7,6,6,3,6,6,5};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(q1::dim!=-1)k=q1::dim;
 I mid=(b[k].l+b[k].h)/2;
 Arr a=b;a[k].h=b[k].l=mid;
 check(b[k].l>a[k].l&&b[k].h>b[k].l);
 go(a,level+1);go(b,level+1);
}
void panel(int j){
 q1::mode=1;visits=maxdepth=ni=nc=0;
 R h(S/2,S),T(0,S),X(j*S/8,(j+1)*S/8);
 go({X,h,h,T,h,h,h});
 printf("[PASS] firstlast7 lowz x%d visits %lld depth %lld exchange %lld centered %lld\n",j,visits,maxdepth,ni,nc);
 fflush(stdout);
}
}
int main(int argc,char **argv){
 check(argc==1||argc==2);
 int j=argc==1?4:std::atoi(argv[1]);check(4<=j&&j<=7);
 for(int b=j;b<=(argc==1?7:j);b++)lower_z::panel(b);
}
