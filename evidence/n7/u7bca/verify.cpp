#define N7_FOURINC_HELPERS_ONLY
#include "../seven_fourinc/verify.cpp"

namespace u7bca {
using namespace increasing;
// Pair stores old gain, new gain and the divided difference. The incoming
// Pair contains the analogous data for the conditional posterior magnitude.
struct Reversal: increasing::Swap{
 // Eval::bypass with the active endpoint computations shared.
 Pair bypass(Pair v,R b,int i){
    if(v.a.l>=b.h&&v.b.l>=b.h)return i>0?v:Pair{0,0,0};
    R x=cap(v.a,b),y=cap(v.b,b),a=bias(x,b,t,i),z=bias(y,b,t,i);
    R h=plus((1-t*mean(a,z)*(b-i*(x+y)))/mean(D(i*x,b,t),D(i*y,b,t)));
    if(i>0){a=big(v.a,a);z=big(v.b,z);}
    if(v.a.h>b.l||v.b.h>b.l)h=hull(h,i>0?R(1):R(0));
    R d=i*h*v.d;
    if(Dlt.l>0)d=meet(d,(z-a)/Dlt);
    return {a,z,d};
 }
 // Only ballots 5-7 contribute to this gain.
 Pair rec(Pair v,int k,int m){
   if(abs(m)+2+k>=8)return {0,0,0};
   R h=tail[k];
   if(min(v.a.l,v.b.l)>=h.h)return rec(v,k+1,m+1);
   Pair G={0,0,0};
   if(k>=2){
      G={gain(v.a,h),gain(v.b,h),0-v.d*slp(v.a,v.b,h)};
      if(k==4)return G;
   }
   R u=cap(v.a,h),z=cap(v.b,h);
   R p=prob(u,h,t,1),q=prob(z,h,t,1);
   R f=plus((2+t*(sq(h)-sq(u)-u*z-sq(z)))/(4*h));
   if(max(v.a.h,v.b.h)>h.l)f.l=0;
   R dp=v.d*f;
   if(Dlt.l>0)dp=meet(dp,(q-p)/Dlt);
   Pair A=rec(bypass(v,h,1),k+1,m+1),B=rec(bypass(v,h,-1),k+1,1-m);
   R old=blend(p,A.a,B.a),now=blend(q,A.b,B.b);
   R delta=meet(blend(p,A.d,B.d)+dp*(A.b-B.b),blend(q,A.d,B.d)+dp*(A.a-B.a));
   if(Dlt.l>0)delta=meet(delta,(now-old)/Dlt);
   return {G.a+old,G.b+now,G.d+delta};
 }
 I margin(Cube b){
    auto [h,x,z,c,d,e,T]=b;
    t=T;Dlt=1-x;high=true;
    tail[0]=z;tail[1]=1;tail[2]=c;tail[3]=d;tail[4]=e;
    R m(S/2,S/2);R t=cut(T*sq(h),0,S);
    R V=bias(m,x,t,1),U=bias(x/2,1,t,1),f=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
    R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
    R L=(1+1/x)*(8-t*(1+sq(x)))/32;
    R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
    R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
    R s=slope(sq(h*V),z),g=slope(sq(h*f),z);
    R u=right(t),v=right(x);
    R F=(1+x)/16*(1-u*(1+(1-u)*sq(v))/4);
    R G=sq(h)/2*(s*F-plus(s-g)*(1-Q)*DD*(f+a));
    check(4*z.l>=3*h.h); G=G+9*T/128*sq(sq(h))*(L*sq(plus(sq(V)-sq(a)))+Dlt*(P*sq((V+U)*DV)+(1-Q)*sq((a+f)*DD)));
    Pair A=rec({h*V,h*U,h*DV},0,2);
    Pair E=rec({h*f,h*a,h*DD},0,0);
    R D=meet(blend(P,A.d,E.d)+L*(E.a-A.a),blend(Q,A.d,E.d)+L*(E.b-A.b));
    return G.l+D.l;
 }
};

long long boxes;
int depth_max;
void verify(Cube b,int dep=0){
  auto &c=b[3],&d=b[4],&e=b[5];
  c.h=min(c.h,d.h);e.h=min(e.h,c.h);c.l=max(c.l,e.l);d.l=max(d.l,c.l);
  for(auto i:b)if(i.l>i.h)return;
  if(++boxes>40000000||dep>54){
    printf("[FAIL] %lld boxes, depth %d",boxes,dep);
    for(auto i:b)printf(" %.8g..%.8g",double(i.l)/S,double(i.h)/S);
    puts("");exit(1);
  }
  depth_max=max(depth_max,dep);
  if(Reversal{}.margin(b)>0)return;
  constexpr int W[]={6,9,5,7,7,1,4};
  int k=0;
  for(int j=1;j<7;j++)if(W[j]*(b[j].h-b[j].l)>W[k]*(b[k].h-b[k].l))k=j;
  I mid=(b[k].h+b[k].l)/2;
  check(b[k].l<mid&&mid<b[k].h);
  Cube a=b;a[k].h=b[k].l=mid;
  verify(a,dep+1);verify(b,dep+1);
}
void panel(int j){
  boxes=0;depth_max=0;
  verify({R(3*S/4,7*S/8),R(S/2,S),R(j*S/8,(j+1)*S/8),R(S/16,S),R(5*S/8,S),R(0,S),R(0,S)});
  printf("[PASS] z panel %d visits %lld maximum depth %d\n",j,boxes,depth_max);
  fflush(stdout);
}
}
#ifndef U7BCA_PROBE
int main(int argc,char**argv){
  if(argc==1){u7bca::panel(6);u7bca::panel(7);return 0;}
  if(argc!=2||!argv[1][0]||argv[1][1]||(argv[1][0]!='6'&&argv[1][0]!='7'))return 2;
  u7bca::panel(argv[1][0]-'0');
}
#endif
