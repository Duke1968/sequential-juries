#define Q3MID_PROBE
#include "../q3mid/verify.cpp"
namespace trial {
// Integrate on n equal pieces of the second/fourth exchange.
bool exchanged(B b,int n=1){
 auto [x,y,w,a,c,e,t]=b;
 R q=half(x),L=sharp(q,w,y,t);
 if(L.h<=0)return false;
 I gap=0;
 for(int i=0;i<n;i++){
   R h(((n-i-1)*y.l+(i+1)*w.l)/n, up((n-i)*y.h+i*w.h,n));
   R k(((n-i)*w.l+i*y.l)/n, up((n-i-1)*w.h+(i+1)*y.h,n));
   gap+=dtail(q,h,k,a,c,e,t).l;
 }
 return n*L.l+gap>0;
}
I wins,sorted_by_grid,sorted_direct;
using midfour::visits;
void visit_top(B b,I d=0){
 if(!trim(b))return;
 if(++visits>3000000||d>65){
  printf("[FAIL] %lld visits depth %lld",visits,d);
  for(auto u:b)printf(" %lld..%lld",u.l,u.h);
  puts("");std::exit(1);
 }
 dep=max(dep,d);
 if(d>=4){
  if(nine::sufficient(b)){sorted_by_grid++;return;}
  if(exchanged(b)||(d>=13&&exchanged(b,4))){wins++;return;}
  if(midfour::sorting(b)){sorted_direct++;return;}
  if(d>=24&&exchanged(b,16)){wins++;return;}
 }
 const int wt[]={4,4,5,6,5,3,2};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visit_top(a,d+1);visit_top(b,d+1);
}
void slab(int band,int j){
 visits=dep=wins=sorted_by_grid=sorted_direct=0;
 R hi(S/2,S),lo(S/16,S/2);
 R w(band*S/32,band==30?S:30*S/32);
 visit_top(B{hi,hi,w,lo,lo,R(0,S/2),R(j*S/16,(j+1)*S/16)});
 printf("[PASS] 3564120 w %d t %d visits %lld depth %lld secant %lld direct sort %lld quadratic %lld\n",
        band,j,visits,dep,wins,sorted_direct,sorted_by_grid);
 fflush(stdout);
}
}
#ifndef Q3TOP_PROBE
int main(int argc,char**argv){
 check(argc<=3);
 int band=argc>=2?std::atoi(argv[1]):30;
 int j=argc==3?std::atoi(argv[2]):0;
 check((band==30||band==29)&&0<=j&&j<=5);
 guide::go(1);guide::go(0);
 for(int k=band;k>=(argc>=2?band:29);--k)
   for(int i=j;i<(argc==3?j+1:6);++i)trial::slab(k,i);
}
#endif
