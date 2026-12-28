// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] small-pair arithmetic");std::exit(1);}}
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
R rational(int n,int d){return R(n)/d;}

R high(R a){return R(a.h,a.h);}
R low(R a){return R(a.l,a.l);}
R smaller(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
using Box=std::array<R,5>;
R mix(R p,R x,R y){
 R q=x.h>=y.h?high(p):low(p);
 return high(q*high(x)+(1-q)*high(y));
}
R cost(int kind,R u,R t,R Q,R H){
 R k=low((2-u)/(2-t*u*(2+u)));
 check(k.l>=up(3*S,5));
 R q=high(Q),h=high(H),g=plus(h-k);
 if(g.h==0)return 0;
 if(kind==1){
    R gap=plus(q-k-(1-t)*plus(low(H)-k)/2);
    return k/h*sq(g)+(1+sq(1+t)/4)*k/q*sq(gap);
 }
 R f=k/h*g*(g+9*plus(q-g/2)/16);
 if(kind<0)return f;
 R r=plus(q-k);
 return smaller(k*(23-9*k/h)*g/16,f+r*(r+45*h/64));
}
R side(bool agree,R r,R y,R t,R q,R h){
 R s=agree?r/2:0-r/2;
 R v=y*(1+s)/(2+t*sq(y)*s*(1-s));
 R fp=2+t*v*(1-v),fm=2-t*v*(1+v);
 R p=(1+v)*fp/4;
 return mix(p,cost(agree?1:0,(1+v)/fp,t,q,h),
            cost(agree?-1:0,(1-v)/fm,t,q,h));
}
R margin;
bool prove(Box p){
 R r=p[0],y=p[1],q=p[2],h=p[3],t=p[4];
 R x=y*r;
 if(x.l>=rational(61,100).h && y.l>=rational(27,40).h && h.h<=3*S/4)return true;
 R L=sq(3-t)*plus(sq(q)-sq(x))/64+
     (rational(3,16)-4*t/25)*plus(sq(h)-sq(y));
 R P=(1+r/2)*(2+t*sq(y)*r/2*(1-r/2))/4;
 R upper=mix(P,side(true,r,y,t,q,h),side(false,r,y,t,q,h));
 margin=L-upper;
 return margin.l>0;
}
I nodes=0,leaves=0,deep=0;
void visit(Box p,int depth=0){
 ++nodes;
 p[2].l=max(p[2].l,p[1].l);
 p[3].l=max(p[3].l,p[2].l);
 p[2].h=min(p[2].h,p[3].h);
 p[1].h=min(p[1].h,p[2].h);
 for(auto z:p)if(z.l>z.h)return;
 if(prove(p)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=100||nodes>6000000){
  std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
  for(auto a:p)std::printf(" %.8g..%.8g",double(a.l)/S,double(a.h)/S);
  std::printf(" margin %.8g\n",double(margin.l)/S);std::exit(1);
 }
 I wt[]={2,4,3,4,3};int j=0;I span=0;
 for(int i=0;i<5;i++){
  I w=wt[i]*(p[i].h-p[i].l);
  if(w>span){span=w;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box b=p;
 p[j].h=mid;b[j].l=mid;
 visit(p,depth+1);visit(b,depth+1);
}
int main(){
 visit({R(0,S),R(0,up(12*S,17)),R(10*S/17,S),R(12*S/17,S),R(0,S/4)});
 std::printf("[PASS] small-pair %lld nodes %lld leaves depth %lld\n",nodes,leaves,deep);
}
