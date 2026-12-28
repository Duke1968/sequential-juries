#include "common.hpp"
int main(){
 int side,axis;
 using namespace firstlast;
 while(std::scanf("%d%d",&side,&axis)==2){
  check(axis>=0&&axis<7);
  Arr p;
  for(R &r:p){I l,h;check(std::scanf("%lld%lld",&l,&h)==2);r=R(l,h);}
  Id id;
  for(int &i:id)check(std::scanf("%d",&i)==1);
  q1::mode=side;
  auto v=eval(p,q1::base),u=eval(p,id);
  std::printf("%lld",rate(p,0));
  for(R r:{v.g+1,u.g+1,value(p,q1::base)+(1-side),value(p,id)+(1-side),
           axis==6?v.de:v.d[axis],axis==6?u.de:u.d[axis]}){
    std::printf(" %lld %lld",r.l,r.h);
  }
  std::puts("");
 }
}
