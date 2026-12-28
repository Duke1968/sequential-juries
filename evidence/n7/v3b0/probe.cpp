#define V3B0_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 using lab::Id;
 int k;
 while(std::cin>>k){
   if(k<0){
     R w,b,t,e;
     for(auto p:{&w,&b,&t,&e})std::cin>>p->l>>p->h;
     std::cout<<vs::T(w,b,t,e).l<<"\n";
     continue;
   }
   B b;
   for(auto &v:b)std::cin>>v.l>>v.h;
   auto emit=[](R v){std::cout<<v.l<<" "<<v.h<<" ";};
   auto pair=[&](int first,int fourth){
     auto g=trial::old(B{b[first],b[1],b[fourth],b[3],b[4],b[5],b[6]});
     B z={g.d[0],g.d[1],g.d[3],g.d[4],g.d[5],g.de,g.t};
     if(first)std::swap(z[0],z[2]);
     emit(g.g);emit(z[k]);
   };
   pair(0,2);pair(2,0);
   for(Id id:{Id{2,0,1,4,3,5},Id{4,0,1,2,3,5},Id{4,2,1,0,3,5}}){
     auto d=trial::rival(b,id);
     B u;
     u[id[0]]=d.d[0];u[id[1]]=d.d[1];u[id[2]]=d.d[2];u[id[3]]=d.d[4];u[id[4]]=d.d[5];u[id[5]]=d.de;u[6]=d.t;
     emit(d.g);emit(u[k]);
   }
   B a=b;bool kept=trial::trim(a);
   std::cout<<trial::sorting(b)<<" "<<kept<<" "<<(kept&&trial::test(a))<<"\n";
 }
}
