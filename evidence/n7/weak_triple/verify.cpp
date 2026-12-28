#define N7_TOP_COMPONENTS_ONLY
#include "../seven_twohigh/top.cpp"

int main(){
 using namespace lowfour;
 const R weak(0,S/2),high(S/2,S),top(8*S/13,S),t(0,S);
 const B domains[]={
    {weak,weak,weak,top,high,weak,t},
    {weak,weak,weak,high,top,weak,t},
    {weak,weak,weak,weak,top,high,t},
    {weak,weak,weak,top,high,high,t},
    {weak,weak,weak,high,top,high,t}
 };
 int j=0;
 for(auto b:domains){
    band_visits=resolved=lowfour::depth=0;
    walk<false>(b);
    printf("[PASS] sector%d visits%lld depth%lld resolved%lld\n",j++,band_visits,lowfour::depth,resolved);
    fflush(stdout);
 }
}
