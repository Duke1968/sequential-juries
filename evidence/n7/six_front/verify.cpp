
// First two ballots (1,x) -> (x,1), x >= 1/2. Last abilities c >= d.
#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main earlier_main
#include "../five_positions/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
R hull(R a,R b){return {min(a.l,b.l),max(a.h,b.h)};}
R meet(R a,R b){return cut(a,b.l,b.h);}
I mixhi(R p,I a,I b){return -mixlo(p,-a,-b);}
R blend(R p,R a,R b){return R(mixlo(p,a.l,b.l),mixhi(p,a.h,b.h));}
R point(I a){return R(a,a);}
R mean(R a,R b){return (a+b)/2;}
// Endpoint values and scaled secant. Only future gain secants carry a mass.
struct Pair{R a,b,d;};
using Box=std::array<R,6>;
I gt(I v,I w,bool high){
 if(v>=w)return 0;
 return high?up((w-v)*(w-v),2*w):down((w-v)*(w-v),2*w);
}
R gain(R v,R w){return {gt(v.h,w.l,false),gt(v.l,w.h,true)};}
I sl(I u,I v,I w,bool high){
 if(u>v)std::swap(u,v);
 if(u>=w)return 0;
 if(w>=v)return high?up((2*w-u-v)*S,2*w):down((2*w-u-v)*S,2*w);
 if(high)return up(up((w-u)*S,2*w)*(w-u),v-u);
 return down(down((w-u)*S,2*w)*(w-u),v-u);
}
R slp(R u,R v,R w){return {sl(u.h,v.h,w.l,false),sl(u.l,v.l,w.h,true)};}

struct Eval{
 R t,Dlt,w[4];
 // Magnitude at confirmation (+1) or dissent (-1).
 Pair bypass(Pair v,R b,int i){
    if(v.a.l>=b.h&&v.b.l>=b.h)return i>0?v:Pair{0,0,0};
    
    R x=cap(v.a,b),y=cap(v.b,b),a=bias(x,b,t,i),z=bias(y,b,t,i);
    if(i>0){a=big(v.a,a);z=big(v.b,z);}
    R h=(1-t*mean(bias(x,b,t,i),bias(y,b,t,i))*(b-i*(x+y)))/mean(D(i*x,b,t),D(i*y,b,t));
    h=plus(h);
    if(v.a.h>b.l||v.b.h>b.l)h=hull(h,i>0?R(1):R(0));
    R d=i*h*v.d;
    if(Dlt.l>0)d=meet(d,(z-a)/Dlt);
    return {a,z,d};
 }
 // m is the signed vote margin toward the current posterior favorite.
 Pair run(Pair v,int k,int m,R mass,R ratio){
    if(abs(m)+2+k>=8)return {0,0,0};
    R h=w[k],a=gain(v.a,h),b=gain(v.b,h);
    Pair base{a,b,0-mass*v.d*slp(v.a,v.b,h)};
    if(k==3)return base;
    if(min(v.a.l,v.b.l)>=h.h)return run(v,k+1,m+1,mass,ratio);
    
    R u=cap(v.a,h),z=cap(v.b,h);
    R p=prob(u,h,t,1),q=prob(z,h,t,1);
    // Bound the mass times the secant of the confirmation probability.
    R slope=R(0,up(3*ratio.h,4));
    if(h.l>0)slope=cap(point(slope.h),mass*plus((2+t*(sq(h)-sq(u)-u*z-sq(z)))/(4*h)));
    if(max(v.a.h,v.b.h)>h.l||h.l==0)slope.l=0;
    R r=v.d*slope;
    if(Dlt.l>0)r=meet(r,mass*(q-p)/Dlt);
    Pair A=run(bypass(v,h,1),k+1,m+1,mass*p,ratio),B=run(bypass(v,h,-1),k+1,1-m,mass*(1-p),ratio);
    R old=blend(p,A.a,B.a),now=blend(q,A.b,B.b);
    R delta=A.d+B.d+r*(A.b-B.b);
    if(Dlt.l>0)delta=meet(delta,mass*(now-old)/Dlt);
    return {base.a+old,base.b+now,base.d+delta};
 }
 bool yes(Box b){
    R x=b[0];t=b[1];Dlt=1-x;
    for(int i=0;i<4;i++)w[i]=b[i+2];
    R m( S/2,S/2);
    R V=bias(m,x,t,1),U=bias(x/2,1,t,1),d=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
    R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
    R L=(1+1/x)*(8-t*(1+sq(x)))/32;
    R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
    R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
    Pair A=run({V,U,DV},0,2,P,P/V),E=run({d,a,DD},0,0,1-Q,sq(D(0-m,x,t))/(4*x));
    // Opening advantage divided by 1-x, increasing on [1/2,1].
    R unit=(3-left(x)-1/left(x))/8;
    R D=unit+A.d+E.d+L*(E.b-A.a);
    return D.l>0;
 }
};

#ifndef ASCENDING_FRONT
#include "direct.hpp"
void rec(Box b,int dep=0){
 if(++nodes>180000000||dep>90){
   printf("[FAIL] unresolved at %lld depth %d",nodes,dep);for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(b[4].h<b[5].l)return;
 b[4].l=max(b[4].l,b[5].l);b[5].h=min(b[4].h,b[5].h);
 if(reduced(b)||direct(b)||Eval{}.yes(b)){deep=max(deep,I(dep));return;}
 const int W[]={2,1,3,3,2,1};
 int k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;rec(b,dep+1);
 b[k]={m,h};rec(b,dep+1);
}
int main(){
 R u(0,S);rec({R(S/2,S),u,u,u,u,u});
 printf("[PASS] first-six %lld nodes, depth %lld\n",nodes,deep);
}
#endif
