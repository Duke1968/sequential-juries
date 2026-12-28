#define V3ACB_PROBE
#include "acb.cpp"
#include <iostream>
int main(){
 using lab::Id;
 int m,g;
 while(std::cin>>m>>g){
   lab::mode=m;B b;
   for(auto &v:b)std::cin>>v.l>>v.h;
   auto emit=[](R v){std::cout<<v.l<<" "<<v.h<<" ";};
   int i=m==0?2:0,j=m==1?2:m==2?1:0,k=m==2?2:1;
   auto v=lab::old(b);
   B z={v.d[0],v.d[1],v.d[3],v.d[4],v.d[5],v.de,v.t};
   emit(v.g);emit(z[g]);
   for(Id id:{Id{i,j,k,4,5,3},Id{4,j,k,i,5,3},Id{4,i,k,j,5,3}}){
     auto d=lab::rival(b,id);
     B u;
     u[id[0]]=d.d[0];u[id[1]]=d.d[1];u[id[2]]=d.d[2];u[id[3]]=d.d[4];u[id[4]]=d.d[5];u[id[5]]=d.de;u[6]=d.t;
     emit(d.g);emit(u[g]);
   }
   B cp=b;cp[3]=0;
   emit(lab::old(cp).g);
   std::cout<<lab::masses(b)<<" "<<lab::test(b)<<"\n";
 }
}
