#define Q3TOP_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 B b;
 while(std::cin>>b[0].l>>b[0].h){
   for(int i=1;i<7;i++)std::cin>>b[i].l>>b[i].h;
   auto [x,y,w,a,c,e,t]=b;
   R q=half(x),h=hull(y,w);
   auto f=trial::rate2(q,w,y,t),g=trial::dtail(q,h,h,a,c,e,t);
   std::cout<<f.l<<" "<<f.h<<" "<<g.l<<" "<<g.h<<" "<<trial::sharp(q,w,y,t).l<<" "<<trial::exchanged(b,4)<<"\n";
 }
}
