#define V3PROMOTE_PROBE
#include "../v3promote/verify.cpp"
namespace q3up{
using tight::T;
using tight::prod;
using tight::meet;
R sq(R a){return a*a;}
R alph(R h,R t){
 R u=t*h*h;
 return (12-u*(4-u))/16;
}
R slope(R v,R h,R t){
 R b=t*v*v;
 R r=t*pos(h*h-v*v)/(1-b),d=4-r*b;
 return hi(alph(h,t),1+(1-b)*(r*(r-b)/(d*d)-(1+r)/d));
}
// T stores old and new values and (new - old)/(d - x).
struct Proof{
 R x,y,z,c,d,t,D;
 T move(T v,int i,R h){
   R a=i*v.a,b=i*v.b;
   R p=i>0?plusK(v.a,h,t):km(v.a,h,t),q=i>0?plusK(v.b,h,t):km(v.b,h,t);
   R rise=i*v.s*(2-t*(h*h-h*(a+b)-a*b))/(den(a,h,t)*den(b,h,t));
   if(D.l>0)rise=meet(rise,(q-p)/D);
   return {p,q,rise};
 }
 T vote(T v,int i,R h){
   R p=prob(v.a,h,t),q=prob(v.b,h,t);
   R rise=v.s*(2+t*(h*h-v.a*v.a-v.a*v.b-v.b*v.b))/(4*h);
   if(D.l>0)rise=meet(rise,(q-p)/D);
   return i>0?T{p,q,rise}:T{1-p,1-q,0-rise};
 }
 R weighted(T p,R a,R b,R g){
   return hi(p.s*a+p.b*g,p.s*b+p.a*g);
 }
 // Ballots six and seven, including possible copying by the new sixth.
 R end(T p,T v,int i){
  if(v.a.l>=d.h)return 0;
  bool maybe=v.a.h>=d.l;
  R V=lo(v.a,d),W=lo(v.b,x),du=v.s;
  R rise=v.b.h>x.l?hull(du,-1):du;
  if(D.l>0)rise=meet(rise,(W-V)/D);
  R U=frac(d,V),u=frac(x,W);
  R val=weighted(p,gain(d,V),gain(x,W),U*u-(1+rise)*(U+u));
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
  R b=frac(d,k);
  R loss=pos((pos(0-mass.s)*d*b+2*mass.b*dk)*b);
  if(D.l>0)loss=lo(loss,mass.a*gain(d,k)/D);
  val=val-loss;
  if(maybe)val=lo(val,0);
  return val;
 }
 // Propagate through the fifth vote. Its own gain is included in the lead.
 R fifth(T p,T h,int m){
   if(h.a.l>=c.h)return 0;
   bool maybe=h.a.h>=c.l;
   R V=lo(h.a,c),W=lo(h.b,c);
   R rise=h.b.h>c.l?hull(h.s,0):h.s;
   if(D.l>0)rise=meet(rise,(W-V)/D);
   R val=0;
   T a{V,W,rise};
   for(int i:{1,-1}){
     if(i*m==2)continue;
     T v=move(a,i,c);
     if(v.a.l>=d.h)continue;
     T r=prod(p,vote(a,i,c));
     val=val+end(r,v,-(1+i*m));
   }
   return maybe?lo(0,val):val;
 }
 // Derivative of the even convex residual in the hypothetical score.
 R tangent(R v){
   R K=plusK(v,z,t),J=km(v,z,t),p=prob(v,z,t),dk=(1-K*t*(z-2*v))/den(v,z,t);
   R M=slope(v,z,t),m=alph(1,t);
   R t1=hi(9*t*v*v/32,pos(M-alph(z,t)));
   R t2=hi(9*t*J*J/32,pos(slope(J,1,t)-m));
   R t3=hi(9*t*pos(K*K-J*J)/32,pos(slope(K,1,t)-slope(J,1,t)));
   return 2*(m*v*t1+M*v*t2+p*K*dk*t3);
 }
 // Subtract an upper bound for the omitted or clipped fifth gain.
 R penalty(T p,T h,bool stopped){
   R v=h.a-c,w=h.b-c;
   if(!stopped)v=pos(v),w=pos(w);
   R dh=h.s;
   if(!stopped&&(h.a.l<c.h||h.b.l<c.h))dh=hull(dh,0);
   R s=dh*(v+w)/c;
   return lo(p.s*sq(v)/c+p.b*s,p.s*sq(w)/c+p.a*s);
 }
 R run(){
   D=d-x;
   T a{half(x),half(d),pt(S/2)};
   T u=move(a,1,y),v=move(a,-1,y),q=vote(a,1,y);
   R L=(x+d)/(8*y),W=q.b*u.s;
   R lead=alph(1,t)*alph(z,t)*slope(a.a,y,t)*(x+d)/4;
   R extra=lo(L,W)*tangent(u.a)+pos(L-W)*tangent(v.a);
   R total=(lead+extra)/c;
   for(int i:{1,-1}){
    T p=i>0?q:vote(a,-1,y),b=i>0?u:v;
    for(int j:{1,-1}){
     T r=move(b,j,z),m3=prod(p,vote(b,j,z));
     for(int k:{1,-1}){
       int margin=1+k*(1+j*(1+i));T h=move(r,k,1);
       T p4=prod(m3,vote(r,k,1));
       if(k>0)total=total-penalty(p4,h,margin==4);
       if(margin==4||h.a.l>=c.h)continue;
       total=total+fifth(p4,h,margin);
     }
    }
   }
   return total;
 }
};
}
