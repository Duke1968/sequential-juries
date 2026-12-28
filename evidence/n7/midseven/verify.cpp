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
Path branch(R v, R w,R y,R T,bool opp){
 R r=K(v,1,T),f=K(v,w,T),m=grow(v,1,w,T);
 R p=P(v,1,T),q=P(v,w,T);
 R h=0-v*(2-T*(v*v+w))/(4*w);
 if(opp){r=0-r;f=0-f;m=0-m;}
 R a=K(r,w,T),b=K(f,1,T),s=grow(r,w,1,T)-slope(r,f,1,T)*m;
 R delta=r*(2-T*(w+r*r))/(4*w)+m*(2+T*(1-r*r-r*f-f*f))/4;
 R dp=h*P(r,w,T)+q*delta;
 if(!opp) dp=cap(plus(dp),(1+w)/(8*w));
 return {a*y,b*y,plus(s)*y,p*P(r,w,T),q*P(f,1,T),dp};
}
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
 return plus(cost+plus(loss)*g*(1+sq(1+t)/4)/4);
}
using Box=std::array<R,6>;
I nodes=0,leaves=0,deep=0;
bool prove(Box p){
 R v=p[0],w=p[1],y=p[2],t=p[3],C=p[4],c=p[5];
 R T=t*y*y;
 Path A=branch(v,w,y,T,false),B=branch(0-v,w,y,T,false),E=branch(0-v,w,y,T,true);
 R i=K(0-A.a,C,t),j=K(0-A.b,C,t);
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
          if(w.h<S)none=0-E.q*(C-E.b)*D(0-E.b,C,t)*plus(1-m)/(1-w);
          lost=big(lost,none);
       }
       val=big(val,hinge(B,1,C,t)+lost);
    }
    R mass=rational(1,2)-rational(3,32)*cap(b,1)*(2-t+cap(b,1));
    l2=plus(val)*mass;
 }
 R target=rational(6,100)*(1-rational(3,2)*T)*(1+w)*sq(y);
 return (target-l2-l0).l>0;
}


void visit(Box p,int depth=0){
 ++nodes;
 p[3].h=min(p[3].h,(1/sq(p[4])).h);
 if(p[3].h<p[3].l)return;
 p[1].l=max(p[1].l,K(p[0],1,p[3]*sq(p[2])).l);
 if(p[1].h<p[1].l)return;
 if(prove(p)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=110||nodes>15000000){
  std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
  for(auto a:p)std::printf(" %.5g..%.5g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={4,3,3,5,2,2};int j=0;I span=0;
 for(int i=0;i<6;i++){
  I v=wt[i]*(p[i].h-p[i].l);
  if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box q=p;
 p[j].h=mid;q[j].l=mid;
 visit(p,depth+1);visit(q,depth+1);
}
int main(){
 visit({R(0,S/2),R(S/2,S),R(11*S/20,S),R(0,S/4),R(2*S,5*S/2),R(9*S/16,S)});
 std::printf("[PASS] middle %lld nodes %lld leaves depth %lld\n",nodes,leaves,deep);
}

