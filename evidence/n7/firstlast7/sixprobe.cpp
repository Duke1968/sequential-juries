#include "common.hpp"
#include "six.hpp"
namespace firstlast{
I sell(Arr b){
 auto [x,y,z,t,c,d,e]=b;
 auto conv=[](R r){return secant::R(r.l,r.h);};
 return secant::q3up::P2{{conv(x),conv(y),conv(z),conv(c),conv(d),conv(t)}}.run().l;
}


}
int main(){
 int n;
 while(std::scanf("%d",&n)==1){
  firstlast::Arr p;
  for(int i=0;i<6;i++){
   I l,h;check(std::scanf("%lld%lld",&l,&h)==2);p[i]=R(l,h);
  }
  p[6]=R(0,S);
  printf("%d %lld\n",n,firstlast::sell(p));
 }
}
