#define V3PROMOTE_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 I X,Y,Z,H,W,L,T;
 while(std::cin>>X>>Y>>Z>>H>>W>>L>>T){
   R x=pt(X),y=pt(Y),z=pt(Z),h=pt(H),w=pt(W),t=pt(T);
   R q=half(x),p=prob(q,y,t);
   for(R r:{R(0,S),R((L*8/S)*(S/8),min(S,(L*8/S+1)*(S/8))),pt(L)}){
     tight::rel=r;
     I f=tight::conditional({plusK(q,y,t),z,h,w,0,t},1);
     I g=tight::conditional({km(q,y,t),z,h,w,0,t},0);
     I u=f>g?p.l:p.h;
     std::cout<<floorq(u*f+(S-u)*g,S)<<' ';
   }
   std::cout<<'\n';
 }
}
