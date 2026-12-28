// Audit supplement. Compile only against the isolated archived hierarchy.
#include <iostream>
#define SECONDHIGH7_PROBE
#include "n7/secondhigh7/third.cpp"

int main(){
    static_assert(S==(1LL<<26));
    I a,b,c,d,e,f;
    while(std::cin>>a>>b>>c>>d>>e>>f){
        R r{a,b}, h{c,d}, t{e,f};
        check(a>=0 && b<=S && c>=S/2 && d<=S && c<S && f<=S);
        // Each call is also checked on boxes crossing the copy threshold.
        R ahead=(t*r*r).h<7*S/8 ? vs::F(r,h,t,-1) : R(0);
        R behind=vs::F(r,h,t,1);
        if(a<d && (t*r*r).h>2*S/3)return 3;
        R tied=vs::T(r,h,t,h);
        std::cout<<ahead.l<<" "<<behind.l<<" "<<tied.l<<"\n";
    }
    return std::cin.eof()?0:2;
}
