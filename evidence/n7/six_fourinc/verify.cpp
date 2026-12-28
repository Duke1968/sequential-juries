#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
namespace dr{
#define FOURINC_BOUND_ONLY
#include "direct.cpp"
#undef FOURINC_BOUND_ONLY
}
bool fast(Box b){
  auto [x,r,z,c,d,t]=b; R y=x*r;
  auto lift=[](R v)->dr::R{return {4*v.l,4*v.h};};
  return dr::compare({lift(x),lift(y),lift(z),lift(c),lift(d),lift(t)});
}
struct Srt:Eval{
 R slope(R B,R z){
   R Z=sq(z);
   if(B.l>=Z.h)return 1;
   R T=t*B,k=cut(t*plus(Z-B)/(1-T),0,S);
   auto f=[](R T,R k){R A=1-T,D=4-k*T;return 1-A*(1+k)/D+k*A*(k-T)/sq(D);};
   return R(f(left(T),right(k)).l,B.h>=Z.l?S:f(right(T),left(k)).h);
 }
 Pair extra(Pair v,int m,R mass){
   R p=prob(v.a,1,t,1),q=prob(v.b,1,t,1);
   R r=mass*v.d*(2+t*(1-sq(v.a)-v.a*v.b-sq(v.b)))/4;
   Pair A=run(bypass(v,1,1),2,m+1,mass*p,mass*sq(D(v.a,1,t))/4),
        B=run(bypass(v,1,-1),2,1-m,mass*(1-p),mass*sq(D(0-v.a,1,t))/4);
   return {blend(p,A.a,B.a),blend(q,A.b,B.b),A.d+B.d+r*(A.b-B.b)};
 }
 Pair last(Pair v,int m,R mass,R ratio){
   R h=w[0];
   if(min(v.a.l,v.b.l)>=h.h)return extra(v,m+1,mass);
   R u=cap(v.a,h),z=cap(v.b,h),p=prob(u,h,t,1),q=prob(z,h,t,1);
   R slope=R(0,up(3*ratio.h,4));
   if(h.l>0)slope=cap(point(slope.h),mass*plus((2+t*(sq(h)-sq(u)-u*z-sq(z)))/(4*h)));
   if(max(v.a.h,v.b.h)>h.l||h.l==0)slope.l=0;
   R r=v.d*slope;
   if(Dlt.l>0)r=meet(r,mass*(q-p)/Dlt);
   Pair A=extra(bypass(v,h,1),m+1,mass*p),B=extra(bypass(v,h,-1),1-m,mass*(1-p));
   return {blend(p,A.a,B.a),blend(q,A.b,B.b),A.d+B.d+r*(A.b-B.b)};
 }
 bool valid(Box b){
    auto [h,x,z,c,d,T]=b;t=T;Dlt=1-x;
    w[0]=z;w[1]=1;w[2]=c;w[3]=d;
    // t is local to the opening pair. Eval::t stays at scale T.
    R m(S/2,S/2);R t=cut(T*sq(h),0,S);
    R V=bias(m,x,t,1),U=bias(x/2,1,t,1),f=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
    R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
    R L=(1+1/x)*(8-t*(1+sq(x)))/32;
    R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
    R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
    // Opening second moment through z and 1, then the last two gains.
    Pair A=last({h*V,h*U,h*DV},2,P,P/(h*V)),E=last({h*f,h*a,h*DD},0,1-Q,sq(D(0-m,x,t))/(4*x*h));
    R s=slope(sq(h*V),z),g=slope(sq(h*f),z);
    R u=right(t),v=right(x);
    R F=(1+x)/16*(1-u*(1+(1-u)*sq(v))/4);
    R G=sq(h)/2*(s*F-plus(s-g)*(1-Q)*DD*(f+a));
    R adv=G+A.d+E.d+L*(E.b-A.a);
    return adv.l>0;
 }
};
bool contract(Box&b){
 auto [x,y,z,c,d,t]=b;
 I D=bias(R(1)/2,c,t,1).l;
 b[4].l=max(d.l,D);
 b[4].h=min(c.h,d.h);b[3].l=max(c.l,b[4].l);
 b[0].l=max(x.l,2*b[4].l/3);
 if(b[0].l>x.h||b[3].l>c.h||b[4].l>b[4].h)return false;
 return true;
}

void visit(Box b,int dep=0){
 if(!contract(b))return;
 if(++nodes>100000000||dep>70){
    printf("[FAIL] unresolved n%lld d%d",nodes,dep);
    for(R r:b)printf(" %.6g..%.6g",double(r.l)/S,double(r.h)/S);
    puts("");exit(1);
 }
 deep=max<I>(deep,dep);
 if(fast(b)||Srt{}.valid(b))return;
 int w[]={5,6,5,3,3,2},k=0;
 for(int i=1;i<6;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].h+b[k].l)/2;check(m>b[k].l);
 Box a=b;a[k].h=b[k].l=m;visit(a,dep+1);visit(b,dep+1);
}
int main(){
 R u(0,S),v(S/2,S);
 visit({R(S/3,S),v,u,v,v,u});
 printf("[PASS] high last %lld visits depth %lld\n",nodes,deep);
}
