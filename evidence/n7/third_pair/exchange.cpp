#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"

int main(){
    const R h(0,5*S/8);
    for(int m:{0,2}){
        visits=maxdepth=0;
        walk({R(0,m?S/4:(S+5)/6),R(7*S/8,S),R(0,S),h,h,h},m);
        printf("[PASS] lead %d visits %lld depth %lld\n",m,visits,maxdepth);
    }
}
