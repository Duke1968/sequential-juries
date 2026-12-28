#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"

int main(){
 const R lo(0,S/2),hi(S/2,S),u(0,S),w(7*S/8,S);
 for(int j:{0,1}){
   R c=j?lo:hi,d(j?S/2:0,5*S/8);
   R a(0,j?up(5*S,12):7*S/16);
   visits=maxdepth=0;
   walk({a,w,u,c,d,j?u:d},2);
   printf("[PASS] agreement %d visits %lld depth %lld\n",j,visits,maxdepth);
 }
 return 0;
}
