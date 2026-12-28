#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
namespace weak12{
I visits,maxdep,solved;
// Retain b for sorting. Only the last ability of the incumbent is raised.
bool compare(B b){
 auto [x,y,w,c,d,e,t]=b;
 e.l=min(d.l,e.h);
 R seq[]={y,1,w,c,d,e};
 I u[]={y.h,S,w.h,c.h,d.h,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 B a=sorted7(b);
 A best={a[3],a[4],a[5],1,a[2],a[1]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=loss(half(x),1,0,seq,t);
 if(low>val||lower(best,t)>val)return true;
 return lower({a[2],a[4],a[5],1,a[3],a[1]},t)>val||lower({a[2],a[3],a[5],1,a[4],a[1]},t)>val||lower({a[3],a[4],1,a[5],a[2],a[1]},t)>val;
}
constexpr I maxv=160000000;
void walk(B b,int dep=0){
 auto& [x,y,w,c,d,e,t]=b;
 d.l=max(d.l,e.l);e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 x.h=min({x.h,2*y.h,S-2*y.l});
 y.h=min(y.h,(S-x.l+1)/2);
 y.l=max(y.l,x.l/2);
 // The remaining high ability must exceed 2/3.
 I th=2*S/3;
 if(w.h<=th&&c.h<=th) d.l=max(d.l,th);
 if(w.h<=th&&d.h<=th) c.l=max(c.l,th);
 if(d.h<=th&&c.h<=th) w.l=max(w.l,th);
 // Otherwise either the exchange applies or a large tail voter is required.
 const I cap=5*S/8,top=7*S/8;
 if(c.h<=cap&&d.h<=cap)w.h=min(w.h,top);
 if(w.l>=top&&c.h<=cap&&d.h<=cap)return;
 if(w.l>=top&&c.h<=cap)d.l=max(d.l,cap);
 if(w.l>=top&&d.h<=cap)c.l=max(c.l,cap);
 if(c.h<=S/2&&d.h<=S/2)return;
 if(c.h<=S/2)d.l=max(d.l,S/2);
 if(d.h<=S/2)c.l=max(c.l,S/2);
 for(R a:b)if(a.l>a.h)return;
 if(++visits>maxv||dep>70){
    printf("[FAIL] visits%lld depth%d",visits,dep);
    for(auto a:b)printf(" %g:%g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 maxdep=max<I>(maxdep,dep);
 if(compare(b)){solved++;return;}
 const int wgt[]={1,2,10,6,4,1,1};int k=0;
 for(int i=1;i<7;i++)if(wgt[i]*(b[i].h-b[i].l)>wgt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B g=b;g[k].h=b[k].l=mid;
 walk(g,dep+1);walk(b,dep+1);
}
}
int main(){
 using namespace weak12;
 R weak(0,up(S,3)),u(0,S),h(S/2,S);
 walk({R(0,S/2),weak,h,u,u,u,u});
 printf("[PASS] strongest third, weak opening visits %lld depth %lld resolved %lld\n",visits,maxdep,solved);
}
