// Outward-rounded interval checks for the ordered prefix. See README.md.
// Secants use the same formulas as ../thirdlast/verify.cpp.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] suffix arithmetic");std::exit(1);}}
I down(I n,I d){check(d>0);return n/d-(n%d<0);}
I up(I n,I d){return -down(-n,d);}
struct R{
 I l,h;
 R(I v=0):l(v*S),h(v*S){}
 R(I a,I b):l(a),h(b){check(a<=b);}
};
R operator+(R a,R b){return R(a.l+b.l,a.h+b.h);}
R operator-(R a,R b){return R(a.l-b.h,a.h-b.l);}
R operator*(R a,R b){
 if(a.l>=0&&b.l>=0)return R(a.l*b.l/S,(a.h*b.h+S-1)/S);
 I p=a.l*b.l,q=a.l*b.h,x=a.h*b.l,y=a.h*b.h;
 return R(down(min(min(p,q),min(x,y)),S),up(max(max(p,q),max(x,y)),S));
}
R operator/(R a,R b){check(b.l>0);
 return R(down(a.l*S,a.l<0?b.l:b.h),up(a.h*S,a.h<0?b.h:b.l));}
R plus(R a){return R(max<I>(0,a.l),max<I>(0,a.h));}
R sq(R a){return a*a;}
R big(R a,R b){return R(max(a.l,b.l),max(a.h,b.h));}
R rational(int n,int d){return R(n)/d;}
// Interval enclosures of endpoints and divided difference.
struct Z{
 R a,b,s;
 Z(int x):a(x),b(x),s(0){}
 Z(R x):a(x),b(x),s(0){}
 Z(R x,R y,R slope):a(x),b(y),s(slope){}
};
Z operator+(Z u,Z v){return Z(u.a+v.a,u.b+v.b,u.s+v.s);}
Z operator-(Z u,Z v){return Z(u.a-v.a,u.b-v.b,u.s-v.s);}
Z operator*(Z u,Z v){return Z(u.a*v.a,u.b*v.b,u.s*v.b+u.a*v.s);}
Z operator/(Z u,Z v){
 R a=u.a/v.a,b=u.b/v.b;
 return Z(a,b,(u.s-v.s*a)/v.b);
}
Z sq(Z u){return u*u;}
Z psq(Z u){
 R a=plus(u.a),b=plus(u.b),k=a+b;
 if(u.a.l<0||u.b.l<0)k.l=0;
 return Z(sq(a),sq(b),u.s*k);
}
using Box=std::array<R,4>;
I nodes=0,leaves=0,deep=0;
bool mode=false;
const R C0=rational(7,4),theta=rational(11,10),m0=rational(1,2);
R lesser(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
R ratio(R n,R d){
 check(n.l>=0&&d.l>=0);
 return R(n.l>=d.h?S:n.l*S/d.h,n.h>=d.l?S:(n.h*S+d.l-1)/d.l);
}
// Informative tie at r. Compare a1b to b1a (desc=false) or 1ba (desc=true).
R tied_score(R r,R k,R a,R b,R v,R t,bool desc,bool checkConfirmation=false){
 R x=desc?R(1):b;
 R ka=k,kb=desc?R(1):1-(1-k)*(1-v);
 R gap=(1-r)*ka,wide=(1-r)*kb;
 Z Y(1,desc?b:R(1),desc?v-1:R(0)), W(b,a,desc?0-v:R(-1));
 R total=(gap/a+r*wide/(a*x))/4;
 R da=2-t*r*(a+r),db=2-t*r*(x+r);
 Z P(gap*da/(4*a),wide*db/(4*x),r*((2-t*sq(r))/(a*x)-t)/4);
 Z M(gap/da,wide/db,2*(1-t*sq(r))/(da*db));
 R Da=2+t*r*gap,Db=2+t*r*wide;
 R wa=(1-r)*(1-ka)+gap*(1+t*r*a)/Da;
 R wb=(1-r)*(1-kb)+wide*(1+t*r*x)/Db;
 Z H(1-wa,1-wb,2*(1-t*sq(r))/(Da*Db));
 Z F[2]={0,0};
 for(int i:{0,1}){
   Z J=i==0?H:M;
   Z L=Y-J;
   Z N(L.a,L.b/Y.b,(0-J.s+J.a*Y.s)/Y.b);
   if(i==0 && desc){
     R growth=1+k*(1+t*r*a)/((1-k)*Da);
     L.b=plus(L.b); N.b=plus(N.b);
     L.s=big(L.s,0-growth);N.s=big(N.s,0-growth);
   }
   Z V=W*(2-t*J*(Y+J));
   R ma=L.a/V.a,mb=L.b/V.b;
   Z A(V.a+L.a*(2+ma),V.b+L.b*(2+mb),
       V.s*(1-ma*mb)+L.s*(2+ma+mb));
   // Below a=1/2 the final voter may copy even on dissent by Y.
   if((i==1||checkConfirmation) && a.l<S/2 && (V.a.l<L.a.h || V.b.l<L.b.h)){
     Z correction=psq(L-V)/V;
     A=Z(A.a-correction.a,A.b-correction.b,A.s-correction.s);
   }
   F[i]=N*A;
 }
 return total+((1-P.b)*F[0].s+P.b*F[1].s+P.s*(F[1].a-F[0].a))/16;
}
// Trailer-favored 3-1 history and any loss on the confirmation tie.
bool trailer_test(Box p){
 R h=p[0],u=p[1],v=p[2],t=p[3];
 R w=1-h;
 Z y(u,v,1),z(v,u,-1);
 Z X=h+w*y,W=h+w*z;
 Z D=2+t*h*w*y;
 Z R0=(sq(1+t*h)*w*sq(y)+2*y*(h*h*h*t*(t-2)+3*h+2)-4*(1+h)*(1-t*h*h))/(16*X*D);
 Z J=(1-t*h*h)*y/D;
 Z j=h+w*J;
 Z E=2+t*j*w*(1-J);
 Z loss=(1-J)*(1+t*j)/E-(1-z);
 Z m=(X+h)*D*(1+j)*E/(64*X*W);
 Z score=y*R0+psq(loss)*m;
 R k=(1-t*h*h)/(2+t*h*w);
 R margin=score.s;
 if(h.l<=rational(5,8).h)margin=margin-rational(1,64);
 if(u.h<k.l && R0.a.h<0)
     margin=margin+plus(theta-u/(1-u))*(0-R0.a);
 if(h.l>=rational(4,5).h)return margin.l>0;
 R A=X.a,B=W.a;
 R frac=lesser(rational(5,2)*lesser(1-u,ratio(plus(rational(4,5)-h),w)),ratio(rational(1,7),w));
 R price=1-ratio(plus(theta*(1-u)-u)*sq(plus(2*A-B)),8*u*A*w*(1-u));
 return margin.l>(frac*price/8).h;
}
// Upper bound on the split-history probability ratio.
R rate(R r,R t){
 R h=plus(C0-2*r),u=h;
 for(int i=0;i<2;i++)u=h+t*r*u*(C0+u);
 u=lesser(u,rational(3,4));
 return lesser(1,4*r*(1-u)/(C0-u));
}
// Combine an informative first split tie with any copying loss on the second.
bool tie_test(Box p){
 R r=p[0],k=p[1],v=p[2],t=p[3];
 R a=1-(1-r)*(1-k),b=1-(1-a)*(1-v);
 R w=plus(theta*(1-k)-k);
 R B=tied_score(r,k,a,b,v,t,false);
 if(B.l<=0)return false;
 R mul=rate(r,t);
 R len=lesser(1-a,lesser(rational(3,8),r-rational(1,4)));
 if(r.h<=rational(5,8).l)B=B+(1-r)/64;
 if(w.h==0)return B.l>(mul*len/8).h;
 if(k.h>=S)return false;
 R D=tied_score(r,k,a,b,v,t,true);
 R margin=k*B+w*D;
 if(margin.l<=0)return false;
 R scale=mul*ratio(len,1-a);
 R f=k*(1-a)/8,g=w*sq(2*a-b)/(64*a);
 R cost=scale*plus(f-g*rational(9,10));
 return margin.l>cost.h;
}
void visit(Box p,int depth=0){
 ++nodes;
 if(!mode){
   p[1].h=min(p[1].h,p[2].h);
   p[2].l=max(p[2].l,p[1].l);
   p[3].h=min(p[3].h,(2*(1-rational(7,16)/p[0])/(rational(7,8)*(C0+rational(7,8)))).h);
 }else p[3].h=min(p[3].h,(2*(1-m0/p[0])/(rational(3,4)*(C0+rational(3,4)))).h);
 for(auto a:p) if(a.l>a.h)return;
 if(mode?tie_test(p):trailer_test(p)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=60 ||nodes>300000000){
   std::printf("[FAIL] unresolved depth %d, %lld visits",depth,nodes);
   for(auto a:p)std::printf(" %.8f..%.8f",double(a.l)/S,double(a.h)/S);
   std::puts("");std::exit(1);
 }
 I weights[]={mode?9:4,mode?5:3,2,mode?2:6};int j=0;I span=0;
 for(int i=0;i<4;i++){
    I v=weights[i]*(p[i].h-p[i].l);
    if(v>span){span=v;j=i;}
 }
 I middle=(p[j].h+p[j].l)/2;
 check(middle>p[j].l);
 Box q=p;
 p[j].h=middle;q[j].l=middle;
 visit(p,depth+1);visit(q,depth+1);
}
#ifndef N7_ORDERED_SUFFIX_HELPERS_ONLY
int main(){
 visit({R(7*S/16,S),R(0,S),R(0,S),R(0,(1/sq(C0)).h)});
 std::printf("[PASS] trailer %lld nodes %lld leaves depth %lld\n",nodes,leaves,deep);std::fflush(stdout);
 nodes=leaves=deep=0;mode=true;
 visit({R(m0.l,S),R(0,S),R(0,S),R(0,(1/sq(C0)).h)});
 std::printf("[PASS] tied %lld nodes %lld leaves depth %lld\n",nodes,leaves,deep);
}
#endif
