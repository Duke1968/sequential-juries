// Extends n7/second_d/verify.cpp to 7/4 <= C <= 2 and y0 >= 1/2.
// ag selects 3-1 (otherwise 2-2). For 3-1 only sign live at vote 5 survives.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] second-d-below arithmetic");std::exit(1);}}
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
R left(R a){return R(a.l,a.l);}
R right(R a){return R(a.h,a.h);}
R lower(R x,I m){return R(max(x.l,m),x.h);}
R upper(R x,I m){return R(x.l,min(x.h,m));}
R signedval(R x,int s){return s>0?x:0-x;}
// Assume 0 <= x <= b, after intersecting the marginal ranges.
R bias(R x,R b,R t,int s){
 if(s>0)return R(max(x.l,K(left(x),left(b),right(t)).l),min(b.h,K(right(x),right(b),left(t)).h));
 I l=x.h>=b.l?0:K(0-right(x),left(b),left(t)).l;
 return R(l,min(up(b.h,2),K(0-left(x),right(b),right(t)).h));
}
R prob(R x,R b,R t,int s){
 R q(max<I>(0,P(0-right(x),left(b),right(t)).l),min(S/2,P(0-left(x),right(b),left(t)).h));
 return s>0?1-q:q;
}
R pv(R x,R b,R t){return (2+t*(sq(b)-3*sq(x)))/(4*b);}
R kv(R x,R b,R t,int s){
 R v=signedval(x,s),D0=D(v,b,t);
 return rational(1,2)+(t*(3*sq(x)-sq(b))-sq(t)*sq(x)*sq(b-v)/2)/sq(D0);
}
R kb(R x,R b,R t,int s){return 2*(1-t*sq(x))/sq(D(signedval(x,s),b,t));}
R pb(R x,R b,R t,int s){return signedval(x,-s)*(2-t*(sq(b)+sq(x)))/(4*sq(b));}

// Given x-dot=-r, positive history weight B with -B-dot=A, e<=c.
R last(R x,R r,R A,R B,R c,R d,R t,int ag){
 R herdcost=0;
 if(ag && x.h>=d.l){
   // Here X>=d on a live 3-1 history implies r>=0 (Section 2).
   herdcost=plus(A)*sq(plus(c-big(x,d)))/(4*c);
 }
 if(x.l>=d.h)return herdcost;
 bool herd=x.h>=d.l;
 x.h=min(x.h,d.h);d.l=max(d.l,x.l);
 R gap=plus(d-x),v=plus(1-x/d)/2;
 R first=v*(A*gap/2+B*(1-v-r));
 int p=ag?1:-1;
 R u=bias(x,d,t,p),P0=prob(x,d,t,p);
 R m=plus(1-u/c)/2;
 R dw=A*P0+B*(pb(x,d,t,p)+signedval(r,p)*pv(x,d,t));
 R dy=kb(x,d,t,p)+signedval(r,p)*kv(x,d,t,p);
 R seventh=m*plus(plus(c-u)*dw/2-B*P0*plus(dy));
 R cost=first+seventh;
 return herd?big(herdcost,cost):cost;
}

// Conditional branch at vote 3. r is the magnitude after vote 2,
// p its probability and h, dp their derivatives.
R branch(R r,R p,R h,R dp,R d,R c,R C,R t,int initial,int sign,int cs){
 if(cs>0&&initial&&sign>0)return 0;
 int ag=cs<0?initial:1-initial;
 int live=cs<0?sign:-1;
 R u=bias(r,1,t,sign);
 R k=bias(u,C,t,cs);
 if(k.l>=S)return 0;
 k.h=min(k.h,S);
 R f=prob(r,1,t,sign);
 R alpha=signedval(h*kv(r,1,t,sign),sign);
 R P0=p*f, derivative=dp*f+signedval(p*h*pv(r,1,t),sign);
 R W=(C+signedval(u,cs))*D(signedval(u,cs),C,t);
 R B=P0*W;
 R A=P0*signedval(alpha,-cs)*(2+t*(sq(C)-3*sq(u)))-derivative*W;
 R s=signedval(alpha,-cs)*cut(kv(u,C,t,cs),0,S/2);
 R result=0;
 // c copies
 if(k.h>=c.l && (!ag||live>0)){
    R w=lower(k,c.l);
    result=last(w,s,A,B,cap(c,w),d,t,ag);
 }
 if(k.l>=c.h)return result;
 bool herd=k.h>=c.l;
 k.h=min(c.h,k.h);c.l=max(c.l,k.l);
 R gap=plus(c-k);
 R cost=gap/(2*c)*(A*gap/2-B*s);
 for(int j:{1,-1}){
    if(ag && live!=j)continue;
    R x=bias(k,c,t,j),pr=prob(k,c,t,j);
    R v=signedval(s*kv(k,c,t,j),j);
    R a=A*pr+signedval(B*s*pv(k,c,t),j);
    cost=cost+last(x,v,a,B*pr,c,d,t,ag);
 }
 return herd?big(cost,result):cost;
}
using Box=std::array<R,6>;
I nodes=0,leaves=0,deep=0;
bool prove(Box p){
 R w=p[0],y=p[1],d=p[2],t=p[3],C=p[4],c=p[5];
 R L=rational(34,100);
 R target=(rational(3,8)-L-rational(32,100)*t)*y+L*d;
 R a=0;
 R T=t*sq(y);
 for(int i:{1,-1}){
    R r=y*bias(w,1,T,i),P0=prob(w,1,T,i);
    R h=kb(w,1,T,i),dp=pb(w,1,T,i)/y;
    if(i==1)r.h=min(r.h,3*S/4);
    for(int j:{1,-1})for(int cs:{-1,1}) a=a+branch(r,P0,h,dp,d,c,C,t,i==1,j,cs);
 }
 return target.l>a.h;
}
constexpr I floorY=S/2;
void visit(Box p,int depth=0){
 ++nodes;
 p[3].h=min(p[3].h,(1/sq(p[4])).h);
 if(p[3].h<p[3].l)return;
 I lo=max<I>(floorY,2*p[0].l*p[1].l/S);
 p[5].h=min(p[5].h,p[1].h+p[2].h-lo);
 p[1].l=max(p[1].l,lo+p[5].l-p[2].h);
 p[2].l=max(p[2].l,max(lo,lo+p[5].l-p[1].h));
 p[0].h=min(p[0].h,up(S*p[2].h,2*p[1].l));
 for(auto a:p)if(a.l>a.h)return;
 if(prove(p)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=120||nodes>8000000){
  std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
  for(auto a:p)std::printf(" %.5g..%.5g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={4,4,7,8,4,7};int j=0;I span=0;
 for(int i=0;i<6;i++){
  I v=wt[i]*(p[i].h-p[i].l);
  if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 visit(p,depth+1);visit(r,depth+1);
}
int main(){
 visit({R(0,S/2),R(floorY,S),R(floorY,S),R(0,up(16*S,49)),R(7*S/4,2*S),R(7*S/16,S)});
 std::printf("[PASS] second-d-below %lld nodes %lld leaves depth %lld\n",nodes,leaves,deep);
}
