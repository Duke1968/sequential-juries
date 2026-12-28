#define THIRD_DIRECT_PROBE
#include "../q4thirddirect/verify.cpp"

namespace lower_w{
using namespace third_direct;
bool tcomp(B b){
 auto [x,y,w,c,d,e,t]=b;
 R q=half(x),s(min(y.l,w.l),min(y.h,w.h)),h(max(y.l,w.l),max(y.h,w.h));
 I base=third_direct::lead(q,y,w,s,h,t);
 if(y.l>=w.h)base=max(base,third_direct::insert(q,y,w,t));
 auto hi=[](R z){return R(z.h,z.h);};
 auto lo=[](R z){return R(z.l,z.l);};
 R C=hi(c),D=hi(d),A=hi(e);
 I sec=third_direct::tail(q,y,1,w,C,D,A,t,true);
 I fresh=0;
 if(base<=sec)
    fresh=third_direct::tail(q,s,h,1,lo(c),lo(d),lo(e),t,false);

 return base+fresh>sec;
}
// Same stopped bounds and rivals as third_pair, on the 2^26 grid.
bool direct_tail(B b){
 auto [x,y,w,c,d,e,t]=b;
 B a=sorted7(B{x,y,w,c,d,e,t});
 c.l=c.h;d.l=d.h;e.l=e.h;
 R seq[]={y,1,w,c,d,e};
 I u[]={y.h,S,w.h,c.h,d.h,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 A best={a[3],a[4],a[5],1,a[2],a[1]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=loss(half(x),1,0,seq,t);
 if(low>val||lower(best,t)>val)return true;
 return lower({a[2],a[4],a[5],1,a[3],a[1]},t)>val||lower({a[2],a[3],a[5],1,a[4],a[1]},t)>val||lower({a[3],a[4],1,a[5],a[2],a[1]},t)>val;
}
I nodes8,accepts,depth8,direct8;
void sweep(B b,int dep=0){
 auto&[x,y,w,c,d,e,t]=b;
 e.h=min(e.h,d.h);d.l=max(d.l,e.l);
 if(max({y.h,w.h,c.h})<=2*S/3)return;
 if(c.h<=2*S/3&&w.h<=2*S/3)y.l=max(y.l,2*S/3);
 if(c.h<=2*S/3&&y.h<=2*S/3)w.l=max(w.l,2*S/3);
 if(w.h<=2*S/3&&y.h<=2*S/3)c.l=max(c.l,2*S/3);
 for(auto p:b)if(p.l>p.h)return;
 if(++nodes8>110000000||dep>=65){
    printf("[FAIL] depth %d visits %lld",dep,nodes8);
    for(R a:b)printf(" %.5f:%.5f",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 depth8=max<I>(depth8,dep);
 if(direct_tail(b)){++direct8;return;}
 if(tcomp(b)){++accepts;return;}
 int wt[]={4,6,6,5,2,1,1},k=0;
 for(int r=1;r<7;r++)if((b[r].h-b[r].l)*wt[r]>(b[k].h-b[k].l)*wt[k])k=r;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 B g=b;g[k].h=b[k].l=m;sweep(g,dep+1);sweep(b,dep+1);
}
}
#ifndef LOW8_PROBE
int main(){
 using namespace lower_w;
 R L(0,S/2),H(S/2,S);
 for(int j:{0,1}){
   R z=j?R(3*S/4,13*S/16):R(S/2,3*S/4);
   nodes8=accepts=depth8=direct8=0;
   sweep({L,H,z,H,L,L,R(0,S)});
   printf("[PASS] low %d visits %lld direct %lld alternative %lld depth %lld\n",j,nodes8,direct8,accepts,depth8);
   fflush(stdout);
 }
}
#endif
