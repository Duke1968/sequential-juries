#define U3_EDGE_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 I x,y,w,c,d,e,t,pad;
 while(std::cin>>x>>y>>w>>c>>d>>e>>t>>pad){
   auto box=[&](I v,I l,I h){return R(max(v-pad,l),min(v+pad,h));};
   R b=box(y,S/2,S),a=box(w,7*S/8,S),g=box(d,0,S/2),r=box(e,0,S/2);
   R tau=box(t,0,S),u=box(x,63*S/128,S/2),v=box(c,S/2,65*S/128);
   R tube=hull(u,v);
   I f=swp::Tail{b,a,tube,g,r,tau}.test(tube);
   I m=swp::middle(u,b,a,v,g,r,tau);
   std::cout<<f<<" "<<m<<"\n";
 }
}
