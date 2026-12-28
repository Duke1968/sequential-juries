#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main fifth_main
#include "fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
using Vol=std::array<R,3>;
struct Pair{R a,b,p;};
Pair pair_at(R v,R w,R t){
  return {bias(v,w,t,1),bias(v,w,t,-1),prob(v,w,t,1)};
}
I mixhi(R p,I a,I b){return -mixlo(p,-a,-b);}
bool rotation(Vol b,bool herd){
 R x=b[0],z=b[1],t=b[2];
 auto old=pair_at(x/2,1,t);
 if(z.h<old.b.l)return true;
 z.l=max(z.l,old.b.l);
 if(herd){
    if(z.l>old.a.h)return true;
    z.h=min(z.h,old.a.h);
 }else{
    if(z.h<old.a.l)return true;
    z.l=max(z.l,old.a.l);
 }
 auto first=pair_at(cap(x,z)/2,big(x,z),t);
 auto high=pair_at(first.a,1,t),low=pair_at(first.b,1,t);
 auto H=herd?Pair{old.a,0,1}:pair_at(old.a,z,t),L=pair_at(old.b,z,t);
 // Probability and magnitude on the unique unanimous path.
 if((first.p*high.p).h>(old.p*H.p).l)return false;
 if(high.a.l<=H.a.h)return false;
 // At the largest new support point both positive-part expectations vanish.
 for(auto k:{R(0),high.b,low.a,low.b}){
    if(k.l>=H.a.h)continue;
    auto lo=[&](Pair s){return mixlo(s.p,max<I>(0,s.a.l-k.h),max<I>(0,s.b.l-k.h));};
    auto hi=[&](Pair s){return mixhi(s.p,max<I>(0,s.a.h-k.l),max<I>(0,s.b.h-k.l));};
    if(mixlo(first.p,lo(high),lo(low))<=mixhi(old.p,hi(H),hi(L)))return false;
 }
 return true;
}
void cover(Vol b,bool herd,int depth=0){
 if(rotation(b,herd)){++leaves;deep=max<I>(deep,depth);return;}
 if(++nodes>2000000||depth>=63){
   printf("[FAIL] rotation near depth%d count%lld",depth,nodes);
   for(auto r:b)printf(" %.7g..%.7g",double(r.l)/S,double(r.h)/S);
   puts("");std::exit(1);
 }
 int W[]={3,6,2},j=0;
 for(int i=1;i<3;i++)if((b[i].h-b[i].l)*W[i]>(b[j].h-b[j].l)*W[j])j=i;
 I m=(b[j].h+b[j].l)/2;check(m>b[j].l);
 Vol c=b;b[j].h=m;c[j].l=m;
 cover(b,herd,depth+1);cover(c,herd,depth+1);
}
int main(){
 for(bool herd:{true,false}){
    leaves=nodes=deep=0;
    cover({R(0,S),R(S/4,herd?3*S/4:up(70*S,100)),R(0,S)},herd);
    printf("[PASS] rotation herd%d %lld depth%lld\n",int(herd),leaves,deep);
 }
}

