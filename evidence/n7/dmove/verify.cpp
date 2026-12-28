// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] dmove arithmetic");std::exit(1);}}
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
   // x>=d implies a high branch, where r>=0.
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

R conditional(R v,R z,R d,R c,R C,R t,int ag,int sign){
 R u=bias(v,z,t,sign);
 R k=bias(u,C,t,-1);
 if(k.l>=S)return 0;
 k.h=min(k.h,S);
 R P0=prob(v,z,t,sign);
 R h=kb(v,z,t,sign);
 R W=(C-u)*D(0-u,C,t);
 R B=P0*W;
 R A=P0*h*(2+t*(sq(C)-3*sq(u)))-pb(v,z,t,sign)*W;
 R s=h*cut(kv(u,C,t,-1),0,S/2);
 R result=0;
 // c copies
 if(k.h>=c.l && (!ag||sign>0)){
    R w=lower(k,c.l);
    result=last(w,s,A,B,cap(c,w),d,t,ag);
 }
 if(k.l>=c.h)return result;
 // c is active
 bool herd=k.h>=c.l;
 k.h=min(c.h,k.h);c.l=max(c.l,k.l);
 R gap=plus(c-k);
 R cost=gap/(2*c)*(A*gap/2-B*s);
 for(int j:{1,-1}){
    if(ag && sign!=j)continue;
    R x=bias(k,c,t,j),p=prob(k,c,t,j);
    R r=signedval(s*kv(k,c,t,j),j);
    R a=A*p+signedval(B*s*pv(k,c,t),j);
    cost=cost+last(x,r,a,B*p,c,d,t,ag);
 }
 return herd?big(cost,result):cost;
}
using Box=std::array<R,6>;
I nodes=0,leaves=0,deep=0;
bool prove(Box p,int ag){
 R v=p[0],z=p[1],d=p[2],t=p[3],C=p[4],c=p[5];
 R L=rational(42,100);
 R target=(rational(1,2)-L-t*sq(v)/2)*z+L*d;
 R a=conditional(v,z,d,c,C,t,ag,1);
 R b=conditional(v,z,d,c,C,t,ag,-1);
 return target.l>a.h+b.h;
}
void visit(Box p,int ag,int depth=0){
 ++nodes;
 p[3].h=min(p[3].h,(1/sq(p[4])).h);
 if(p[3].h<p[3].l)return;
 I q=max<I>(11*S/20,4*p[0].l/(ag?3:2));
 p[1].l=max(p[1].l,q+S-p[2].h);
 p[2].l=max(p[2].l,q+S-p[1].h);
 if(p[1].l>p[1].h||p[2].l>p[2].h)return;
 p[0].h=min(p[0].h,up((ag?3:2)*(p[1].h+p[2].h-S),4));
 if(p[0].h<p[0].l)return;
 if(prove(p,ag)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=120||nodes>20000000){
  std::printf("[FAIL] unresolved %d at depth %d after %lld visits",ag,depth,nodes);
  for(auto a:p)std::printf(" %.5g..%.5g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={5,4,6,8,3,7};int j=0;I span=0;
 for(int i=0;i<6;i++){
  I v=wt[i]*(p[i].h-p[i].l);
  if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 visit(p,ag,depth+1);visit(r,ag,depth+1);
}
int main(){
 for(int ag:{1,0}){
    nodes=leaves=deep=0;
    visit({R(0,ag?3*S/4:S/2),R(11*S/20,S),R(11*S/20,S),R(0,S/4),R(2*S,5*S/2),R(9*S/16,S)},ag);
    std::printf("[PASS] dmove %d %lld nodes %lld leaves depth %lld\n",ag,nodes,leaves,deep);
    std::fflush(stdout);
 }
}
