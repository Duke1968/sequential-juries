#define Q2SIXLOW_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 using trial::Id;
 int k,m,j;
 while(std::cin>>k>>m>>j){
   trial::mode=m;
   B b;
   for(auto &v:b)std::cin>>v.l>>v.h;
   Id id;
   for(int &i:id)std::cin>>i;
   Id org={0,1,2,3,4,5};
   auto out=[](R x){std::cout<<x.l<<" "<<x.h<<" ";};
   out(trial::pointscore(b,org,true));
   out(trial::pointscore(b,id,j));
   std::cout<<trial::direct(b)<<" ";
   if(b[3].l>=S/16){
      for(int h:{0,1}){
        auto g=trial::score(b,h?id:org,h?j:true);
        out(g.g);out(k==6?g.t:g.d[k]);
      }
   }
   std::cout<<"\n";
 }
}
