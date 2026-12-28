#define Q1FOUR_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 using q1::Id;using uw::Arr;
 int j;I step;
 while(std::cin>>q1::mode>>j>>step){
  Arr a;I x;
  for(R&v:a){std::cin>>x;v=pt(x);}
  Id id;for(int&i:id)std::cin>>i;
  R old=q1::value(a,q1::base),next=q1::value(a,id);
  if(!q1::mode){old=old+1;next=next+1;}
  bool good=q1::rises(a);
  a[j].h+=step;
  auto O=q1::eval(a,q1::base),N=q1::eval(a,id);
  R grad=j==6?N.de-O.de:N.d[j]-O.d[j];
  std::cout<<old.l<<' '<<old.h<<' '<<next.l<<' '<<next.h<<' '<<grad.l<<' '<<grad.h<<' '<<good<<'\n';
 }
}
