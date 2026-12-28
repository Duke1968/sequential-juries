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
R start=rational(655,1000);
R minE=rational(81,100);
R ratio=rational(48,100);
R gap=rational(3,100);
I nodes,leaves,deep;
bool open_box(Box b){
 R x=b[0],y=b[1],C=b[2],t=b[3];
 R v=bias(x/2,y,t,1),m=bias(x/2,y,t,-1);
 R u=bias(v,1,t,1),s=bias(m,1,t,1);
 R r=bias(s,C,t,-1),h=bias(u,C,t,-1);
 if(r.l>=min(x.h,(Bmax*y).h))return true;
 R R2=bias(bias(m,1,t,-1),C,t,-1);
 R ratio0=prob(x/2,y,t,-1)*prob(m,1,t,1)*prob(s,C,t,-1);
 R ratio1=prob(x/2,y,t,1)*prob(v,1,t,1)*prob(u,C,t,-1);
 return (r*(1-3*t/4)).l>=start.h && (r-h).l>=gap.h &&
    R2.l>=(y*(minE+t/5)).h && ratio0.h<=(ratio1*ratio).l;
}
R G(R a,R r){
 I l=a.l>r.h?(sq(left(a)-right(r))/(4*left(a))).l:0;
 I h=a.h>r.l?(sq(right(a)-left(r))/(4*right(a))).h:0;
 return R(l,h);
}
R term(R x,R y,R a,R r,R t,int i){
 R v=bias(r,x,t,i);
 if(v.l>=y.h)return 0;
 v.h=min(v.h,y.h);y.l=max(v.l,y.l);
 R first=G(y,v);
 R last=prob(v,y,t,-1)*G(a,bias(v,y,t,-1));
 return prob(r,x,t,i)*(first+last);
}
R tie(R b,R r,R t,R a){
 R val=G(1,r)-G(b,r);
 for(int i:{1,-1})val=val+term(1,b,a,r,t,i)-term(b,1,a,r,t,i);
 return val;
}
R trailer(R b,R r,R t){
 R j=1-b,L=(1+t*sq(b))/2;
 auto H=[&](R d){return d*(2*j*(1-L)-d*(j/b+sq(L))+(1-t*b*b)*sq(j+L*d)/(2*b))/4;};
 R G0=cap(H(big(b-r,0)+gap),H(b-rational(9,16)));
 R z=bias(bias(rational(9,16),b,t,1),1,t,1);
 return G0-G(b,z);
}
bool check_tie(Box b,int mode){
 R h=b[0],r=b[1],t=b[2],a=b[3];
 R g=tie(h,r,t,a);
 if(mode==2)return g.l>=(0-rational(3,10000)).h;
 return (trailer(h,r,t)-ratio*(plus(0-g)+rational(3,10000))).l>0;
}
void visit(Box b,int mode,int depth=0){
 ++nodes;
 if(mode==0){
    b[3].h=min(b[3].h,(1/sq(b[2])).h);
    b[1].l=max(b[1].l,b[0].l);
    b[0].h=min(b[0].h,b[1].h);
 }else{
    b[1].l=max(b[1].l,(mode==2?minE+b[2]/5:start/(1-3*b[2]/4)).l);
    b[1].h=min(b[1].h,b[0].h);
    b[3].h=min(b[3].h,b[0].h);
    b[0].l=max(b[0].l,max(b[1].l,b[3].l));
 }
 for(auto p:b)if(p.l>p.h)return;
 if(mode==0?open_box(b):check_tie(b,mode)){
    ++leaves;deep=max<I>(deep,depth);return;
 }
 if(nodes>5000000||depth>=68){
  std::printf("[FAIL] unresolved %d depth %d after %lld visits",mode,depth,nodes);
  for(auto a:b)std::printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 int j=0;I w[]={4,4,2,5},q[]={7,10,1,2};I best=0;
 for(int i=0;i<4;i++){
    I size=(mode==0?w[i]:q[i])*(b[i].h-b[i].l);
    if(size>best){j=i;best=size;}
 }
 I mid=(b[j].l+b[j].h)/2;check(b[j].l<mid&&mid<b[j].h);
 Box r=b;r[j].l=b[j].h=mid;
 visit(b,mode,depth+1);visit(r,mode,depth+1);
}
int main(){
 for(int mode:{0,1,2}){
    nodes=leaves=deep=0;
    if(!mode)visit({R(5*S/8,S),R(5*S/8,S),R(2*S,5*S/2),R(0,S/4)},0);
    else visit({R(start.l,Bmax.h),R(start.l,Bmax.h),R(0,S/4),R(0,Bmax.h)},mode);
    std::printf("[PASS] low b part %d, %lld boxes depth %lld\n",mode,leaves,deep);std::fflush(stdout);
 }
}
