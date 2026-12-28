#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main before_main
#include "../late_close/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
int main(){
 pre=5;
 visit({0,0,0,0,dn(6*S,5)},{S,S,S,up(25*S,36),5*S/4});
 std::printf("[PASS] sixth C≥6/5, %lld visited, %lld accepted, depth %lld, min gap %lld\n",total,accepted,depth,-gap);
}
