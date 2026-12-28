#include "bounds.cpp"
#ifndef N7_SIX_COMPARISON_ONLY
bool contract(A&b){
 auto [x,z,w,c,d,t]=b;
 I r=kplus(up(x.h,2),S,t.l,true),s=kminus(up(x.h,2),S,t.l,false);
 if(z.h<s||z.l>r)return false;
 b[1]=R(max(z.l,s),min(z.h,r));
 I cap=5*S/6;
 int k=-1;
 for(int i:{0,2,3,4})if(b[i].h>=cap){
    if(k>=0)return true;
    k=i;
 }
 if(k<0)return false;
 b[k].l=max(b[k].l,cap);return true;
}
#endif
bool ok(A b){
 auto [x,z,w,e,f,t]=b;
 A a{x,1,z,w,e,f};
 I u[]={S,z.h,w.h,e.h,f.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,5);
 A c=a;

 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
  if(c[i].l>c[j].l)std::swap(c[i].l,c[j].l);
  if(c[i].h>c[j].h)std::swap(c[i].h,c[j].h);
 }
 A best={c[2],c[3],c[4],1,c[1],c[0]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=correction(half(x),1,0,&a[1],t,false);
 if(low>val||lower(best,t)>val)return true;
 return lower({c[2],c[3],1,c[4],c[1],c[0]},t)>val||lower({c[1],c[3],c[4],1,c[2],c[0]},t)>val;
}
#ifndef N7_SIX_COMPARISON_ONLY
I calls=0,md=0;
void run(A b,int dep=0){
 if(!contract(b))return;
 if(++calls>78000000||dep>78){
    printf("[FAIL] n%lld d%lld",calls,md);for(auto u:b)printf(" %.5f:%.5f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 md=max<I>(md,dep);
 if(ok(b))return;
 int w[]={5,3,5,2,2,1},k=0;
 for(int i=1;i<6;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 A c=b;c[k].h=b[k].l=m;run(c,dep+1);run(b,dep+1);
}
int main(){
 R a(0,3*S/8),v(0,S);
 run({v,R(S/4,3*S/4),v,v,v,v});
 printf("[PASS] second low %lld nodes depth %lld\n",calls,md);
}
#endif
