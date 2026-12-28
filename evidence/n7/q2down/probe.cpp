#define Q2DOWN_PROBE
#include "verify.cpp"

int main(){
 static_assert(S==(1LL<<26)&&secant::S==S);
 int j;
 while(std::scanf("%d",&j)==1){
  check(j>=0&&j<8);
  A a;
  for(auto &r:a){
    I l,h;
    check(std::scanf("%lld%lld",&l,&h)==2);
    r=R(l,h);
  }
  for(int i=0;i<4;i++)q2p::hi4[0][i]=weak_down::ranks[j][i];
  q2p::mode=0;q2p::dim=0;
  std::printf("%lld %d\n",weak_down::rate(a),int(q2p::accept(a)));
 }
}
