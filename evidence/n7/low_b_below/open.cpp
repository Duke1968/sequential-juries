// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] low b arithmetic");std::exit(1);}}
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
using Box=std::array<R,4>;
R Bmax=rational(17,20);
R sec(R v,R w,R b,R t){
 return (2-t*(sq(b)-b*(v+w)-v*w))/(D(v,b,t)*D(w,b,t));
}
I nodes,leaves,deep;
bool conditional=false;
int open_box(Box box){
 R x=box[0],y=box[1],C=box[2],t=box[3];
 R v=bias(x/2,y,t,1),m=bias(x/2,y,t,-1);
 R u=bias(v,1,t,1),s=bias(m,1,t,1),a=bias(m,1,t,-1);
 R r=bias(s,C,t,-1),h=bias(u,C,t,-1);
 if(r.l>=min(x.h,(Bmax*y).h))return 0;
 R R2=bias(a,C,t,-1);
 if(conditional){
   R B=rational(84,100),rmax=rational(795,1000);
   R cm=big(x,r/rmax),cmhi=cap(y,x/B);
   if(cm.l>cmhi.h)return 0;
   R sr=sec(0-s,0-u,C,t)*sec(v,m,1,t)*sec(0-x/2,x/2,y,t);
   R rate=rational(18,100);
   R theta=t*sq(cm),goal=rational(8,100)-rate*theta;
   if(big((r-h)/cmhi,B*sr).l<goal.h){
      if((300*rate*theta).l<8*S)return 8;
      if(big(r-h,x*sr).l<(left(cm)*right(goal)).h)return 8;
   }
   return 0;
 }
 if(C.l==C.h){
   R d=prob(x/2,y,t,-1),den=(1-d)*prob(v,1,t,1)*prob(u,C,t,-1);
   R q=d*prob(m,1,t,1)*prob(s,C,t,-1);
   R q1=d*prob(m,1,t,-1)*prob(a,C,t,-1);
   if(q.h>(den*(56-37*t)/100).l)return 1;
   if(q1.h>(den*(35-20*t)/100).l)return 2;
   if((R2-y*(137+60*t)/200).l<0)return 3;
   if((r*(100-84*t)-53*y).l<0)return 4;
   return 0;
 }
 R sr=sec(0-s,0-u,C,t)*sec(v,m,1,t)*sec(0-x/2,x/2,y,t);
 if(big(r-h,x*sr).l<=(y/50).h)return 5;
 R cmin=big(x,r/Bmax),tlo=t*sq(cmin);
 R gap=big((r-h)/y,4*sr/5);
 R target=(16-41*tlo)/200;
 if(gap.l<target.h){
    if((123*tlo).l<16*S)return 6;
    if(big(r-h,x*sr).l<(left(cmin)*right(target)).h)return 6;
 }
 R Rs=2*m*sec(0-m,m,1,t)*sec(0-s,0-a,C,t);
 if((big(R2-r,Rs)/y-(8-20*tlo)/100).l<0)return 7;
 return 0;
}
void visit(Box b,int depth=0){
 ++nodes;
 b[3].h=min(b[3].h,(1/sq(b[2])).h);
 b[1].l=max(b[1].l,b[0].l);
 b[0].h=min(b[0].h,b[1].h);
 for(auto p:b)if(p.l>p.h)return;
 int mode=open_box(b);
 if(!mode){++leaves;deep=max<I>(deep,depth);return;}
 if(nodes>3000000||depth>=80){
  std::printf("[FAIL] unresolved %d depth %d after %lld visits",mode,depth,nodes);
  for(auto a:b)std::printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 int j=0;I w[]={4,4,2,6};I best=0;
 for(int i=0;i<4;i++){
    I size=w[i]*(b[i].h-b[i].l);
    if(size>best){best=size;j=i;}
 }
 I mid=(b[j].l+b[j].h)/2;
 check(mid>b[j].l);Box r=b;
 b[j].h=mid;r[j].l=mid;
 visit(b,depth+1);visit(r,depth+1);
}
int main(){
 conditional=true;
 visit({R(S/2,S),R(S/2,S),R(7*S/4,2*S),R(0,up(16*S,49))});
 std::printf("[PASS] low b conditional gap %lld boxes depth %lld\n",leaves,deep);
 leaves=nodes=deep=0;
 conditional=false;
 visit({R(S/2,S),R(S/2,S),R(7*S/4,7*S/4),R(0,up(16*S,49))});
 std::printf("[PASS] low b ratios %lld boxes depth %lld\n",leaves,deep);
 leaves=nodes=deep=0;
 visit({R(S/2,S),R(S/2,S),R(7*S/4,2*S),R(0,up(16*S,49))});
 std::printf("[PASS] low b opening %lld boxes depth %lld\n",leaves,deep);
}
