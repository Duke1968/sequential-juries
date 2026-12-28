// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] unit exchange arithmetic");std::exit(1);}}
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
R continuation(R d,R x,R y,R s,R A,R B,R B0){
 if(x.l>=d.h)return 0;
 x.h=min(x.h,d.h);d.l=max(d.l,x.l);
 R span=plus(d-x),ratio=d.l?plus(1-x/d):R(0,S);
 R lo=0,hi=0;
 if(s.h>=0){
   R low=plus(s);
   R line=A*span-B*low;
   lo=big(line*ratio/4,line*rational(9,32))-B*low*(d.l?plus(1-y/d):R(0,S))/8;
 }
 if(s.l<0)hi=plus(A)*span*rational(9,32)+B*plus(0-s)*(x.l>=7*S/8?rational(3,16):rational(13,20)); if(B0.l>=0)hi=cap(hi,B0*span*rational(9,32));
 R ans=s.l>=0?lo:(s.h<0?hi:big(hi,lo));
 return x.h>=d.l?plus(ans):ans;
}
R branch(R v,R q,R t,R C,R d,int ag,int i,int j){
 if(ag && i==1 && j==1)return 0;
 int useH=ag?(i==1||j==1):(j<0);
 int useL=!ag||i<0;
 R a=signedval(v,i);
 R u=bias(v,q,t,i),U=bias(v,1,t,i);
 R du=2*(1-t*sq(v))/(D(a,q,t)*D(a,1,t));
 R P0=prob(v,q,t,i),P1=prob(v,1,t,i),dp=a*(2-t*(q+sq(v)))/(4*q);
 R k=bias(u,C,t,j),K1=bias(U,C,t,j);
 if(k.l>=S)return 0;
 bool some_copy=k.h>=S;k.h=min(k.h,S);
 R b=signedval(u,j),b1=signedval(U,j);
 R s=signedval(du,-j)*plus(2-t*sq(C)+t*C*(b+b1)+t*u*U)/(D(b,C,t)*D(b1,C,t));
 R W=(C+b)*D(b,C,t),W1=(C+b1)*D(b1,C,t);
 R dw=signedval(du,-j)*(2+t*(sq(C)-sq(u)-sq(U)-u*U));
 R A=P0*dw+dp*W1,B1=P1*W1;
 R m=1-k,M=plus(q-K1),F=D(k,1,t),J=D(0-k,1,t);
 R H=bias(k,1,t,1),L=bias(k,1,t,-1),Q=prob(k,1,t,-1);
 auto evaluate=[&](bool active,int part=0)->R{
   R r=plus(1-s);
   R term,HH,LL,ds,dl,Q1,dQ;
   if(active){
      R w=K1,c=q; w.h=min(w.h,c.h);c.l=max(w.l,c.l);
      HH=bias(w,c,t,1);LL=bias(w,c,t,-1);Q1=prob(w,c,t,-1);
      R dJ=0-t*(k+s*(q+k+w));
      R dF=t*(k+s*(q-k-w));
      dQ=(r*J+M*dJ-M*D(0-w,c,t)/c)/4;
      ds=(1+s-HH*dF)/F;
      dl=(r-LL*dJ)/J;
      term=A*sq(m)/4+B1*(r*(m+M)-sq(M)/c)/4;
   }else{
      r.l=0;
      if(q.h<S){R X=m/(1-q);r.l=X.l;r.h=min(r.h,X.h);if(r.l>r.h)r.l=r.h;}
      if(q.h>15*S/16){I step=up(r.h-r.l,12); r=R(r.l+step*part,r.l+step*(part+1));}
      HH=K1;LL=0;Q1=0;
      ds=s+r*(1-t*sq(k))/F;dl=r/J;
      dQ=r*J/4;
      term=P0*W*r*m/4;
   }
   if(useH)term=term+continuation(d,H,HH,ds,A*(1-Q)-B1*dQ,B1*(1-Q1),q.h<99*S/100?P0*W*(1-Q)/(1-q):R(-1));
   if(useL)term=term+continuation(d,L,LL,dl,active?A*Q+B1*dQ:P0*W*dQ,B1*Q1,R(-1));
   return term;
 };
 auto crossing=[&](){R ans=evaluate(false,0);if(q.h>15*S/16)for(int a=1;a<12;++a)ans=big(ans,evaluate(false,a));return ans;};
 R cost;
 if(K1.l<q.h){
    cost=evaluate(true);
    if(K1.h>=q.l)cost=big(cost,crossing());
 }else cost=crossing();
 return some_copy?plus(cost):cost;
}
using Box=std::array<R,5>;
I nodes=0,leaves=0,deep=0;
bool prove(Box p,int ag){
 R v=p[0],q=p[1],t=p[2],C=p[3],d=p[4];
 R target=(1+q)*(1-t*sq(v))/4;
 R cost=0;
 for(int i:{1,-1})for(int j:{1,-1})cost=cost+branch(v,q,t,C,d,ag,i,j);
 return target.l>cost.h;
}
void visit(Box p,int ag,int depth=0){
 ++nodes;
 p[2].h=min(p[2].h,(1/sq(p[3])).h);
 p[0].h=min(p[0].h,up(p[1].h,1));
 p[1].l=max(p[1].l,down(p[0].l,1));
 if(p[2].h<p[2].l||p[0].h<p[0].l||p[1].h<p[1].l)return;
 if(prove(p,ag)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=95||nodes>12000000){
  std::printf("[FAIL] unresolved %d at depth %d after %lld visits",ag,depth,nodes);
  for(auto a:p)std::printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={8,7,8,4,6};int j=0;I span=0;
 for(int i=0;i<5;i++){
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
    visit({R(0,ag?3*S/4:S/2),R(5*S/16,S),R(0,21*S/64),R(7*S/4,2*S),R(0,S)},ag);
    std::printf("[PASS] fifth ag=%d boxes=%lld depth=%lld\n",ag,leaves,deep);std::fflush(stdout);
 }
}
