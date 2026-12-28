namespace secant{
#include "../q3up/exchange.hpp"
namespace q3up{
struct P2:Proof {
 // Upper numerator A(e-k)_+^2+B(e-k)_+. Test all endpoints simultaneously.
 struct Leaf{I l,h,a,b;}; Leaf leaf[16]; int n{};
 I terminal_loss(){
  I out=0;
  auto eval=[&](I e){
    if(e<=0||e>x.h)return;
    I v=0;
    for(int j=0;j<n;j++){
     Leaf a=leaf[j];
     auto f=[&](I r){I q=max<I>(0,e-r); I m=a.b+up(a.a*q,S); return (m*q+((m>0)?e-1:0))/e;};
     v+=max(f(a.l),f(a.h));
    }
    out=max(out,v);
  };
  eval(x.h);for(int j=0;j<n;j++)eval(leaf[j].l),eval(leaf[j].h);
  return out;
 }
 R end(T p,T v,int i){
  if(v.a.l>=d.h)return 0;
  bool maybe=v.a.h>=d.l;
  R V=lo(v.a,d),W=lo(v.b,x),du=v.s;
  R rise=v.b.h>x.l?hull(du,-1):du;
  if(D.l>0)rise=meet(rise,(W-V)/D);
  R U=frac(d,V),u=frac(x,W);
  R val=weighted(p,gain(d,V),gain(x,W),hi(U*u-(1+rise)*(U+u), -1+(1-U)*(1-u)-rise*(U+u)));
  R P=prob(V,d,t),Q=prob(W,x,t);
  R dm=(V*(2-t*(V*V+x*d))/(x*d)+rise*(2+t*(x*x-V*V-V*W-W*W))/x)/4;
  if(D.l>0)dm=meet(dm,(Q-P)/D);
  T mass=prod(p,i>0?T{P,Q,dm}:T{1-P,1-Q,0-dm});
  R k=i>0?plusK(V,d,t):km(V,d,t);
  R j=i>0?plusK(W,x,t):km(W,x,t);
  R A=mean(k,j);
  R dk=(i*t*A*mean(V,W)-1+i*rise*(1-t*A*(mean(x,d)-i*(V+W))))/mean(den(i*V,d,t),den(i*W,x,t));
  if(D.l>0)dk=meet(dk,(j-k)/D);
  if(i>0&&v.b.h>x.l)dk=hi(dk,du);
  check(n<16);
  leaf[n++]={k.l,maybe?x.h:k.h,pos(0-mass.s).h,(2*mass.b*dk).h};
  if(maybe)val=lo(val,0);
  return val;
 }

 // Preserve the fifth clipping conventions of q2down/first.hpp.
 R fifth(T p,T h,int m){
   
   R V=lo(h.a,c),W=lo(h.b,c);
   R rise=min(h.a.l,h.b.l)>=c.h?R(0):max(h.b.h,h.a.h)>c.l?hull(h.s,0):h.s;
   if(D.l>0)rise=meet(rise,(W-V)/D);
   R val=0;
   T a{V,W,rise};
   for(int i:{1,-1}){
     if(i*m==2)continue;
     T v=move(a,i,c);
     if(i>0){
       R A=mean(v.a,v.b);
       R kv=(1-A*t*(c-(V+W)))/mean(den(V,c,t),den(W,c,t));
       if(min(h.a.l,h.b.l)>=c.h)v.s=h.s;
       else if(max(h.a.h,h.b.h)>c.l)v.s=h.s*hull(1,kv);
       v.a=hi(h.a,v.a);v.b=hi(h.b,v.b);
       if(D.l>0)v.s=meet(v.s,(v.b-v.a)/D);
     }
     if(v.a.l>=d.h)continue;
     T r=prod(p,vote(a,i,c));
     int sign=-(1+i*m);
     R term;
     if(x.l>=S/8)term=end(r,v,sign);
     if(D.l>0){
        // Preserve the two independent arithmetic guards in the original traversal.
        [[maybe_unused]] R k=sign>0?plusK(v.a,d,t):km(v.a,d,t);
        [[maybe_unused]] R mass=sign>0?prob(v.a,d,t):1-prob(v.a,d,t);
        R base=(0-r.a)*(gain(d,v.a))/D;
        term=x.l>=S/8?hi(term,base):base;
     }else check(x.l>=S/8);
     val=val+term;
   }
   return val;
 }
 R run(){
   D=d-x;
   check(x.l>=S/8||D.l>0);
   T a{half(x),half(d),pt(S/2)};
   T u=move(a,1,y),v=move(a,-1,y),q=vote(a,1,y);
   R L=(x+d)/(8*y),W=q.b*u.s;
   R lead=alph(1,t)*alph(z,t)*slope(a.a,y,t)*(x+d)/4;
   R extra=lo(L,W)*tangent(u.a)+pos(L-W)*tangent(v.a);
   R total=(lead+extra)/c;
   // Independent lower bound via the through-four moment.
   R simple=alph(z,t)*slope(a.a,y,t)*(x+d)/4;
   auto deriv=[&](R r){return 9*t*r*r*r/16;};
   simple=simple+lo(L,W)*deriv(u.a)+pos(L-W)*deriv(v.a);
   for(int i:{1,-1}){
    T p=i>0?q:vote(a,-1,y),b=i>0?u:v;
    for(int j:{1,-1}){
     T r=move(b,j,z),m3=prod(p,vote(b,j,z));
     for(int k:{1,-1}){
       int margin=1+k*(1+j*(1+i));T h=move(r,k,1);
       T p4=prod(m3,vote(r,k,1));
       if(k>0)total=total-penalty(p4,h,margin==4);
       if(margin==4)continue;
       R endscore=fifth(p4,h,margin);
       total=total+endscore;
       R V=lo(c,h.a),W=lo(c,h.b);
       R rate=min(h.a.l,h.b.l)>=c.h?R(0):max(h.a.h,h.b.h)>c.l?hull(0,h.s):h.s;
       if(D.l>0)rate=meet(rate,(W-V)/D);
       simple=simple+weighted(p4,gain(c,h.a),gain(c,h.b),(0-rate)*(frac(c,h.a)+frac(c,h.b)))+endscore;
     }
    }
   }
   return hi(total,simple)-pt(terminal_loss());
 }
};

}}

