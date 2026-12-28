#pragma once
#include "algebra.hpp"
using Args=std::array<F,6>;
// Chosen tangent below g(q,k), Jensen's inequality above it.
inline F gain(const F& q,const F& k) {
    if((q-k).high()<=0 || q.high()<=0)return {};
    F f;
    Z a=0,b=0;
    for(int i=0;i<n;i++){a+=max(Z(0),q.l[i]);b+=max(Z(0),k.h[i]);}
    Z r=a>b?S-fit(W(b)*S/a):0;
    W u=W(r)*(2*S-r),v=W(2*r)*S;
    bool valid=smallest(q.h)>=0&&k.low()>=0;
    for(int i=0;i<n;i++){
       Z x=q.h[i],y=k.l[i],d=x-y;
       f.h[i]=!valid?-((-x)>>2):d<=0?0:fit(1+(W(d)*d-1)/(4*x));
       f.l[i]=fit((u*q.l[i]-v*k.h[i])>>(2*bits+2));
    }
    if(largest(f.l)<=0)f.l.fill(0);
    return f;
}
inline F mix(F p,F a,F b){
    auto f=b+p*(a-b); auto g=p*a+(1-p)*b;
    if(largest(g.h)<largest(f.h))f.h=g.h;
    if(smallest(g.l)>smallest(f.l))f.l=g.l;
    if(max(a.high(),b.high())<f.high()) f.h=either(a,b).h;
    if(min(a.low(),b.low())>f.low()) f.l=either(a,b).l;
    return f;
}
inline F base(F x,F y,F t){
    F X=sq(x),Y=sq(y);
    return (6*X+8*Y-t*X*(X+4*Y))*inv(sq(8-t*X)-4*sq(t)*X*Y)/2;
}

inline F capped(F k,F z){
    if(z.low()<=0)return F(0,S);
    if((z-k).low()>=0)return physical(k*inv(z));
    if((z-k).high()<=0)return F(1);
    return physical(1-pos(z-k)*inv(z));
}
