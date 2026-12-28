#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
namespace positive {
#define N7_EARLY_TWO_HELPERS_ONLY
#include "../early_two/verify.cpp"
#undef N7_EARLY_TWO_HELPERS_ONLY
}
#define N7_THIRD_CLOSE_HELPERS_ONLY
#define N7_TIGHT_SCALE
#include "../third_close/verify.cpp"
static_assert(S==positive::S);
#include <ctime>
int main(int argc,char**argv){
 if(argc>2||(argc==2&&(argv[1][0]<'0'||argv[1][0]>'6'||argv[1][1])))return 1;
 const int X[]={0,0,1,1,2,2,2},Y[]={1,2,0,2,0,1,3};
 for(int k=0;k<7;k++)if(argc==1||atoi(argv[1])==k){
   const int pieces=(k==0||k==2||k==4)?8:1;
   for(int t0=0;t0<pieces;t0++){
    int i=X[k],j=Y[k];leaves=nodes=deepest=0;
    Box a={0,0,0,0,0,0,3*S/2,0},b={S,S,S,S,S,S,13*S/8,29*S/64};
    a[i]=S;a[j]=7*S/8;
    for(int r=0;r<j;r++)if(r!=i)b[r]=7*S/8;
    a[7]=t0*29*S/(64*pieces);b[7]=(t0+1)*29*S/(64*pieces);
    visit(a,b);
    printf("[PASS] sector%d.%d visits%lld leaves%lld depth%lld cpu%.1f\n",k,t0,nodes,leaves,deepest,double(clock())/CLOCKS_PER_SEC);fflush(stdout);
   }
 }
}
