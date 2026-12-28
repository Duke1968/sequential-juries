#pragma once
#define U7XY_PROBE
#include "../u7xy/verify.cpp"
namespace qopen{
using uw::Engine;using uw::G;using uw::hull7;
// As in v3third/acb.cpp, with full continuation after a copied fourth.
// Votes two and three must be active. The fourth ability can vary.
struct Old{
 A a; R t,e;
 G get(R u,int k,int m){
   if(k==3){
     R w=a[3];G h{};
     if(u.h>=w.l){
        R p=pos(u-w)/w;
        h.g=0-p*pos(u-w);h.v=0-2*p;h.d[3]=p*(2+p);
        G post=Engine{a,t,e}.get(R(max(u.l,w.l),u.h),k+1,1+m);
        post.g=post.g+h.g;post.v=post.v+h.v;post.d[3]=h.d[3];h=post;
        if(u.l>=w.h)return h;
     }
     A box=a;box[3].l=max(w.l,u.l);R v=u;v.h=min(u.h,w.h);
     auto o=Engine{box,t,e}.get(v,k,m);
     return u.h>=w.l?hull7(o,h):o;
   }
   G o{};R h=a[k];
   R v=u;
   R p=prob(v,h,t),q=1-p,plus=plusK(v,h,t),minus=km(v,h,t);
   G x=get(plus,k+1,1+m),y=get(minus,k+1,1-m);
   R diff=x.g-y.g;
   o.de=mix(p,x.de,y.de);o.g=mix(p,x.g,y.g);o.t=mix(p,x.t,y.t);
   for(int i=k+1;i<6;i++)o.d[i]=mix(p,x.d[i],y.d[i]);
   o.v=diff*(2+t*(h*h-3*v*v))/(4*h);
   o.d[k]=diff*v*(t*(v*v+h*h)-2)/(4*h*h);
   o.t=o.t+diff*v*(h*h-v*v)/(4*h);
   for(int i:{1,-1}){
     R r=i>0?plus:minus;
     R m0=(i>0?p*x.v:q*y.v)/den(i*v,h,t);
     o.v=o.v+i*m0*(1-r*t*(h-2*i*v));
     o.d[k]=o.d[k]+m0*(1-r*t*i*v);
     o.t=o.t-m0*r*i*v*(h-i*v);
   }

   R V=v*v,T=t*V,H=pos(h*h-V);
   R r=lo(1,t*H/(1-T)),D=4-r*T;
   R W=a[3],J=H*(1-T)/D/W;
   o.g=o.g+J;o.d[3]=o.d[3]-J/W;
   o.d[k]=o.d[k]+8*h*(1-T)/(D*D)/W;
   o.v=o.v+2*v*(1-T)*(r*(r-T)/(D*D)-(1+r)/D)/W;
   o.t=o.t-2*H*V*(2-r)/(D*D)/W;
   return o;
 }
 G go(){
   G o=get(half(a[0]),1,1);
   R w=a[3],X=a[0]*a[0]/4;
   o.g=o.g+(w-1)+X/w;
   o.d[0]=half(o.v+a[0]/w);o.d[3]=o.d[3]+1-X/(w*w);return o;
 }
};

}
