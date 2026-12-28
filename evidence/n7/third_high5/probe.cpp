#include <iostream>
#if defined CHECK_LOW
#define LOW8_PROBE
#include "low.cpp"
int main(){
    using namespace lower_w;
    B b;
    while(std::cin>>b[0].l){
        for(int i=1;i<7;i++)std::cin>>b[i].l;
        for(auto& p:b)p.h=p.l;
        std::cout<<direct_tail(b)<<" "<<tcomp(b)<<"\n";
    }
}
#else
#define U8_HIGH_PROBE
#include "high.cpp"
int main(){
   using namespace edge;
   Arr b;int m;
   while(std::cin>>m){
      for(auto& p:b){std::cin>>p.l;p.h=p.l;}
      std::cout<<score(b,m)<<"\n";
   }
}
#endif
