#define U7XY_PROBE
#include "verify.cpp"
#include <iostream>

int main(int argc,char**){
 using namespace ex;
 bool high=argc==2;
 int m,i;
 while(std::cin>>m>>i){
    init(m);
    Arr p{};
    for(int j=0;j<6;j++)std::cin>>p[j].l>>p[j].h;
    auto [x,y,z,t,c,d,unused]=p;
    A a{x,y,z,1,c,d};
    R e=a[5-bca];
    G old=ex::Tree{a,t,e}.go();
    old.d[5-bca]=old.d[5-bca]+old.de;
    auto emit=[](R v){std::cout<<v.l<<" "<<v.h<<" ";};
    emit(old.g);emit(old.d[i]);
    Ind rot{2,int((m&2)!=0),int((m&2)==0),3,4+bca,5-bca};
    Ind sorted{order[0],order[1],order[2],3,2,5-bca};
    if(high)std::swap(sorted[4],sorted[5]);
    for(auto id:{rot,sorted}){
       A b=place(a,id);
       G g=ex::Tree{b,t,0}.go();
       int j=0;while(id[j]!=i)j++;
       emit(g.g);emit(g.d[j]);
       std::cout<<int(uw::direct(a,b,e,t))<<" "<<int(centeredTest(a,t,id))<<" ";
    }
    std::cout<<"\n";
 }
}
