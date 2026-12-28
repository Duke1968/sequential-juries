#include "../six_positions/bounds.cpp"
bool copied;
bool contract(A&b){
 if(copied){auto [x,y,z,c,d,t]=b;

 I D=kplus(S/2,c.l,t.h,false);
 b[4].l=max(d.l,D);
 b[4].h=min(c.h,d.h);b[3].l=max(c.l,b[4].l);
 b[0].l=max(x.l,2*b[4].l/3);
 if(b[0].l>x.h||b[3].l>c.h||b[4].l>b[4].h)return false;
 return true;
}

 auto [x,y,z,c,d,t]=b;
 b[0].l=max(x.l,y.l);
 b[0].h=min(x.h,up(2*d.h,3));
 b[1].h=min(y.h,b[0].h);
 b[3].l=max(c.l,max(d.l,3*b[0].l/2));
 b[4].h=min(d.h,c.h);
 b[4].l=max(d.l,3*b[0].l/2);
 if(b[0].l>b[0].h||b[3].l>b[3].h||b[4].l>b[4].h)return false;
 return true;
}
bool compare(A b){
 auto [x,y,z,c,d,t]=b;
 A a{x,y,z,1,c,d};
 I un[]={y.h,z.h,S,c.h,d.h};
 I ub=up(x.h,4)+future(x.h/2,t.l,un,5);
 A s=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
    if(s[i].l>s[j].l)std::swap(s[i].l,s[j].l);
    if(s[i].h>s[j].h)std::swap(s[i].h,s[j].h);
 }
 A best={s[2],s[3],s[4],1,s[1],s[0]};
 I lo=lower(best,t,4);
 if(lo>ub)return true;
 ub-=correction(half(x),1,0,&a[1],t,false);
 return lo>ub||lower(best,t)>ub||lower({s[2],s[3],1,s[4],s[1],s[0]},t)>ub||lower({s[1],s[3],s[4],1,s[2],s[0]},t)>ub;
}
#ifndef FOURINC_BOUND_ONLY
I visited;
void visit(A b,int dep=0){
 if(!contract(b))return;
 if(++visited>100000000||dep>66){
    printf("[FAIL] unresolved n%lld d%d",visited,dep);
    for(R r:b)printf(" %.5f..%.5f",double(r.l)/S,double(r.h)/S);
    puts("");exit(1);
 }
 deep=max<I>(deep,dep);
 if(compare(b))return;
 int w[]={4,2,6,5,4,1},k=0;
 for(int i=1;i<6;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].h+b[k].l)/2;check(m>b[k].l);
 A a=b;a[k].h=b[k].l=m;visit(a,dep+1);visit(b,dep+1);
}
int main(){
 R u(0,S);
 visit({u,u,u,R(S/2,S),u,u});
 printf("[PASS] d>=3x/2, %lld visits depth %lld\n",visited,deep);
 visited=deep=0;
 copied=true;
 // y reduced to 0. It always copies in the old order.
 visit({u,R(0),u,R(S/2,S),u,u});
 printf("[PASS] copied second, %lld visits depth %lld\n",visited,deep);
}
#endif
