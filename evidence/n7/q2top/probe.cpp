#define Q2TOP_PROBE
#ifdef CHECK_LOW
#include "low.cpp"
#else
#include "high.cpp"
#endif
int main(){
 constexpr I U=4096;
 static_assert(S%U==0,"dyadic scale");
 int m,k;I inc;
 while(std::scanf("%d %d %lld",&m,&k,&inc)==3){
    std::array<R,6> b;
    for(auto &v:b){
       I r;check(std::scanf("%lld",&r)==1);
       v=R(r*(S/U),r*(S/U));
    }
#ifdef CHECK_LOW
    auto F=tp::value(b,m,false),O=tp::value(b,m,true);
    b[k].h+=inc*(S/U);
    auto G=tp::value(b,m,false),P=tp::value(b,m,true);
    A d={G.v-P.v,G.d[2]-P.d[3],G.d[4]-P.d[4],G.d[5]-P.d[5],G.de-P.de,G.t-P.t};
    R val=F.g-O.g;
    std::printf("%lld %lld %lld %lld %lld\n",S,val.l,val.h,d[k].l,d[k].h);
#else
    I q=tp::score({b[0],b[1],b[2],b[3],b[5]},m);
    std::printf("%lld %lld\n",S,q);
#endif
 }
}
