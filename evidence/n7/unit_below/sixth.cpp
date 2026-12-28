// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] sixth secants");std::exit(1);}}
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
struct Branch{R x,y,s,O,N,A;};
R combine(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
R last(Branch W){
 R f=plus(1-W.x);
 if(W.s.l>=0){
    R pen=W.N*W.s;
    return f*plus(plus(W.A-2*pen)*f-pen*plus(W.x-W.y))/4;
 }
 return plus(W.A)*sq(f)/4+W.N*plus(0-W.s)*f/2;
}
template<class F>
R step(Branch W,R b,R c,R t,R q,bool move,int kind,F continuation){
 R x=W.x,y=W.y,s=W.s;
 R h=move?1:0;
 R rmax=plus(h-s);
 R g=sq(plus(b-x))/(4*b),G=sq(plus(c-y))/(4*c);
 auto calc=[&](bool act,bool act2){
    R X=x,Y=y,B=b,D0=c;
    if(act){X.h=min(B.h,X.h);B.l=max(X.l,B.l);}
    if(act2){Y.h=min(D0.h,Y.h);D0.l=max(Y.l,D0.l);}
    R H=act?bias(X,B,t,1):X,HH=act2?bias(Y,D0,t,1):Y;
    R L=act?bias(X,B,t,-1):R(0),LL=act2?bias(Y,D0,t,-1):R(0);
    R Q=act?prob(X,B,t,-1):R(0),QQ=act2?prob(Y,D0,t,-1):R(0);
    R m=plus(B-X),M=plus(D0-Y);
    R Fr=D(X,B,t),J=D(0-X,B,t),Fr1=D(Y,D0,t),J1=D(0-Y,D0,t);
    R r,ds,dl,dQ,dg;
    if(act&&act2){
        r=h-s;
        R dJ=0-t*(X*h+s*(D0+X+Y));
        R dF=t*(X*h+s*(D0-X-Y));
        dQ=(r*J+M*dJ-M*J1*h/D0)/(4*B);
        ds=(h+s-HH*dF)/Fr;
        dl=(r-LL*dJ)/J;
        dg=(r*(m+M)-sq(M)*h/D0)/(4*B);
    }else if(act){
        r=R(0,rmax.h);
        if(q.h<S){R span=m/(1-q);r.h=min(r.h,span.h);r.l=min(r.h,span.l);}
        ds=s+r*(1-t*sq(X))/Fr;dl=r/J;
        dQ=r*J/(4*B);dg=r*m/(4*B);
    }else if(act2){
        r=R(min<I>(0,(h-s).l),0);
        if(q.h<S){R span=M/(1-q);r.l=max(r.l,-span.h);r.h=max(r.l,-span.l);}
        ds=s+r*(1-t*sq(Y))/Fr1;dl=r/J1;
        dQ=r*J1/(4*D0);dg=r*M/(4*D0);
    }else ds=s;
    R ans=combine(W.A*g+W.N*dg,W.A*G+W.O*dg);
    if(kind>=0){
       R A=combine(W.A*(1-Q)-W.N*dQ,W.A*(1-QQ)-W.O*dQ);
       ans=ans+continuation(Branch{H,HH,ds,W.O*(1-Q),W.N*(1-QQ),A});
    }
    if(kind<=0&&act){
       R A=combine(W.A*Q+W.N*dQ,W.A*QQ+W.O*dQ);
       ans=ans+continuation(Branch{L,LL,dl,W.O*Q,W.N*QQ,A});
    }
    return ans;
 };
 R ans=R(-10000);
 if(x.l<b.h){
    if(y.l<c.h)ans=big(ans,calc(true,true));
    if(y.h>=c.l&&s.l<h.h)ans=big(ans,calc(true,false));
 }
 if(x.h>=b.l){
    if(y.l<c.h&&s.h>h.l)ans=big(ans,calc(false,true));
    if(y.h>=c.l)ans=big(ans,calc(false,false));
 }
 return ans;
}
R branch(R v,R q,R t,R C,R c,int ag,int i,int j){
 if(ag&&i==1&&j==1)return 0;
 int tie=ag?j>0:j<0;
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
 R A=combine(P0*dw+dp*W1,P1*dw+dp*W);
 auto sixth=[&](Branch B){return step(B,1,q,t,q,true,tie?-1:1,last);};
 int kind=tie?0:(ag&&i>0?1:-1);
 R cost=step(Branch{k,K1,s,P0*W,P1*W1,A},c,c,t,q,false,kind,sixth);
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
 if(depth>=95||nodes>60000000){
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
    visit({R(0,ag?3*S/4:S/2),R(5*S/16,S),R(0,21*S/64),R(7*S/4,2*S),R(7*S/16,S)},ag);
    std::printf("[PASS] sixth ag=%d boxes=%lld depth=%lld\n",ag,leaves,deep);std::fflush(stdout);
 }
}
