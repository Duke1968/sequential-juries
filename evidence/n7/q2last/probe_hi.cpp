#define Q2LAST_PROBE
#include "high.cpp"
#include <iostream>
int main(){
 using trial::Id;
 int k;
 while(std::cin>>k){
   B b;
   for(auto &v:b)std::cin>>v.l>>v.h;
   Id id;
   for(int &i:id)std::cin>>i;
   auto [x,y,w,c,d,e,t]=b;
   auto old=trial::old(b),fresh=trial::rival(b,id);
   B u={old.d[0],old.d[1],old.d[3],old.d[4],old.d[5],old.de,old.t},v;
   v[id[0]]=fresh.d[0];v[id[1]]=fresh.d[1];v[id[2]]=fresh.d[2];
   v[id[3]]=fresh.d[4];v[id[4]]=fresh.d[5];v[id[5]]=fresh.de;v[6]=fresh.t;
   w.h=S;
   auto g=lab::Old{{x,y,w,w,c,d},t,e}.go();
   for(R a:{old.g,fresh.g,u[k],v[k],g.d[3]-g.d[2]})std::cout<<a.l<<" "<<a.h<<" ";
   std::cout<<trial::test(b)<<"\n";
 }
}
