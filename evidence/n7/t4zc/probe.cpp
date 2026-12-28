#define T4ZC_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 int j;
 while(std::cin>>j){
   A o;
   for(auto &v:o)std::cin>>v.l>>v.h;
   auto [x,y,z,c,d,t]=o;
   A a{x,y,z,1,c,d},b{y,z,c,1,x,d},alt{x,z,c,1,y,d};
   int perm[]={0,1,2,4,5,3},ry[]={4,0,1,2,5,3},rx[]={0,4,1,2,5,3};
   R u=Tree{a,t,true}.go().grad[perm[j]];
   R v=Tree{b,t,false}.go().grad[ry[j]];
   R w=Tree{alt,t,false}.go().grad[rx[j]];
   R q=half(x),p=prob(q,y,t);
   std::cin>>swap_test::rel.l>>swap_test::rel.h;
   I f=swap_test::conditional({plusK(q,y,t),z,c,d,0,t},1);
   I g=swap_test::conditional({km(q,y,t),z,c,d,0,t},0);
   I r=f>g?p.l:p.h,sec=floorq(r*f+(S-r)*g,S);
   t4zc_bonus::enable=true;
   bool win=bound(o);
   std::cout<<u.l<<" "<<u.h<<" "<<v.l<<" "<<v.h<<" "<<w.l<<" "<<w.h
            <<" "<<sec<<" "<<win<<" "<<upper(a,t)<<" "<<lower(b,t)<<" "<<lower(alt,t)
            <<" "<<t4zc_bonus::more7(a,b,t)<<" "<<t4zc_bonus::more7(a,alt,t)<<"\n";
 }
}
