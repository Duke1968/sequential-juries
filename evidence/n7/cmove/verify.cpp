// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] fifth arithmetic");std::exit(1);}}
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
R cost(R z,R q,R c,R t,R C,int kind){
 // kind 1 agreement and third confirmation, -1 agreement and dissent, 0 split
 R Z=D(q,z,t), u=cap(plus((z+q)/Z),rational(kind==1?7:(kind==0?6:4),8));
 R M=D(0-u,C,t),k=big((C-u)/M,1-u/2);
 if(k.l>=S)return 0;
 k.h=min(k.h,S);
 R P=cap((1+q/z)*Z/4,1),alpha=2*(1-t*q*q)/sq(Z);
 R m=t*(C+2*u),dk=plus(alpha*(1-m*k)/M);
 R W=(C-u)*M,A=P*W;
 R B=W*q*(2-t*(sq(z)+sq(q)))/(4*sq(z))+P*alpha*(M+m*(C-u));
 R L0=rational(9,32),copy=0;
 if(k.h>=c.l && kind!=-1)copy=L0*plus(B*(1-k)-A*dk);
 if(k.l>=c.h)return copy;
 c.l=max(c.l,k.l);k.h=min(k.h,c.h);
 R G=plus(c-k),Y=G/(2*c);
 R base=B*G*Y/2+A*Y*(1-Y-dk);
 R F=2+t*k*G,J=2-t*k*(c+k);
 R Q=Y*J/2,H=cap((c+k)/F,c),L=G/J;
 R Qc=(k*(2-t*(sq(c)+sq(k)))/c-dk*(2+t*(sq(c)-3*sq(k))))/(4*c);
 R Hc=(2*(1-t*k*k)+dk*(2-t*(sq(c)-2*c*k-sq(k))))/sq(F);
 R Lc=plus((2*(1-t*k*k)-dk*(2-t*(sq(c)+2*c*k-sq(k))))/sq(J));
 R high=plus(B*(1-Q)-A*Qc)*(1-H)-A*(1-Q)*Hc;
 R low=L0*plus((B*Q+A*Qc)*(1-L)-A*Q*Lc);
 R extra;
 if(kind==1)extra=L0*plus(high);
 else if(kind==-1)extra=low;
 else extra=L0*plus(high)+big(low*H,low-plus(0-high)*(1-H)/4);
 return big(copy,base+extra);
}
using Box=std::array<R,5>;
I nodes=0,leaves=0,deep=0;
bool prove(Box p,bool ag){
 R z=p[0],c=p[1],v=p[2],t=p[3],C=p[4];
 R limit=(7*z+43*c)/100-z*t*sq(v)/2;
 R ans=cost(z,v,c,t,C,ag?1:0)+cost(z,0-v,c,t,C,ag?-1:0);
 return (limit-ans).l>0;
}
void visit(Box p,bool ag,int depth=0){
 ++nodes;
 p[3].h=min(p[3].h,(1/sq(p[4])).h);
 if(p[3].h<p[3].l)return;
 const I pair=31*S/20;
 p[0].l=max(p[0].l,pair-p[1].h);p[1].l=max(p[1].l,pair-p[0].h);
 if(p[0].l>p[0].h||p[1].l>p[1].h)return;
 p[2].h=min(p[2].h,up((ag?3:2)*(p[0].h+p[1].h-S),4));
 if(p[2].h<p[2].l)return;
 if(prove(p,ag)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=105||nodes>120000000){
  std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
  for(auto a:p)std::printf(" %.5g..%.5g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={4,5,3,6,2};int j=0;I span=0;
 for(int i=0;i<5;i++){
  I w=wt[i]*(p[i].h-p[i].l);
  if(w>span){span=w;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 visit(p,ag,depth+1);visit(r,ag,depth+1);
}
int main(){
 for(bool ag:{true,false}){
    nodes=leaves=deep=0;
    visit({R(11*S/20,S),R(11*S/20,S),R(0,(ag?3:2)*S/4),R(0,S/4),R(2*S,5*S/2)},ag);
    std::printf("[PASS] third-fifth %s %lld nodes %lld leaves depth %lld\n",ag?"agreement":"split",nodes,leaves,deep);
    std::fflush(stdout);
 }
}
