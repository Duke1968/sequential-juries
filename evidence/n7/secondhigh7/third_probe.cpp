#define SECONDHIGH7_PROBE
#include "third.cpp"
int main(){
 constexpr I D0=4096;
 static_assert(S%D0==0,"dyadic inputs");
 I x;
 while(std::scanf("%lld",&x)==1){
    third::C6 B;
    B[0]=pt(x*(S/D0));
    for(int j=1;j<6;j++){
      I r;check(std::scanf("%lld",&r)==1);
      B[j]=pt(r*(S/D0));
    }
    std::printf("%lld %lld\n",S,third::score(B).l);
 }
}
