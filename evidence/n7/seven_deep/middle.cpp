#define N7_DEEP_TEST
#include "verify.cpp"
bool reduce(B&b){
 auto [x,z,w,c,d,a,t]=b;
 I s=kplus(x.l/2,S,t.h,false)+S/16;
 if(z.h<s||a.l>d.h)return false;
 b[1].l=max(z.l,s);
 I U=kplus(up(x.h,2),S,t.l,true);
 b[2].l=max(w.l,kminus(U,b[1].l,t.l,false));
 b[5].h=min(a.h,d.h);
 b[4].l=max(d.l,a.l);
 return b[2].l<=b[2].h;
}
void visit(B b,const int (&w)[7],int dep=0){
 if(!reduce(b))return;
 if(++calls>140000000||dep>76){
    printf("[FAIL] n%lld d%lld",calls,md);for(auto u:b)printf(" %.5f:%.5f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 md=max<I>(md,dep);
 if(ok7(b))return;
 int k=0;
 for(int i=1;i<7;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 B c=b;c[k].h=b[k].l=m;visit(c,w,dep+1);visit(b,w,dep+1);
}

int main(){
 R a(0,up(5*S,6)),b(5*S/6,S),z(9*S/16,up(5*S,6)),u(0,S),l(0,up(5*S,6));
 for(int j:{0,4,3}){
    B box={a,z,l,u,u,u,u};box[j]=b;
    calls=md=0;
    visit(box,{5,6,5,3,3,1,2});
    printf("[PASS] middle chart %d, %lld visits depth %lld\n",j,calls,md);fflush(stdout);
 }
 calls=md=0;
 R v(0,7*S/8);
 visit({b,z,v,v,v,v,u},{7,6,4,2,2,1,1});
 printf("[PASS] large opening chart, %lld visits depth %lld\n",calls,md);
}
