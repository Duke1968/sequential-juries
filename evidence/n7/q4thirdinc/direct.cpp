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

namespace reverse_pair {
I visits,maxdep;
void visit(B b,int dep=0){
 auto& [x,y,w,c,d,e,t]=b;
 d.l=max(d.l,e.l);
 e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 x.h=min(x.h,2*y.h);
 y.l=max(y.l,x.l/2);
 const I th=2*S/3;
 if(x.h<=th)w.l=max(w.l,th);
 if(w.h<=th)x.l=max(x.l,th);
 for(auto a:b)if(a.h<a.l)return;
 if(++visits>30000000||dep>65){
   printf("[FAIL] decreasing opening visits%lld depth%d\n",visits,dep);
   std::exit(1);
 }
 maxdep=max<I>(maxdep,dep);
 if(weak12::compare(b))return;
 const int wt[]={6,2,8,3,2,1,1};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B g=b;g[k].h=b[k].l=mid;
 visit(g,dep+1);visit(b,dep+1);
}
}

int main(){
 using namespace reverse_pair;
 const R low(0,S/2),y(S/4,S/2),t(0,S);
 for(int k:{0,1}){
   visits=maxdep=0;
   R x=k ? R(3*S/4,S) : R(S/2,3*S/4);
   R w(S/2,k ? S : 13*S/16);
   visit({x,y,w,low,low,low,t});
   printf("[PASS] decreasing opening direct case %d visits %lld depth %lld\n",k,visits,maxdep);
 }
}
