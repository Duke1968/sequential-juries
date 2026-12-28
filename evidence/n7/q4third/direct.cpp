#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main old_main
#include "../third_pair/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

namespace q4 {
I visits,maxdep;
void visit(B b,int kcase,int dep=0){
 auto& [x,y,w,c,d,e,t]=b;
 d.l=max(d.l,e.l);
 e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 x.h=min(x.h,2*y.h); y.l=max(y.l,x.l/2);
 if(y.h<=S/3)x.l=max(x.l,S-2*y.h);
 y.l=max(y.l,min(S/3,(S-x.h)/2));
 const I th=2*S/3;
 if(w.h<=th&&c.h<=th)d.l=max(d.l,th);
 if(w.h<=th&&d.h<=th)c.l=max(c.l,th);
 if(d.h<=th&&c.h<=th)w.l=max(w.l,th);
 // Complement of the exchange for each chart, retaining boundaries.
 if(!kcase){
   if(d.h<=5*S/8)w.h=min(w.h,13*S/16);
   if(w.l>=13*S/16)d.l=max(d.l,5*S/8);
 }else{
   if(d.h<=5*S/8)w.h=min(w.h,7*S/8);
   if(w.l>=7*S/8)d.l=max(d.l,5*S/8);
 }
 for(auto a:b)if(a.h<a.l)return;
 if(++visits>50000000||dep>70){
   printf("[FAIL] case direct visits%lld depth%d\n",visits,dep);std::exit(1);
 }
 maxdep=max<I>(maxdep,dep);
 if(weak12::compare(b))return;
 const int wt[]={1,2,10,6,4,1,1};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B g=b;g[k].h=b[k].l=mid;
 visit(g,kcase,dep+1);visit(b,kcase,dep+1);
}
}

int main(){
 using namespace q4;
 const R low(0,S/2),high(S/2,S),y(S/4,S/2),t(0,S);
 for(int k:{0,1}){
   visits=maxdep=0;
   visit({low,y,high,k?low:high,k?high:t,t,t},k);
   printf("[PASS] direct case %d visits %lld depth %lld\n",k,visits,maxdep);
 }
}
