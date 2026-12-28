// Test harness only. Inputs are intervals containing exact rational points.
#define S4TWO_TEST
#include "verify.cpp"
#include <iostream>
int main(){
 Cube b; I radius;
 while(std::cin>>radius){
   for(R &v:b){
      I n;std::cin>>n;
      v=R(max(0LL,n-radius),min(S,n+1+radius));
   }
   b[1].l=max(b[1].l,S/2);
   b[0].h=min(b[0].h,S/2);
   b[4].h=min(b[4].h,S/2);
   b[5].h=min(b[5].h,b[4].h);
   b[4].l=max(b[4].l,b[5].l);
   int panel; std::cin>>panel;
   s4two::reverse_panel=panel;
   int lo=2+panel,hi=3-panel;
   b[hi].l=max(b[hi].l,b[lo].l);
   b[lo].h=min(b[lo].h,b[hi].h);
   I sec=max(s4two::Swap{}.diff(b),increasing::Swap{}.diff(b));
   int won=s4two::direct(b);
   std::cout<<sec<<" "<<won;
   for(R v:b)std::cout<<" "<<v.l<<" "<<v.h;
   std::cout<<"\n";
 }
}
