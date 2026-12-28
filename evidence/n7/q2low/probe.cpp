#define Q2LOW_PROBE
#include "verify.cpp"
#include <iostream>
int main(){
 using namespace trial;
 int k;
 while(std::cin>>k){
   trial::mode=k;
   B b;
   for(auto &v:b)std::cin>>v.l>>v.h;
 auto [x,y,w,c,d,e,t]=b;
 R q=half(x),s(min(y.l,w.l),min(y.h,w.h)),h(max(y.l,w.l),max(y.h,w.h));
 I base=lead(q,y,w,s,h,t);
 if(y.l>=w.h)base=max(base,insert(q,y,w,t));
 R U=mode==0?pt(c.h):c,V=mode==0?pt(d.h):d;
 I old=tail(q,y,1,w,U,V,pt(e.h),t,true);

 R D=mode?d:c,C=mode?c:d;
 I boost=mul(mul(mu(s,t),mu(h,t)),max<I>(0,dip(D.l)-upp(x.h)))/16;

   I fine=tail(q,s,h,1,pt(D.l),pt(C.l),pt(e.l),t,false);
   I prom=tail(half(D),s,h,1,C,x,e,t,false);
   R seq[]={y,1,w,U,V,pt(e.h)};
   I u[]={y.h,S,w.h,c.h,d.h,e.h};
   I val=up(x.h,4)+future(x.h/2,t.l,u,6)-loss(half(x),1,0,seq,t);
   std::cout<<base<<" "<<old<<" "<<boost<<" "<<fine<<" "<<prom<<" "<<val<<" "<<trial::test(b)<<"\n";
 }
}
