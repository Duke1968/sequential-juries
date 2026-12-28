#define V3PROMOTE_PROBE
#include "../v3promote/verify.cpp"
int main(int argc,char**argv) {
 check(argc==4||argc==5);
 int i=atoi(argv[1]),j=atoi(argv[2]),k=atoi(argv[3]);
 check(i>=0&&i<=k&&j>=4&&j<=7&&k>=2&&k<=3);
 vp::mode=1;
 if(argc==5)vp::cap=atoll(argv[4]);
 vp::go({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),
         R(8*S/13,S),R(k*S/8,(k+1)*S/8),R(0,S)});
 printf("[PASS] %d %d %d %lld visits %lld center %lld direct %lld secant %lld depth\n",
        i,j,k,visits,centers,directs,exempts,highdepth);
}
