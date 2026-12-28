#define Q2LATE_PROBE
#include "direct.cpp"
#include <iostream>
int main(){
 int j,side;I q;
 while(std::cin>>side>>j>>q){
  use_q2late_side(side);
  A a;I x;for(R &r:a){std::cin>>x;r=pt(x);}
  R t=a[3];a[3]=1;
  auto old=uw::Engine{a,t,a[4]}.go();
  auto fresh=uw::Engine{vz::rival(a),t,0}.go();
  if(j==3)t.h+=q;else a[j].h+=q;
  auto O=uw::Engine{a,t,a[4]}.go();
  auto N=uw::Engine{vz::rival(a),t,0}.go();
  int k=0;while(vz::roles[vz::mode][k]!=j)++k;
  R g=N.d[k]-O.d[j]-(j==4?O.de:R(0));
  std::cout<<old.g.l<<' '<<old.g.h<<' '<<fresh.g.l<<' '<<fresh.g.h<<' '<<g.l<<' '<<g.h<<'\n';
 }
}
