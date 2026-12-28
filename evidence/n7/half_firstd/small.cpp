#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
namespace smallcase{
using A6=std::array<R,6>;
I count=0,deepest=0;
bool pass(A6 a){
 auto [x,y,H,c,d,t]=a;
 // e <= d. Raise to d for the incumbent only.
 R seq[]={y,H,1,c,d,d};
 I h[]={y.h,H.h,S,c.h,d.h,d.h};
 I ub=up(x.h,4)+future(x.h/2,t.l,h,6);
 A rival={R(max(d.l,y.l),max(d.h,y.h)),c,H,1,R(min(d.l,y.l),min(d.h,y.h)),x};
 if(lower(rival,t,4)>ub)return true;
 ub-=loss(half(x),1,0,seq,t);
 if(lower(rival,t,4)>ub||lower(rival,t)>ub)return true;
 return false;
}
void walk(A6 a,int dep=0){
 auto& [x,y,H,c,d,t]=a;
 y.h=min(y.h,up(c.h,2));x.h=min(x.h,y.h);d.h=min(d.h,c.h);x.h=min(x.h,d.h);
 y.l=max(y.l,x.l);d.l=max(d.l,x.l);c.l=max({c.l,2*y.l,d.l});
 for(auto b:a)if(b.l>b.h)return;
 if(++count>25000000||dep>65){
  printf("[FAIL] depth%d visits%lld",dep,count);
  for(auto v:a)printf(" %.8f..%.8f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 if(pass(a)){deepest=max<I>(deepest,dep);return;}
 int w[]={2,3,7,5,5,1},k=0;
 for(int i=1;i<6;i++)if(w[i]*(a[i].h-a[i].l)>w[k]*(a[k].h-a[k].l))k=i;
 I mid=(a[k].h+a[k].l)/2;check(mid>a[k].l);A6 b=a;b[k].h=a[k].l=mid;
 walk(b,dep+1);walk(a,dep+1);
}
}
int main(){
 using namespace smallcase;
 R r(0,S/4);
 walk({r,r,R(8*S/13,S),R(5*S/32,S/2),R(0,S/2),R(0,S)});
 printf("[PASS] small visits%lld depth%lld\n",smallcase::count,deepest);
}
