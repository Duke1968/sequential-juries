#include "bounds.cpp"
bool contract(A&b){
 R&x=b[0];R&y=b[1];R t=b[5];
 y.l=max(y.l,3*x.l/4);x.h=min(x.h,up(4*y.h,3));
 I r=3*S/16;
 I sum=mulup(r,2*S+mulup(t.h,up(y.h*y.h,4*S)));
 x.h=min(x.h,2*(sum-y.l));y.h=min(y.h,sum-x.l/2);
 if(x.h<x.l||y.h<y.l||x.l>2*y.h)return false;
 if(kplus(x.l/2,y.l,t.h,false)>r)return false;
 if(6*p(x.l/2,y.h,t.l,false)>5*S)return false;
 I c=5*S/6;
 for(int i=2;i<5;i++)if(b[i].h>=c){
    if(b[i==2?3:2].h<c&&b[i==4?3:4].h<c)b[i].l=max(b[i].l,c);
    return true;
 }
 return false;
}
bool ok(A b){
 auto [x,y,z,w,e,t]=b;
 A a{x,y,z,w,1,e};
 I u[]={y.h,z.h,w.h,S,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,5);
 A c=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
  if(c[i].l>c[j].l)std::swap(c[i].l,c[j].l);
  if(c[i].h>c[j].h)std::swap(c[i].h,c[j].h);
 }
 A best={c[2],c[3],c[4],1,c[1],c[0]};
 I low=lower(best,t,5);
 if(low>val)return true;
 val-=correction(half(x),1,0,&a[1],t,false);
 if(low>val||lower(best,t)>val)return true;
 return lower({c[2],c[3],1,c[4],c[1],c[0]},t)>val;
}
I calls=0,md=0;
void run(A b,int dep=0){
 if(!contract(b))return;
 if(++calls>5000000||dep>78){
    printf("[FAIL] n%lld d%lld",calls,md);for(auto u:b)printf(" %.5f:%.5f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 md=max<I>(md,dep);
 if(ok(b))return;
 int w[]={2,3,5,6,5,1},k=0;
 for(int i=1;i<6;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 A c=b;c[k].h=b[k].l=m;run(c,dep+1);run(b,dep+1);
}
int main(){
 R a(0,3*S/8),v(0,S);
 run({a,a,v,R(3*S/8,S),v,v});
 printf("[PASS] fifth residual %lld nodes depth %lld\n",calls,md);
}
