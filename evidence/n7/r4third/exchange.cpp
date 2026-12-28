#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"

int main(){
 const R low(0,S/2),w(13*S/16,S),t(0,S);
 const R a[]={R(S/4,5*S/16),R(5*S/16,up(S,3)),R(7*S/16,up(11*S,24))};
 for(int i=0;i<3;i++){
   visits=maxdepth=0;
   walk({a[i],w,t,low,low,low},i==2?2:0);
   printf("[PASS] exchange extension %d visits %lld depth %lld\n",i,visits,maxdepth);
   fflush(stdout);
 }
}
