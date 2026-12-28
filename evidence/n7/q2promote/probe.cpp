// Rational-profile diagnostics only.
#define Q2PROMOTE_PROBE
#include "high.cpp"
#include <iostream>

int main(){
 int low,j;
 while(std::cin>>low>>j){
  A a,b;
  int perm[6];
  for(R&r:a)std::cin>>r.l>>r.h;
  R t=a[3];a[3]=1;
  int i=0,k=0;
  for(int&p:perm){
   std::cin>>p;
   b[i]=a[p];
   if(p==j)k=i;
   ++i;
  }
  R old,fresh,df;
  I correction=0;
  if(low){
   auto O=Tree{a,t,true}.go(),N=Tree{b,t,false}.go();
   old=O.score;fresh=N.score;df=N.grad[k]-O.grad[j];
   correction=t4zc_bonus::more7(a,b,t);
  }else{
   auto O=uw::Engine{a,t,pt(S/2)}.go(),N=uw::Engine{b,t,0}.go();
   old=O.g;fresh=N.g;df=N.d[k]-O.d[j];
  }
  std::cout<<old.l<<' '<<old.h<<' '<<fresh.l<<' '<<fresh.h<<' '
           <<df.l<<' '<<df.h<<' '<<correction<<'\n';
 }
}
