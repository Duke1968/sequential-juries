#include <cstdio>
#include <algorithm>
#include <array>
#include <cstdlib>
#include <cstdint>
using namespace std;
using I=int64_t;
constexpr I S=1<<18;
struct R{I l,h;};
using Box=array<R,7>;
inline R big(R a,R b){return {max(a.l,b.l),max(a.h,b.h)};}
inline R small(R a,R b){return {min(a.l,b.l),min(a.h,b.h)};}
inline I divup(I n,I d){return (n+d-1)/d;}
inline I gain(I x,I a,bool hi){
 if(x>=a)return 0;
 return ((a-x)*(a-x)+(hi?2*a-1:0))/(2*a);
}
inline I avg(R p,I A,I B,bool hi){
 if(!hi){if(A<B)swap(A,B),p={S-p.h,S-p.l};return (p.l*A+(S-p.l)*B)/S;}
 if(A<B)swap(A,B),p={S-p.h,S-p.l};
 return divup(p.h*A+(S-p.h)*B,S);
}
struct Step{R p,r,s;};
inline Step update(R x,R a,R t){
 I b=x.l,d=min(x.h,a.l),e=min(x.h,a.h);
 I pn=(a.h+b)*(2*S*S+t.l*b*(a.h-b)/S);
 I qn=(a.l+d)*(2*S*S+divup(t.h*d*(a.l-d),S));
 I pl=pn/(4*a.h*S),ph=d==a.l?S:divup(qn,4*a.l*S);
 I rl=x.l>=a.l?x.l:(x.l+a.l)*(S*S)/(2*S*S+divup(t.h*x.l*(a.l-x.l),S));
 I rh=max(x.h,divup((e+a.h)*(S*S),2*S*S-t.l*e*(e-a.h)/S));
 I sl=(a.l-d)*(S*S)/(2*S*S-t.l*d*(a.l+d)/S);
 I sh=divup((a.h-b)*(S*S),2*S*S-divup(t.h*b*(a.h+b),S));
 return {{pl,ph},{rl,rh},{sl,sh}};
}


inline R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
inline R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
inline I down(I x,I y){return x/y-(x%y<0);}
inline R operator*(R a,R b){
 I lo=min({a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h}),hi=max({a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h});
 return {down(lo,S),-down(-hi,S)};
}
inline R operator/(R a,R b){
 if(b.l<=0)exit(3);
 return {down(a.l*S,a.l>=0?b.h:b.l),-down(-a.h*S,a.h>=0?b.l:b.h)};
}
inline R K(I n){return {n*S,n*S};}
inline R sq(R v){return v*v;}
inline R mixR(R p,R a,R b){return {avg(p,a.l,b.l,false),avg(p,a.h,b.h,true)};}
inline R sqgap(R x,R h){return {gain(x.h,h.l,false),gain(x.l,h.h,true)};}
inline R slope(R x,R h){return {x.h>=h.l?0:S-divup(S*x.h,h.l),x.l>=h.h?0:S-S*x.l/h.h};}
struct Check{
 R c,e,t;
 R second(R x){
   R w=K(1)-t*sq(x), r=sq(c)-sq(x);
   return (sq(x)+r*sq(w)/(K(4)*w-sq(t*x)*r))/K(2);
 }
 R H(R x){
   Step p=update(x,K(1),t);
   return (K(1)-p.p)*sqgap(p.s,e);
 }
 R A(R x){
    Step a=update(x,c,t);
    return second(x)+mixR(a.p,H(a.r),H(a.s));
 }
 R B(R x){
    Step a=update(x,c,t),p=update(a.s,K(1),t);
    return second(x)+mixR(a.p,K(0)-sqgap(a.r,K(1)),p.p*sqgap(p.r,e));
 }
 R dP(R x,R a){return (K(2)+t*(sq(a)-K(3)*sq(x)))/(K(4)*a);}
 R dK(R x,R a,bool plus){
   R z=plus?a-x:a+x;
   R D=plus?K(2)+t*x*z:K(2)-t*x*z;
   return (K(2)-K(2)*t*sq(a)+t*sq(plus?a+x:a-x))/sq(D);
 }
 R dH(R x){
   Step a=update(x,K(1),t);
   return (K(1)-a.p)*dK(x,K(1),false)*slope(a.s,e)-dP(x,K(1))*sqgap(a.s,e);
 }
 R dA(R x){
   Step a=update(x,c,t);
   R J=dP(x,c)*(H(a.r)-H(a.s));
   R E=mixR(a.p,dK(x,c,true)*dH(a.r),K(0)-dK(x,c,false)*dH(a.s));
   R w=K(1)-t*sq(x),r=sq(c)-sq(x),q=t*r;
   R da=w*(sq(q)*(K(1)+t*sq(x))-K(4)*sq(w)-K(4)*q*w)/sq(K(4)*w-t*sq(x)*q);
   da.h=min(da.h,-w.l/4);
   return x*(K(1)+da)+J+E;
 }
 bool test(array<R,5>a,int m){
    auto [v,b,C,E,T]=a;c=C;e=E;t=T;
    if(v.l>=b.h||b.l>=c.h||v.l>=c.h)return true;
    b.h=min(b.h,c.h);c.l=max(c.l,b.l);
    v.h=min(v.h,b.h);b.l=max(v.l,b.l);
    auto p=update(v,b,t);
    R base=A(v);
    if(m>0)return (base-mixR(p.p,B(p.r),A(p.s))).l>0;
    R r=(b+v)*(K(1)-t*sq(v))/(K(2)-t*v*(b+v));
    R z={v.l,p.r.h};
    return base.l>B(p.s).h+(r*dA(z)).h;
 }
};
I calls,limit;int depth=0;
int weights[]={6,5,7,4,1};
void visit(array<R,5>b,int m,int dep=0){
 depth=max(depth,dep);
 if(++calls>limit||dep>74){
    printf("[FAIL] interval guard m%d depth%d calls%lld",m,dep,(long long)calls);
    for(R x:b)printf(" %.5g..%.5g",double(x.l)/S,double(x.h)/S);puts("");exit(1);
 }
 if(Check{}.test(b,m))return;
 int id=-1;I best=0;
 for(int i=0;i<5;i++){
   I w=(b[i].h-b[i].l)*weights[i];
   if(w>best)best=w,id=i;
 }
 if(id<0||b[id].h-b[id].l<2)exit(2);
 I l=b[id].l,u=b[id].h,c=(l+u)/2;
 b[id].h=c;visit(b,m,dep+1);
 b[id].l=c;b[id].h=u;visit(b,m,dep+1);
}

int main(int argc,char**argv){
 int m=atoi(argv[1]);limit=atoll(argv[2]);I W=atoi(argv[3])*S/256,Z=atoi(argv[4])*S/256;
 array<R,5>b{{{0,W},{0,W},{Z,S},{0,S},{0,S}}};
 visit(b,m);
 printf("[PASS] m%d W%d Z%d calls%lld depth%d\n",m,int(W*256/S),int(Z*256/S),(long long)calls,depth);
}
