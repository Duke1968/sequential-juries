#define PROMOTE_7_TEST
#include "verify.cpp"
#include <iostream>

int main(){
 using namespace promote;
 P b;
 while(std::cin>>b[0].l){
   b[0].h=b[0].l;
   for(int j=1;j<7;++j){std::cin>>b[j].l;b[j].h=b[j].l;}
   auto [x,y,w,t,c,d,e]=b;
   R l=leading(x,y,w,t);
   R m=mag(y,t)*mag(w,t)/4;
   std::cout<<l.l<<" "<<m.l<<" "<<test(b);
   for(int k:{0,1,2,3}){
      G z=remain(b,k);
      std::cout<<" "<<z.g.l<<" "<<z.g.h;
   }
   P q=b;
   q[2].h=S;
   R v=l+remain(q,0).d[3]-remain(q,1).d[2];
   std::cout<<" "<<v.l<<"\n";
 }
 return 0;
}
