#define MID_TAIL
#include "direct.cpp"
int main(){
 R p(0,8*S/13),q(8*S/13,up(2*S,3)),v(0,up(8*S,13)),u(0,S);
 for(int l:{0,1}){
   test({l?p:q,l?q:R(0,q.h),v,v,v,u});
   printf("[PASS] intermediate tail %d nodes %lld depth %lld\n",l,nodes,deep);
   fflush(stdout);
   nodes=deep=0;
 }
}
