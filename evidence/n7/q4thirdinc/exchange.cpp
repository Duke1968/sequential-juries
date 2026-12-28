#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"

int main(){
  const R low(0,S/2);
  for(int m:{0,2}){
    visits=maxdepth=0;
    walk({R(0,m ? 7*S/16 : S/4),R(13*S/16,S),R(0,S),low,low,low},m);
    printf("[PASS] decreasing opening exchange lead %d visits %lld depth %lld\n",m,visits,maxdepth);
  }
}
