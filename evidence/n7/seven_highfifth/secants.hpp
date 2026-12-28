#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
using Input=std::array<R,5>;
struct Signed{
 R v,b,t,c,d,del;
 R dp(){return v*(2-t*(b+sq(v)))/(4*b);}
 R Slope(int i){return 2*(1-t*sq(v))/(D(i*v,b,t)*D(i*v,1,t));}
 R J(R x,R w,R t){
   if(x.l>=w.h)return 0;
   R a=t*sq(x);
   return (sq(w)-sq(x))*sq(1-a)/(sq(2-a)-a*t*sq(w));
 }
 R M(){
    R p=prob(v,1,t,1),r=bias(v,1,t,1),s=bias(v,1,t,-1);
    R a=left(v),T=right(t);
    R x=t*sq(v),Z=right(x);
    R m=sq(a)+J(a,1,T);
    R D1=4*(1-Z)-Z*(t-Z),Dw=4*(1-Z)-Z*(t*sq(b)-Z);
    R slope=4*sq(1-Z)*(1-Z)/(D1*Dw);
    R V=(-1+m/right(b)+(1+b)*slope)/2;
    if(r.h>b.l&&del.l>0)V=V-blend(p,gain(b,r)*r,gain(b,s)*s)/(b*del);
    if(del.l>0){
       R j=J(right(v),left(b),T);
       R j2=J(left(v),right(b),left(t));
       R cost{j.l,j2.h};
       V=big(V,(blend(p,gain(r,b),gain(s,b))-cost/2)/del);
    }
    return V;
 }
 // Gains of the last two voters. The sign is required for the last voter to act.
 R F(R y,int sign){
    if(y.l>=c.h)return 0;
    R x=cap(y,c);
    return gain(y,c)+prob(x,c,t,sign)*gain(bias(x,c,t,sign),d);
 }
 // Endpoint secant of F. The active secant is extended through clipping by a hull.
 R derivative(R a,R z,int s){
    if(min(a.l,z.l)>=c.h)return 0;
    if(c.l==0)return R(-4*S,4*S);
    R x=cap(a,c),y=cap(z,c);
    R k=bias(x,c,t,s),K=bias(y,c,t,s);
    R p=prob(x,c,t,s),q=prob(y,c,t,s);
    R dp=s*(2+t*(sq(c)-sq(x)-x*y-sq(y)))/(4*c);
    R h=s*(1-t*mean(k,K)*(c-s*(x+y)))/mean(D(s*x,c,t),D(s*y,c,t));
    R L=h*slp(k,K,d);
    R V=meet(dp*gain(k,d)-q*L,dp*gain(K,d)-p*L);
    if(max(a.h,z.h)>c.l)V=hull(V,0);
    return V-slp(a,z,c);
 }
 // Both endpoints and their secants divided by 1-b.
 struct Path{R k,K,m,M,dk,dm;};
 Path path(int i,int j){
    R a=bias(v,b,t,i),u=bias(v,1,t,i),U=cap(u,b);
    R p=prob(v,b,t,i),q=prob(v,1,t,i);
    R m=p*prob(a,1,t,j),k=bias(a,1,t,j);
    R K=bias(U,b,t,j),M=q*prob(U,b,t,j);
    if(j==1)K=big(K,u);
    R dm,dk;
    if(u.h<=b.l){
       R dv=Slope(i);
       dk=(k*t*j*u-1+j*dv*(1-k*t*(1-j*a-j*u)))/D(j*u,b,t);
       R db=j*((2+t*(1-sq(a)-a*u-sq(u)))*dv+u*((2-t*sq(u))/b-t))/4;
       dm=(0-i*dp())*prob(a,1,t,j)+q*db;
       if(del.l>0){
         dm=meet(dm,(M-m)/del);dk=meet(dk,(K-k)/del);
       }
    }else{
       check(del.l>0);dm=(M-m)/del;dk=(K-k)/del;
    }
    return {k,K,m,M,dk,dm};
 }
 I tail(Path a,int sign){
    auto [x,y,m,n,dv,dh]=a;
    if(min(x.l,y.l)>=c.h)return 0;
    R f=F(x,sign),g=F(y,sign);
    R L=derivative(x,y,sign)*dv;
    R sec=meet(dh*f+n*L,dh*g+m*L);
    if(del.l>0)sec=meet(sec,(n*g-m*f)/del);
    return sec.l;
 }
 std::array<I,2> low(Input data){
   auto [V,B,T,C,D0]=data;v=V;b=B;t=T;c=C;d=D0;del=1-b;
   if(del.l==0&&b.l<7*S/8)return {-S,-S};
   I base=M().l;
   Path X=path(1,-1),Y=path(-1,-1);
   I A=base+tail(X,1)+tail(Y,-1)+tail(path(-1,1),-1);
   I B0=v.l>S/2?S:base+tail(X,-1)+tail(Y,1)+tail(path(1,1),-1);
   return {A,B0};
 }
};
struct Case{R c,b,t;I m;};
const R U(0,S),full(3*S/4,S);
const Case ranges[]={
 {{0,5*S/8},full,U,128},
 {{5*S/8,13*S/16},full,U,100},
 {{13*S/16,7*S/8},full,U,101},
 {{7*S/8,S},full,{S/2,S},102},
 {{7*S/8,S},{13*S/16,S},{0,S/2},108},
 {{7*S/8,S},{3*S/4,13*S/16},{0,S/2},112},
};
int chart;
