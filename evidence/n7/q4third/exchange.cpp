#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"

int main(){
  const R low(0,S/2), high(S/2,S);
  for(int k:{0,1}){
    R w(k ? 7*S/8 : 13*S/16,S), c=k ? low : high, d(k ? S/2 : 0,5*S/8);
    for(int m:{0,2}){
      visits=maxdepth=0;
      walk({R(0,m ? 3*S/8 : S/4),w,R(0,S),c,d,R(0,5*S/8)},m);
      printf("[PASS] exchange case %d lead %d visits %lld depth %lld\n",k,m,visits,maxdepth);
    }
  }
}
