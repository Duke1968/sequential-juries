#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
#include <ctime>
namespace lowfour {
I band_visits,depth,resolved;
bool compare(B b){
 auto [x,y,z,c,d,e,t]=b;
 e.l=min(d.l,e.h);
 R seq[]={y,1,z,c,d,e};
 I u[]={y.h,S,z.h,c.h,d.h,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 B a=sorted7(b);
 A best={a[3],a[4],a[5],1,a[2],a[1]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=loss(half(x),1,0,seq,t);
 if(low>val||lower(best,t)>val)return true;
 return lower({a[2],a[4],a[5],1,a[3],a[1]},t)>val||lower({a[2],a[3],a[5],1,a[4],a[1]},t)>val;
}
void walk(B b,int dep=0){

 auto& [x,y,z,c,d,e,t]=b;
 d.l=max(d.l,e.l);e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 x.l=max(x.l,21*S/16-2*y.h);y.l=max(y.l,21*S/32-up(x.h,2));
 for(R a:b)if(a.l>a.h)return;
 if(plusK(half(x),y,t).h<21*S/64)return;
 if(++band_visits>40000000||dep>56){
    printf("[FAIL] visits%lld depth%d",band_visits,dep);
    for(auto a:b)printf(" %g:%g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 depth=max<I>(depth,dep);
 if(compare(b)){resolved++;return;}
 int w[]={4,5,6,4,3,2,1},k=0;
 for(int i=1;i<7;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B g=b;g[k].h=b[k].l=mid;walk(g,dep+1);walk(b,dep+1);
}
}
int main(){
 using namespace lowfour;
 R u(0,S/2);
 walk({u,u,R(2*S/3,11*S/16),u,u,u,R(0,S)});
 printf("[PASS] visits%lld depth%lld resolved%lld cpu%.1f\n",band_visits,depth,resolved,double(clock())/CLOCKS_PER_SEC);
}
