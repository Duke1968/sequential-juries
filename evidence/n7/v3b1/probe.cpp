#define BCA1_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 using namespace midfour;
 B b;int k;
 while(std::cin>>k){
   for(auto&v:b)std::cin>>v.l>>v.h;
   G o=old(b);
   B grad={o.d[0],o.d[1],o.d[3],o.d[4],o.d[5],o.de,o.t};
   std::cout<<o.g.l<<' '<<o.g.h<<' '<<grad[k].l<<' '<<grad[k].h;
   for(Id id:{Id{4,0,1,2,3,5},Id{0,2,1,4,3,5},Id{4,2,1,0,3,5}}){
      G r=rival(b,id);
      B h;
      h[id[0]]=r.d[0];h[id[1]]=r.d[1];h[id[2]]=r.d[2];
      h[id[3]]=r.d[4];h[id[4]]=r.d[5];h[id[5]]=r.de;h[6]=r.t;
      std::cout<<' '<<r.g.l<<' '<<r.g.h<<' '<<h[k].l<<' '<<h[k].h;
   }
   std::cout<<' '<<sorting(b)<<' '<<test(b)<<' '<<swap24(b)<<'\n';
 }
}
