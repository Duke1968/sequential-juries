#include "moment.hpp"
#include <iostream>
int main(){
    long long x,z,a,b,u;
    while(std::cin>>x>>z>>a>>b>>u) std::cout<<opening_moment_lower(x,z,a,b,u)<<'\n';
}
