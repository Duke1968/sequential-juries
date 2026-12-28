#define N7_EARLY_LOWER_HELPERS_ONLY
#include "../early_lower/verify.cpp"
int main(){
    I total=0;
    for(int idx:{6,1,0,5,4,3,2}){
        nodes=leaves=deep=0;
        refine({0,0,0,6*S/5,0,0,0},{S,S,S,5*S/4,up(25*S,36),S,S},idx);
        std::printf("[PASS] early-six fifths idx%d %lld leaves depth %lld\n",idx,leaves,deep);std::fflush(stdout);
        total+=leaves;
    }
    std::printf("[PASS] C=6/5 to 5/4 total %lld leaves\n",total);
}
