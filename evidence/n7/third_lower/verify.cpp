#define N7_THIRD_CLOSE_HELPERS_ONLY
#include "../third_close/verify.cpp"

int main(){
 constexpr I H=7*S/8;
 for(int i=0;i<3;i++){
   Box a={0,0,0,0,0,0,3*S/2,0},b={H,H,H,H,H,H,13*S/8,29*S/64};
   b[i]=a[i]=S;
   visit(a,b);std::printf("[PASS] through domain %d visits %lld leaves %lld depth %lld\n",i,nodes,leaves,deepest);std::fflush(stdout);
 }
}
