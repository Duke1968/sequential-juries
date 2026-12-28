#define SECONDHIGH7_PROBE
#include "verify.cpp"
int main(){
 constexpr I D0=4096;
 static_assert(S%D0==0,"dyadic inputs");
 I w;
 while(std::scanf("%lld",&w)==1){
    high::C6 B;
    for(auto &v:B){
      I r;check(std::scanf("%lld",&r)==1);
      v=pt(r*(S/D0));
    }
    R b=B[3],d=B[4],t=B[5],a=pt(w*(S/D0)),theta=t*d*d;
    check((theta*a*a).h<=2*S/3);
    std::printf("%lld %lld %lld %lld %lld\n",S,high::score(B).l,
      vs::F(a,b,theta,-1).l,vs::F(a,b,theta,1).l,vs::T(a,b,theta,b).l);
 }
}
