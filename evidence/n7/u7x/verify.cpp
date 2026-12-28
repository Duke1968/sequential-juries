#define N7_TOP_COMPONENTS_ONLY
#include "../seven_twohigh/top.cpp"

int main(){
 using namespace lowfour;
 const R lo(0,S/2),hi(S/2,S),u(0,S);
 const R med(S/2,up(8*S,13)),top(8*S/13,S);
 const B panels[]={
    {top,lo,lo,hi,hi,u,u},
    {med,lo,lo,top,hi,u,u},
    {med,lo,lo,med,top,u,u},
    {top,lo,lo,lo,hi,hi,u},
    {med,lo,lo,lo,top,hi,u}
 };
 int i=0;
 for(bool swap:{false,true})for(auto p:panels){
    if(swap)std::swap(p[0],p[1]);
    band_visits=resolved=lowfour::depth=0;
    walk<false>(p);
    printf("[PASS] u7x panel %d visits %lld leaves %lld depth %lld\n",
           ++i,band_visits,resolved,lowfour::depth);
    fflush(stdout);
 }
}
