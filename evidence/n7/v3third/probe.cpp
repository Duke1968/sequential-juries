#define V3THIRD_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 I radius;
 while(std::cin>>radius){
    Cube b;
    for(auto&u:b){
       I n;std::cin>>n;
       u={max(0LL,n-radius),min(S,n+1+radius)};
    }
    for(int i:{0,1,2})b[i]=cut(b[i],S/2,S);
    for(int i:{3,4,5})b[i]=cut(b[i],0,S/2);
    check(v3third::cut_pair(b));
    std::cout<<v3third::FirstSwap{}.secant(b);
    for(R v:b)std::cout<<" "<<v.l<<" "<<v.h;
    std::cout<<"\n";
 }
}
