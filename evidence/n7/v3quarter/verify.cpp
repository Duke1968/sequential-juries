#define V3PROMOTE_PROBE
#include "../v3promote/verify.cpp"
int main(){
 vp::mode=1;
 for(int i:{0,1})for(int j:{4,7,6,5}){
    visits=centers=directs=exempts=highdepth=0;
    vp::go({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),R(8*S/13,S),R(0,S/4),R(0,S)});
    printf("[PASS] weak %d %d %lld visits %lld center %lld direct %lld secant %lld depth\n",i,j,visits,centers,directs,exempts,highdepth);
    fflush(stdout);
 }
}
