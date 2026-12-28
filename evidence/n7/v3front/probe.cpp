#define V3FRONT_PROBE
#include "active.cpp"
#include <iostream>
int main(){
 Cube b;I radius;
 while(std::cin>>radius){
    for(auto& u:b){
       I n;std::cin>>n;
       u={max(0LL,n-radius),min(S,n+1+radius)};
    }
    std::cout<<front::Exchange{}.margin(b)<<"\n";
 }
}
