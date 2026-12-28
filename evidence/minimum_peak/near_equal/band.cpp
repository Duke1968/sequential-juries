// Strict gradient separation over an entire ability band. Use -ftrapv.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using namespace std;
#ifdef LOW_TAIL
using Z=long long;
constexpr Z S=Z(1)<<19;
#else
using Z=__int128;
constexpr Z S=Z(1)<<35;
#endif
void need(bool b){if(!b){puts("[FAIL] arithmetic invariant");exit(1);}}
Z down(Z a,Z b){need(b>0);return a/b-(a%b<0);}
Z up(Z a,Z b){return -down(-a,b);}
struct I{Z l,u;};
constexpr I O{S,S},T{2*S,2*S},N{0,0};
I operator+(I a,I b){return {a.l+b.l,a.u+b.u};}
I operator-(I a,I b){return {a.l-b.u,a.u-b.l};}
I operator*(I a,I b){
 const Z p=a.l*b.l,q=a.l*b.u,r=a.u*b.l,s=a.u*b.u;
 return {down(min({p,q,r,s}),S),up(max({p,q,r,s}),S)};
}
I scale(I a,Z b){return {down(a.l,b),up(a.u,b)};}
I operator/(I a,I b){
 need(b.l>0);
 return {down(a.l*S,a.l<0?b.l:b.u),up(a.u*S,a.u<0?b.u:b.l)};
}
I mix(I p,I a,I b){
 Z r=a.l<b.l?p.u:p.l,s=a.u>b.u?p.u:p.l;
 return {down(r*a.l+(S-r)*b.l,S),up(s*a.u+(S-s)*b.u,S)};
}
// Positive post-vote magnitude after a signed prior x. Bits at scale S.
Z y(Z x,Z h,Z t,bool upper){
 Z w=t*x*(h-x), d=2*S+(upper?down(w,S*S):up(w,S*S));
 return upper?up((x+h)*S,d):down((x+h)*S,d);
}
Z p(Z x,Z h,Z t,bool upper){
 Z w=t*x*(h-x), d=2*S+(upper?up(w,S*S):down(w,S*S));
 return upper?up((x+h)*d,4*h):down((x+h)*d,4*h);
}
int Q;
bool exact;
I h,t;
array<I,32> g;
struct Result{I v,dx;};
Result visit(int r,int s,I x,I mass){
 if(r==Q)return {x,O};
 need(0<=x.l&&x.l<=x.u&&x.u<=h.l);
 int i=r+s;
 if(r==Q-1&&s==Q-1){
    I m=x/h;
    g[i]=g[i]+mass*scale(O-m*m,2);
    return {scale(h+x*m,2),m};
 }
 I a{y(x.l,h.l,t.u,false),y(x.u,h.u,t.l,true)};
 I b{y(-x.u,h.l,t.l,false),y(-x.l,h.u,t.u,true)};
 I prob{p(x.l,h.u,t.l,false),p(x.u,h.l,t.u,true)};
 need(0<=prob.l&&prob.l<=prob.u&&prob.u<=S);
 auto A=visit(r+1,s,a,mass*prob);
 auto B=visit(s+1,r,b,mass*(O-prob));
 if(!exact&&i<Q-1)return {N,N};
 I den=h*h,diff=A.v-B.v,xx=x*x,m=x/h;
 I ph=scale((x*(t*(den+xx)-T))/den,4);
 I j=scale((O+m)*A.dx,4),k=scale((O-m)*B.dx,4);
 I dh=ph*diff+j*(O-t*x*a)+k*(O+t*x*b);
 g[i]=g[i]+mass*dh;
 if(!exact&&i==Q-1)return {N,N};
 I px=scale((T+t*(den-(xx+xx+xx)))/h,4);
 I dx=px*diff+j*(O-t*(h-x-x)*a)-k*(O-t*(h+x+x)*b);
 return {mix(prob,A.v,B.v),dx};
}
int cells;Z worst;
bool prove(int steps){
 g.fill(N);
 g[0]=scale(visit(1,0,scale(h,2),O).dx,2);
 Z gap=S;
 for(int i=exact?0:Q;i<=2*Q-2;i++)if(i!=Q-1)gap=min(gap,g[Q-1].l-g[i].u);
 if(gap>0){cells++;worst=min(worst,gap);return true;}
 if(!steps)return false;
 I old=t;
 t.u=(old.l+old.u)/2;
 if(!prove(steps-1))return false;
 t.l=t.u;t.u=old.u;
 if(!prove(steps-1))return false;
 t=old;return true;
}
void check(int n,int d,bool all){
 exact=all;
 Q=n/2+1;cells=0;worst=S;
 h={S-(S>>d),S};t={0,S};
 if(!prove(10)){printf("[FAIL] n=%d d=%d enclosure unresolved\n",n,d);exit(1);}
 printf("[PASS] n=%d %s quota d=%d boxes=%d gradient gap >= %lld / 2^35\n",n,all?"at":"by",d,cells,(long long)worst);
 fflush(stdout);
}
#ifndef ONE_LOW
int main(int argc,char**argv){
 for(int n=9;n<=15;n+=2){
    check(n,max(n/2,5),false);
    check(n,n==9?7:n==15?9:8,true);
 }
 if(argc>1)for(int n=17;n<=21;n+=2)check(n,n/2,false);
}
#endif

