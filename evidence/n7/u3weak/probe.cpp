#define U3HIGH_PROBE
#include "high.cpp"
#include <iostream>
int main(){
 int mode,j,high;
 while(std::cin>>high>>mode>>j){
   if(high)trio::init(mode);else uw::init(mode);
   uw::Arr p;
   for(auto &v:p)std::cin>>v.l>>v.h;
   check(high?trio::trim(p):uw::trim(p));
   auto [x,y,z,t,h,d,e]=p;
   A a{x,y,z,1,h,d},b=uw::reord(a);
   auto lead=uw::lead(a,b,t);
   auto old=uw::Engine{a,t,e}.go();
   int flag=high?(trio::direct(a,b,e,t)+4*trio::center(a,b,e,t,true))
                :(uw::direct(a,b,e,t)+2*uw::center(a,b,e,t,false)+4*uw::center(a,b,e,t,true));
   int i=0;if(j<6)while(uw::perm[i]!=j)i++;
   R end=e;
   if(high){end=b[5];b[5]=b[4];b[4]=e;}
   auto fresh=uw::Engine{b,t,end}.go();
   int slot=j==6?6:i;
   if(high&&slot>=4)slot=slot==6?4:slot+1;
   R gd=j==6?0:lead.g[j],f=j==6?old.de:old.d[j],g=slot==6?fresh.de:fresh.d[slot];
   for(R v:{lead.val,old.g,fresh.g,gd,f,g})std::cout<<v.l<<" "<<v.h<<" ";
   std::cout<<flag;
   for(auto v:p)std::cout<<" "<<v.l<<" "<<v.h;
   std::cout<<"\n";
 }
}
