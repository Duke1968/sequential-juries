// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] middle arithmetic");std::exit(1);}}
I down(I n,I d){check(d>0);return n/d-(n%d<0);}
I up(I n,I d){return -down(-n,d);}
struct R{
 I l,h;
 R(I v=0): l(v*S),h(v*S){}
 R(I a,I b):l(a),h(b){check(l<=h);}
};
R operator+(R a,R b){return R(a.l+b.l,a.h+b.h);}
R operator-(R a,R b){return R(a.l-b.h,a.h-b.l);}
R operator*(R a,R b){
 if(a.l>=0&&b.l>=0)return R(a.l*b.l/S,(a.h*b.h+S-1)/S);
 I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return R(down(min(min(x,y),min(z,w)),S),up(max(max(x,y),max(z,w)),S));
}
R operator/(R a,R b){check(b.l>0);
 return R(down(a.l*S,a.l<0?b.l:b.h),up(a.h*S,a.h<0?b.h:b.l));}
R plus(R a){return R(max<I>(0,a.l),max<I>(0,a.h));}
R sq(R a){return a*a;}
R big(R a,R b){return R(max(a.l,b.l),max(a.h,b.h));}
R rational(int n,int d){return R(n)/d;}

R cap(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
R cut(R a,I l,I h){return R(max(a.l,l),min(a.h,h));}
R D(R v,R w,R t){ return 2+t*v*(w-v); }
R K(R v,R w,R t){return (w+v)/D(v,w,t);}
R P(R v,R w,R t){return (w+v)*D(v,w,t)/(4*w);}
R grow(R v,R u,R w,R t){return 2*(1-t*sq(v))/(D(v,u,t)*D(v,w,t));}
R slope(R v,R u,R w,R t){return (2-t*(w*w-w*(v+u)-v*u))/(D(v,w,t)*D(u,w,t));}
struct Path{R a,b,s,p,q,d;};
R hinge(Path p,R u,R C,R t){
 R a=p.a,b=p.b;
 R old=(C-a)*(u*D(0-a,C,t)-(C-a));
 R slope=2*C-a-b-u*(2+t*(C*C-a*a-a*b-b*b));
 return p.d*old-p.q*p.s*slope;
}
R trail(Path p,R C,R t,R i,R j,R c){
 R a=p.a,b=p.b;
 R L=p.p*(C-a)*D(0-a,C,t),N=p.q*(C-b)*D(0-b,C,t);
 R dif=p.d*(C-a)*D(0-a,C,t)+p.q*p.s*(2+t*(C*C-a*a-a*b-b*b));
 R dk=plus(slope(0-a,0-b,C,t))*p.s;
 R gap=plus(c-i);
 R cost=(dif*gap*gap-N*dk*(gap+plus(c-j)))/(4*c);
 R q=P(j,c,t);
 R dif2=dif*P(i,c,t)+N*dk*(2+t*(c*c-i*i-i*j-j*j))/(4*c);
 R g=plus(1-K(i,c,t));
 R loss=dif2*g-N*q*dk*slope(i,j,c,t)*rational(3,2);
 return plus(cost+plus(loss)*g*(1+(1+K(i,c,t))*sq(1+t)/8)/4);
}

Path path(R v,R w,R y,R T,bool opp){
 R r=K(v,1,T),u=K(v,w,T),g=grow(v,1,w,T);
 R p=P(v,1,T),q=P(v,w,T);
 R f=0-v*(2-T*(v*v+w))/(4*w);
 if(opp){r=0-r;u=0-u;g=0-g;}
 R a=K(r,w,T),b=K(u,1,T);
 R speed=grow(r,w,1,T)-slope(r,u,1,T)*g;
 R move=(r*(2-T*(w+sq(r)))/w+g*(2+T*(1-sq(r)-r*u-sq(u))))/4;
 R dp=f*P(r,w,T)+q*move;
 if(!opp)dp=cap(plus(dp),(1+w)/(8*w));
 return {plus(a)*y,plus(b)*y,plus(speed)*y,p*plus(P(r,w,T)),q*plus(P(u,1,T)),dp};
}
R mu(R k,R t){k=cap(1,k);return rational(1,2)-rational(3,32)*k*(3-t)+(1-k)/32;}
// Secant of P W(a) minus Q W(b), divided by delta.
R derivative(Path p,R C,R t){
 R a=p.a,b=p.b;
 return p.d*(C-a)*D(0-a,C,t)+p.q*p.s*(2+t*(sq(C)-sq(a)-a*b-b*b));
}
// Recovery from D followed by dissent at C.
R credit(Path p,R C,R c,R t){
 R a=p.a,b=p.b;
 R f=plus(c-K(0-a,C,t)),h=plus(c-K(0-b,C,t));
 R W=(C-b)*D(0-b,C,t);
 R sec=2*C-a-b-c*(2+t*(sq(C)-sq(a)-a*b-b*b));
 return (plus(0-p.d)*W*sq(h)+p.p*f*p.s*plus(sec))/(4*c);
}
R confirmation(Path p,R w,R t,R C,bool tie,R c){
 R a=p.a,b=p.b;
 R k=K(a,C,t);
 if(k.l>=S||(!tie&&k.l>=c.h))return 0;
 R W=(C+a)*D(a,C,t);
 R diff=p.d*W-p.q*p.s*(2+t*(sq(C)-sq(a)-a*b-sq(b)));
 R dk=p.s*plus(slope(a,b,C,t));
 R loss=plus(diff)*plus(1-k)+p.p*W*dk;
 if(w.h<S)loss=cap(loss,p.p*W*plus(1-k)/(1-w));
 R mass=tie?mu(k,t):rational(9,64)+plus(1-k)/2;
 if(tie&&k.l>=c.h)mass=cap(mass,rational(1,8)+plus(1-k)/2);
 return mass*loss;
}
// Curvature mass correction. Only the upper endpoint is used.
R upper(R z,R b,Path B,Path E,R C,R t){
 R a=plus(derivative(B,C,t))+plus(derivative(E,C,t));
 R maxa(a.h,a.h);
 if(!maxa.l)return 0;
 R maxm=mu(b,t),cap0=cap(plus(z),maxa*plus(1-b));
 R m(maxm.h,maxm.h),u(cap0.h,cap0.h);
 return m*u-rational(3,32)*sq(u)/maxa;
}
using Box=std::array<R,6>;
I nodes=0,leaves=0,depth=0;
bool prove(Box p){
 R v=p[0],w=p[1],y=p[2],t=p[3],C=p[4],c=p[5],T=t*sq(y);
 Path A=path(v,w,y,T,false),B=path(0-v,w,y,T,false);
 Path E=path(0-v,w,y,T,true),D=path(v,w,y,T,true);
 R i=K(0-A.a,C,t),j=K(0-A.b,C,t);
 if(i.l>=c.h)return true;
 R l0=0;
 if(i.l<=c.h){
   c.l=max(c.l,i.l);
   l0=trail(A,C,t,i,j,c);
 }
 R b=K(0-B.a,C,t),f=K(0-E.a,C,t),m=K(0-E.b,C,t);
 R l2=0;
 if(b.l<=S){
    R val=0;
    if(m.h>=b.l)val=hinge(B,cap(1,m),C,t);
    if(m.l<=S){
       R lost=hinge(E,1,C,t);
       if(f.h>S){
          R none=0;
          if(w.h<S)none=0-E.q*(C-E.b)*::D(0-E.b,C,t)*plus(1-m)/(1-w);
          lost=big(lost,none);
       }
       val=big(val,hinge(B,1,C,t)+lost);
    }
    l2=upper(val,b,B,E,C,t);
 }
 R target=rational(1,16)*(1-rational(23,20)*T)*(1+w)*sq(y);
 R l3=confirmation(B,w,t,C,false,c)+confirmation(E,w,t,C,false,c)+confirmation(D,w,t,C,true,c)-credit(D,C,c,t);
 if(c.h<=b.l)return (target-l0).l>0;
 return (target-l2-l0-l3).l>0;
}
void visit(Box p,int dep=0){
 ++nodes;
 p[3].h=min(p[3].h,(1/sq(p[4])).h);
 if(p[3].h<p[3].l)return;
 p[1].l=max(p[1].l,K(p[0],1,p[3]*sq(p[2])).l);
 if(p[1].h<p[1].l)return;
 if(prove(p)){++leaves;depth=max<I>(depth,dep);return;}
 if(dep>=100||nodes>20000000){
    std::printf("[FAIL] active depth %d after %lld visits",dep,nodes);
    for(auto a:p)std::printf(" %.5g",double(a.l)/S);
    std::puts("");std::exit(1);
 }
 I wt[]={4,3,3,5,2,2};int j=0;I span=0;
 for(int i=0;i<6;i++){
    I width=wt[i]*(p[i].h-p[i].l);
    if(width>span){span=width;j=i;}
 }
 I mid=(p[j].l+p[j].h)/2;
 check(mid>p[j].l);
 Box q=p;
 p[j].h=q[j].l=mid;
 visit(p,dep+1);visit(q,dep+1);
}
int main(){
 visit({R(0,S/2),R(S/2,S),R(1),R(0,up(S,3)),R(7*S/4,2*S),R(7*S/16,S)});
 std::printf("[PASS] unit second %lld leaves depth %lld\n",leaves,depth);
}
