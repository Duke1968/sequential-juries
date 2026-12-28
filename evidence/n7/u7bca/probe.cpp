#define U7BCA_PROBE
#include "verify.cpp"
#include <iostream>

int main(){
  I rad;
  while(std::cin>>rad){
    Cube b;
    for(auto &v:b){
      I n;std::cin>>n;v={max(0LL,n-rad),min(S,n+1+rad)};
    }
    b[0]=cut(b[0],3*S/4,7*S/8);
    b[1]=cut(b[1],S/2,S);
    b[2]=cut(b[2],3*S/4,S);
    b[3]=cut(b[3],S/16,S);
    b[4]=cut(b[4],5*S/8,S);
    std::cout<<u7bca::Reversal{}.margin(b);
    for(R v:b)std::cout<<" "<<v.l<<" "<<v.h;
    std::cout<<"\n";
  }
}
