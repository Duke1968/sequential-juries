#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=1LL<<23;
void ensure(bool ok){if(!ok){std::puts("[FAIL] fifth derivative arithmetic");std::exit(1);}}
I dn(I a,I d){ensure(d>0);return a/d-(a%d<0);}
I up(I a,I d){return -dn(-a,d);}
struct R{
 I l,h;
 R():l(0),h(0){}
 R(int a):l(a*S),h(a*S){}
 R(I a,I b):l(a),h(b){ensure(a<=b);}
};
R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
R operator*(R a,R b){
 I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return {dn(min({x,y,z,w}),S),up(max({x,y,z,w}),S)};
}
R operator/(R a,R b){
 ensure(b.l>0);
 return {dn(a.l*S,a.l>=0?b.h:b.l),up(a.h*S,a.h>=0?b.l:b.h)};
}
R pos(R a){return {max<I>(0,a.l),max<I>(0,a.h)};}
R sq(R a){return a*a;}
R mix(R p,R a,R b){
 I l=a.l<b.l?p.h:p.l,h=a.h>b.h?p.h:p.l;
 return {dn(l*a.l+(S-l)*b.l,S),up(h*a.h+(S-h)*b.h,S)};
}
using Box=std::array<R,5>;
struct Tail{R g,d,e;};
R D(R v,R b,R t){return 2+t*v*(b-v);}
R P(R v,R b,R t){return (b+v)*D(v,b,t)/(4*b);}
R K(R v,R b,R t){return (b+v)/D(v,b,t);}
R J(R v,R b,R t){return pos(2+t*(v*v+2*b*v-b*b))/sq(D(v,b,t));}
Tail phi(R v,R C,R t,R e){
 R den=D(v,C,t),k=(C+v)/den;
 if(k.l>=e.h)return {};
 R f=pos(1-k/e),W=(C+v)*den;
 R g=pos(e-k)*f/4;
 return {W*g,(2+t*(C*C-3*v*v))*g-W*J(v,C,t)*f/2,W*pos(1-sq(k/e))/(8*e)};
}
Tail row(R v,R C,R t,R e,bool agreement){
 auto term=[&](R s,bool confirmation){
   auto A=(!agreement||!confirmation)?phi(s,C,t,e):Tail{};
   auto B=phi(0-s,C,t,e);
   return Tail{A.g+B.g,A.d-B.d,A.e+B.e};
 };
 R p=P(v,1,t);
 Tail A=term(K(v,1,t),true),B=term(K(0-v,1,t),false);
 R dp=(2+t*(1-3*v*v))/4;
 return {mix(p,A.g,B.g),dp*(A.g-B.g)+mix(p,A.d*J(v,1,t),(0-B.d)*J(0-v,1,t)),mix(p,A.e,B.e)};
}
I visits=0,deep=0,accepted=0;
void visit(Box b,int depth=0){
 ensure(++visits<=30000000 && depth<90);
 R &t=b[4];
 t.h=min(t.h,(1/sq(b[3])).h);
 if(t.l<=t.h){
  R u=b[0],y=b[1],e=b[2],C=b[3];
  R v=u*y,tt=t*y*y;
  R A=1-tt*u*u;
  R g=(12-4*t+t*t)*A/64;
  R p=(1+u)*(2+tt*u*(1-u))/4;
  R dp=(0-u)*(2-tt*(1+u*u))/(8*y*y);
  R r=y*(1+u)/(2+tt*u*(1-u));
  R s=y*(1-u)/(2-tt*u*(1+u));
  r.h=min(r.h,3*S/4);s.h=min(s.h,S/2);
  auto B=row(r,C,t,e,true),E=row(s,C,t,e,false);
  R L=g+dp*(B.g-E.g)+mix(p,A*B.d/(y*sq(D(v,y,t)))-B.e,A*E.d/(y*sq(D(0-v,y,t)))-E.e);
  if(L.l>0){++accepted;deep=max<I>(depth,deep);return;}
  int wt[]={6,4,6,3,6},j=0;
  for(int i=1;i<5;i++)if((b[i].h-b[i].l)*wt[i]>(b[j].h-b[j].l)*wt[j])j=i;
  I m=(b[j].l+b[j].h)/2;ensure(m>b[j].l);
  Box l=b;l[j].h=m;b[j].l=m;
  visit(l,depth+1);visit(b,depth+1);
 }
}
int main(){
 visit({R(0,S/2),R(15*S/32,S),R(15*S/32,S),R(13*S/8,2*S),R(0,up(64*S,169))});
 std::printf("[PASS] derivative %lld boxes, depth %lld\n",accepted,deep);
}
