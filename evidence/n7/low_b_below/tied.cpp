// Conditional comparison after the opening bounds. Integer unit 2^-24.
#include <cmath>
#include <vector>
#include <limits>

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
R G(R a,R r){
 I l=a.l>r.h?(sq(left(a)-right(r))/(4*left(a))).l:0;
 I h=a.h>r.l?(sq(right(a)-left(r))/(4*right(a))).h:0;
 return R(l,h);
}

struct Knot{I z,p;};
using J=__int128;
I root_floor(J v){
 check(v>0);
 I u=(I)std::sqrt((long double)v);
 while(J(u)*u>v)--u;
 return u;
}
// Lower bound on sum p_i*(A-z_i)_+^2/(4A) over 0 <= A <= limit.
I minimize(Knot* v,int n,I limit){
 std::sort(v,v+n,[](Knot a,Knot b){return a.z<b.z;});
 I P=0,Q=0,res=0; J Z=0;
 for(int i=0;i<n;++i){
   I l=v[i].z;if(l>=limit)break;
   I h=i+1<n?min(limit,v[i+1].z):limit;
   P+=v[i].p;
   Q-=2*v[i].p*l;
   Z+=J(v[i].p)*l*l;
   auto value=[&](I x){return P*x+Q+I(Z/x-(Z%x<0));};
   if(l>0)res=min(res,value(l));
   res=min(res,value(h));
   if(P>0 && Z>0 && J(P)*l*l<=Z && J(P)*h*h>=Z)res=min(res,Q+2*root_floor(P*Z));
 }
 return down(res,4*S);
}
I advantage(R b,R t,R w,bool tied){
 R gain=(1-b)*(1-sq(w)/b)/4;
 Knot v[4];int n=0;
 auto add=[&](R first,R second,int i,int sign){
    R z=bias(w,first,t,i);
    R mass=prob(w,first,t,i);
    int j=tied?-1:1;
    gain=gain+signedval(mass*G(second,z),sign);
    if(z.l>=second.h)return;
    bool maybe=z.h>=second.l;
    z.h=min(z.h,second.h);second.l=max(second.l,z.l);
    R k=bias(z,second,t,j);
    R p=mass*prob(z,second,t,j);
    if(sign<0)v[n++]={k.l,-p.h};
    else if(!maybe)v[n++]={k.h,p.l};
 };
 for(int i:{1,-1}){
    if(!tied && i<0)continue;
    add(1,b,i,1);
    add(b,1,i,-1);
 }
 return gain.l+minimize(v,n,b.h);
}
I leaves=0,deep=0,cells=0,nodes=0;
bool prove(R b,R t,int depth){
 const I base=7*S/16;
 I minr=(rational(53,100)/(1-rational(84,100)*t)).l;
 if(b.h<=minr)return true;
 I minR=(rational(685,1000)+rational(3,10)*t).l;
 I dh=rational(2,100).l,dr=0;
 if(5*b.l>=4*S){
    dh=max(dh,(rational(8,100)-rational(205,1000)*t).l);
    dr=max(dr,(rational(8,100)-t/5).l);
 }
 I p=(rational(56,100)-rational(37,100)*t).h,q=(rational(35,100)-t/5).h;
 I step=max<I>(S/100000,min<I>(S/16, min(b.h-b.l,(t.h-t.l)/2)));
 int n=1+(b.h-base)/step;
 std::vector<I> H(n),T(n),U(n+1);
 I floor=S;
 for(int i=0;i<n;i++){
   R w(base+step*i,min(b.h,base+step*(i+1)));
   R B(max(w.l,b.l),b.h);
   if(w.l<=b.h-dh)floor=min(floor,advantage(B,t,w,false));
   H[i]=floor;
   T[i]=w.h<minr?0:min<I>(0,advantage(B,t,w,true));
   ++cells;
 }
 for(int i=n-1;i>=0;i--)U[i]=min(T[i],U[i+1]);
 for(int i=0;i<n;i++){
   I lo=max(base+i*step,minr),hi=min(b.h,base+(i+1)*step);
   if(hi<lo)continue;
   I gap=dh;
   if(100*b.l>=84*S&&200*hi<=159*S)gap=max(gap,(rational(8,100)-rational(18,100)*t).l);
   int h=(hi-gap-base)/step,r=min<I>(n,(max(minR,lo+dr)-base)/step);
   if(H[h]*S+p*T[i]+q*U[r]<=0){
      if(depth>28)std::printf("[FAIL] min at %.7g H %.7g T %.7g U %.7g\n",double(lo)/S,double(H[h])/S,double(T[i])/S,double(U[r])/S);
      return false;
   }
 }
 return true;
}
void go(R b,R t,int depth=0){
 ++nodes;
 if(prove(b,t,depth)){++leaves;deep=max<I>(deep,depth);return;}
 if(nodes>3000000||depth>28){
    std::printf("[FAIL] limits %.7g..%.7g %.7g..%.7g nodes %lld\n",double(b.l)/S,double(b.h)/S,double(t.l)/S,double(t.h)/S,nodes);
    std::exit(1);
 }
 if(b.h-b.l>(t.h-t.l)/3){
   I m=(b.l+b.h)/2;go(R(b.l,m),t,depth+1);go(R(m,b.h),t,depth+1);
 }else{I m=(t.l+t.h)/2;go(b,R(t.l,m),depth+1);go(b,R(m,t.h),depth+1);}
}
int main(){
 go(R(53*S/100,up(4*S,5)),R(0,up(16*S,49)));
 go(R(down(4*S,5),up(84*S,100)),R(0,up(16*S,49)));
 go(R(down(84*S,100),up(17*S,20)),R(0,up(16*S,49)));
 std::printf("[PASS] low b %lld boxes, depth %lld, %lld cells\n",leaves,deep,cells);
}
