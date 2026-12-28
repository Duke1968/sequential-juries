#include "exchange.hpp"
#include <iostream>
int main(){
 I x,y,z,c,d,r,t;
 while(std::cin>>x>>y>>z>>c>>d>>r>>t){
   if(x<S/4){std::cout<<0<<'\n';continue;}
   auto p=q3up::Proof{pt(x),pt(y),pt(z),pt(c),pt(d),pt(t)};
   std::cout<<p.run().l<<'\n';
 }
}
