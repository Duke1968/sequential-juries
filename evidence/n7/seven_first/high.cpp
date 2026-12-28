// For z>=3/4, bound the change per unit 1-x under opening reversal.
#include <array>
#include <cmath>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
namespace bounds {
#define FIRST7_HELPERS
#include "low.cpp"
}
using Cube=std::array<R,7>;
bool direct(Cube a){
 bounds::B b;for(int i=0;i<7;i++)b[i]=bounds::R(4*a[i].l,4*a[i].h);
 return bounds::helps(b);
}
bool reduce(Cube &b,int seq){
 int k=-1,n=0;
 for(int i=0;i<6;i++)if(9*b[i].h>=8*S)n++,k=i;
 if(!n)return true;
 if(n==1)b[k].l=max(b[k].l,8*S/9);
 R &x=b[0],&z=b[1],&c=b[3],&d=b[4],&e=b[5],&t=b[6];
 auto asc=[](R&l,R&h){l.h=min(l.h,h.h);h.l=max(l.l,h.l);};
 asc(e,d);if(seq==0){asc(d,c);asc(e,d);}
 if(seq==1){asc(e,c);asc(c,d);asc(e,c);}
 if(seq==2){asc(c,e);asc(e,d);asc(c,e);e.h=min(e.h,up(7*c.h+8*d.h,15));}
 for(R a:b)if(a.l>a.h)return true;
 z.l=max(z.l,bias(point(S/2),x,t,-1).l);if(z.l>z.h)return true;
 return false;
}
struct Weighted:Eval{
 R tail[5];
 struct Weights {R a,b,d;};
 I go(Pair v,Weights r,int k,int m,R ja,R jb){
    if(abs(m)+2+k>=8||max(r.a.h,r.b.h)==0)return 0;
    R h=tail[k];
    if(!(high&&k==1)&&min(v.a.l,v.b.l)>=h.h)return go(v,r,k+1,m+1,ja,jb);
    R a=gain(v.a,h),b=gain(v.b,h),g=v.d*slp(v.a,v.b,h);
    R d=meet(r.d*b-r.a*g,r.d*a-r.b*g);
    if(k==4)return d.l;
    if(k==0)d=0;
    if(k==1&&high){
       R l=plus(v.a-h),r1=plus(v.b-h);
       R slope;
       if(v.a.l>=h.h&&v.b.l>=h.h)slope=l+r1;
       
       else slope=R(0,(l+r1).h);
       d=0-meet(r.d*sq(r1)+r.a*v.d*slope,r.d*sq(l)+r.b*v.d*slope)/(2*h);
    }
    if(min(v.a.l,v.b.l)>=h.h)return d.l+go(v,r,k+1,m+1,ja,jb);
    R u=cap(v.a,h),z=cap(v.b,h);
    R p=prob(u,h,t,1),q=prob(z,h,t,1);
    R ra=R(0,up(3*ja.h,4)),rb=R(0,up(3*jb.h,4));
    if(h.l>0){
       R f=plus((2+t*(sq(h)-sq(u)-u*z-sq(z)))/(4*h));
       if(max(v.a.h,v.b.h)>h.l)f.l=0;
       ra=meet(ra,r.a*f);rb=meet(rb,r.b*f);
    }
    ra=ra*v.d;rb=rb*v.d;
    if(Dlt.l>0){R dp=(q-p)/Dlt;ra=meet(ra,r.a*dp);rb=meet(rb,r.b*dp);}
    R dr=meet(r.d*q+ra,r.d*p+rb),ds=meet(r.d*(1-q)-ra,r.d*(1-p)-rb);
    return d.l+go(bypass(v,h,1),{r.a*p,r.b*q,dr},k+1,m+1,ja,jb)
         +go(bypass(v,h,-1),{r.a*(1-p),r.b*(1-q),ds},k+1,1-m,ja,jb);
 }
 R d4(R z,R U,R V,R a,R d,R P,R Q,R DV,R DD,R old){
    R A=P*(U+V)*DV,H=(1-Q)*(a+d)*DD;
    R y=sq(V),b=sq(a);
    R m=9*t/32,M=2*t/3;
    R L0=(3-t*sq(z))/4+sq(t*sq(z))/16;
    R sig=L0+m*(y+b)/2;
    R D2=2*right(z)*old;
    return (sig*D2+(A*m*(sq(U)-b)-H*M*(y-sq(d)))/2)/(2*tail[1]);
 }
 bool high;
 R d3(R x,R z){
    R y=sq(right(x)),v=right(t),a=left(t),r=sq(left(x));
    R num=64-32*v*(1+y)+4*sq(v)+(27-4*v)*sq(v)*y+4*(1-v)*sq(v)*sq(y);
    R den=(64-16*a+(1-4*r)*sq(a))*(64-16*a*r+(sq(r)-4*r)*sq(a));
    return (2*(1+x)*num/den)/z;
 }
 bool yes7(Cube b){
    R x=b[0];t=b[6];Dlt=1-x;
    for(int i=0;i<5;i++)tail[i]=b[i+1];
    R m(S/2,S/2);
    R V=bias(m,x,t,1),U=bias(x/2,1,t,1),d=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
    R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
    R L=(1+1/x)*(8-t*(1+sq(x)))/32;
    R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
    R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
    R unit=d3(x,b[1]);
    high=b[2].l>=5*S/8;
    if(high)unit=d4(b[1],U,V,a,d,P,Q,DV,DD,unit);
    I A=go({V,U,DV},{Q,P,0-L},0,2,Q/V,P/U);
    I E=go({d,a,DD},{1-Q,1-P,L},0,0,sq(D(0-m,x,t))/(4*x),sq(D(0-x/2,1,t))/4);
    return unit.l+A+E>0;
 }
};
#ifndef OPENING_TESTS
I calls=0,done=0,swaps=0,depth=0;
void visit(Cube b,int s,int dep=0){
 if(reduce(b,s))return;
 if(++calls>600000000||dep>72){
    printf("[FAIL] n%lld depth %d",calls,dep);for(auto u:b)printf(" %.7f:%.7f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 depth=max(depth,I(dep));
 if(direct(b)){done++;return;}
 if(Weighted{}.yes7(b)){swaps++;return;}
 const int W[]={4,4,4,3,2,1,2};
 int k=0;for(int j=1;j<7;j++)if(W[j]*(b[j].h-b[j].l)>W[k]*(b[k].h-b[k].l))k=j;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Cube a=b;a[k].h=b[k].l=mid;
 visit(a,s,dep+1);visit(b,s,dep+1);
}
int main(){
 R u(0,S);
 for(int j=0;j<4;j++)for(int s=0;s<3;s++){
#ifdef FIRST7_SPACING_ONLY
   if(s!=2)continue;
#endif
   calls=depth=done=swaps=0;
   visit({R(S/2,S),R(3*S/4,S),R(j*S/4,(j+1)*S/4),u,u,u,u},s);
   printf("[PASS] fourth quarter %d tail %d nodes %lld depth %lld direct %lld swap %lld\n",j,s,calls,depth,done,swaps);fflush(stdout);
 }
}
#endif
