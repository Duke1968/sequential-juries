#define N7_EARLY_LOWER_HELPERS_ONLY
#include "verify.cpp"

int main(){
    // Case idx=0. One rank, all 720 continuations.
    refine({0,0,0,9*S/8,0,0,0},{S,S,S,up(6*S,5),up(64*S,81),S,S},0);
    std::printf("[PASS] strongest first from 9/8, %lld leaves depth %lld\n",leaves,deep);
    nodes=leaves=deep=0;
    refine({0,0,0,9*S/8,0,0,0},{S,S,S,up(6*S,5),up(64*S,81),S,S},1);
    std::printf("[PASS] opening 56 from 9/8, %lld leaves depth %lld\n",leaves,deep);
}
