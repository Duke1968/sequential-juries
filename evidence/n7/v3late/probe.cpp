#define V3LATE_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 using namespace vs;
 I b,B,t,U,w,W;
 while(std::cin>>b>>B>>t>>U>>w>>W){
  R x(b,B),v(t,U),z(w,W);
  std::cout<<F(z,x,v,1).l<<' '<<F(z,x,v,-1).l<<' '<<T(z,x,v).l<<'\n';
 }
}
