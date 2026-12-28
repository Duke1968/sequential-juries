#define U7YX_PROBE
#include "verify.cpp"
#include <iostream>
int main(int argc,char**){
 using namespace ex;
 bool high=argc==2;
 int m,i;
 while(std::cin>>m>>i){
    setup(m);
    Arr p;
    for(auto &w:p)std::cin>>w.l>>w.h;
    auto [x,y,z,t,c,d,e]=p;
    A a{x,y,z,1,c,d};
    G old=ex::Tree{a,t,a[5-bca]}.go();
    old.d[5-bca]=old.d[5-bca]+old.de;
    auto emit=[](R v){std::cout<<v.l<<" "<<v.h<<" ";};
    emit(old.g);emit(old.d[i]);std::cout<<int(flip(p))<<" ";
    Ind rot{1,m&2?2:0,m&2?0:2,3,4+bca,5-bca};
    Ind sorted{order[0],order[1],order[2],3,1,5-bca};
    if(high)std::swap(sorted[4],sorted[5]);
    for(auto id:{rot,sorted}){
       A b=place(a,id);
       G g=ex::Tree{b,t,0}.go();
       int j=0;while(id[j]!=i)j++;
       emit(g.g);emit(g.d[j]);
       bool allowed=(x.l+x.h)/2<=2*((y.l+y.h)/2);
       std::cout<<int(uw::direct(a,b,e,t))<<" "<<int(allowed&&centeredTest(a,t,id))<<" ";
    }
    std::cout<<"\n";
 }
}
