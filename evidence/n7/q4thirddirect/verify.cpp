#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"

namespace third_direct {
// Scores are in units of (rho-1/2)/M.
constexpr int cutoff=27, separation=1;
int chart;
I dip(I a){return mul(a,a);}
I upp(I a){return mulup(a,a);}
I mix(R p,I a,I b,bool hi){
 I q=(hi==(a>b))?p.h:p.l;
 return b+(hi?ceilq(q*(a-b),S):floorq(q*(a-b),S));
}
// Bounds on V*(h^2-V)*Phi_h(V), where V=v^2.
I integral(R v,R h,R t,bool hi){
 I v0=dip(v.l), v1=upp(v.h);
 I gap=max<I>(0,hi?upp(h.h)-v0:dip(h.l)-v1);
 I gmin=max<I>(0,dip(h.l)-v1),gmax=upp(h.h)-v0;
 if(!hi){
   I f=S-up(mulup(t.h,gmax)*S,4*S-mulup(t.h,v1));
   return mul(mul(v0,gap),f);
 }
 return mulup(mulup(v1,gap),S-mul(t.l,gmin)/4);
}
I err(R q,R h,R j,R t,bool hi){
 R p=prob(q,h,t);
 I base=integral(q,h,t,hi);
 return (hi?up(3*base,4):3*base/4)+mix(p,integral(plusK(q,h,t),j,t,hi),integral(km(q,h,t),j,t,hi),hi);
}
// Lower bound on the through-four difference by cancelling the t=0 terms.
I lead(R q,R y,R w,R s,R h,R t){
 auto f=[&](I z){return mul(S-z,12*z-4*S-4*upp(z)-9*upp(q.h));};
 I z=w.l;
 I v=z<=3*S/4?y.h:min(y.h,max(z,y.l));
 I base=min(f(w.l),f(w.h))-3*mulup(S-z,upp(v))+mul(z,max<I>(0,dip(v)-upp(z)));
 I e=err(q,y,1,t,false)-mulup(w.h,err(q,s,h,t,true));
 I a=base+4*floorq(e*(e>=0?t.l:t.h),S);
 auto copy=[&](R v){
   return mul(prob(v,1,t).l,dip(max<I>(0,plusK(v,1,t).l-w.h)));
 };
 a+=16*mix(prob(q,y,t),copy(plusK(q,y,t)),copy(km(q,y,t)),false);
 return floorq(a*S,64*(a>=0?w.h:w.l));
}
// Continuation after four with signed lead m of the current favorite.
I after(R v,int m,R a,R b,R c,R t,bool hi){
 if(v.l>=max({a.h,b.h,c.h}))return 0;
 auto gain=[&](R d,R z){return hi?gainup(d.h,z.l):g(d.l,z.h);};
 auto sixth=[&](R u){
    I y=gain(b,u);
    R p=prob(u,b,t);
    I z=gain(c,m?plusK(u,b,t):km(u,b,t));
    return y+(m?mix(p,z,0,hi):mix(p,0,z,hi));
 };
 I u=m>0?0:sixth(plusK(v,a,t));
 I d=m<0?0:sixth(km(v,a,t));
 I ans=gain(a,v)+mix(prob(v,a,t),u,d,hi);
 if(hi){I seq[]={a.h,b.h,c.h};ans=min(ans,future(v.l,t.l,seq,3));}
 return ans;
}
I tail(R q,R y,R z,R w,R a,R b,R c,R t,bool hi){
 auto fourth=[&](R v,int m){
   I A=m==3?0:after(plusK(v,w,t),1+m,a,b,c,t,hi);
   I B=v.l>=w.h?0:after(km(v,w,t),1-m,a,b,c,t,hi);
   return mix(prob(v,w,t),A,B,hi);
 };
 auto third=[&](R u,bool agree){
   I A=fourth(plusK(u,z,t),agree?3:1);
   I B=fourth(km(u,z,t),agree?-1:1);
   return mix(prob(u,z,t),A,B,hi);
 };
 return mix(prob(q,y,t),third(plusK(q,y,t),true),third(km(q,y,t),false),hi);
}
// Jensen and a lower curvature bound for prepending w to y.
I insert(R q,R y,R w,R t){
 I q2=upp(q.h),T=mulup(t.h,upp(y.h));
 I slope=(12*S-4*T+dip(T))/16;
 I gap=max<I>(0,dip(w.l)-q2);
 I lift=mul(gap,S-mulup(t.h,q2))/4;
 I fresh=mul(lift,slope+9*mul(t.l,2*dip(q.l)+lift)/64);
 auto cost=[&](R v){
    I u=gainup(w.h,plusK(v,1,t).l),d=gainup(w.h,km(v,1,t).l);
    return mix(prob(v,1,t),u,d,true);
 };
 return fresh/4-mix(prob(q,y,t),cost(plusK(q,y,t)),cost(km(q,y,t)),true);
}
I margin(B b){
 auto [x,y,w,a,c,d,t]=b;
 R q=half(x),s(min(y.l,w.l),min(y.h,w.h)),h(max(y.l,w.l),max(y.h,w.h));
 
 I base=lead(q,y,w,s,h,t);
 if(y.l>=w.h)base=max(base,insert(q,y,w,t));
 I old=tail(q,y,1,w,a,c,d,t,true);
 if(base>old)return base-old;
 I fresh=tail(q,s,h,1,c,d,a,t,false);
 return base+fresh-old;
}
bool contract(B &b){
 auto& [x,y,w,a,c,d,t]=b;
 a.h=min(a.h,d.h); d.l=max(d.l,a.l); d.h=min({d.h,c.h,up(7*a.h+8*c.h,15)}); c.l=max(c.l,d.l);
 if(chart==2){
   y.l=max(y.l,w.l+down(separation*S,32));
   w.h=min(w.h,y.h-down(separation*S,32));
 }
 I th=2*S/3;
 if(y.h<=th)w.l=max(w.l,th);
 if(w.h<=th)y.l=max(y.l,th);
 for(auto z:b)if(z.h<z.l)return false;
 R m=km(half(x),y,t),u=plusK(m,1,t),v=km(m,1,t);
 I bound=u.l>=w.h?km(v,w,t).l:km(u,w,t).l;
 a.l=max(a.l,bound);
 if(a.l>a.h)return false;
 return true;
}
I visits,maxdep,solved;
void visit(B b,int dep=0){
 if(!contract(b))return;
 if(++visits>100000000 || dep>70){
    printf("[FAIL] direct chart %d visits %lld depth %d\n",chart,visits,dep);
    std::exit(1);
 }
 maxdep=max<I>(maxdep,dep);
 if(margin(b)>0){solved++;return;}
 const int wt[]={3,5,6,4,3,2,1};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l);
 B g=b;g[k].h=b[k].l=mid;
 visit(g,dep+1);visit(b,dep+1);
}
}
#ifndef THIRD_DIRECT_PROBE
int main(){
 using namespace third_direct;
 R low(0,S/2),high(S/2,S),t(0,S);
 const R bands[]={R(S/2,3*S/4),R(3*S/4,up(cutoff*S,32)),R(down(cutoff*S,32),7*S/8)};
 for(chart=0;chart<3;chart++){
   visits=maxdep=solved=0;
   visit({low,high,bands[chart],low,low,low,t});
   printf("[PASS] third direct chart %d visits %lld leaves %lld depth %lld\n",chart,visits,solved,maxdep);
   fflush(stdout);
 }
}
#endif
