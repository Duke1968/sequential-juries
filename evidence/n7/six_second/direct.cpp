// Closed charts for the remaining active second-place orders.
#define N7_SIX_COMPARISON_ONLY
#include "../six_positions/second.cpp"
bool contract(A&b){
 auto [x,z,w,c,d,t]=b;
 I s=kplus(x.l/2,S,t.h,false);
 if(z.h<s)return false;
 b[1].l=max(z.l,s);
 I v=kplus(up(x.h,2),S,t.l,true);
 b[2].l=max(b[2].l,kminus(v,b[1].l,t.l,false));
 if(b[2].l>b[2].h)return false;
 return true;
}
I visited=0;
void visit(A b,int depth=0){
 if(!contract(b))return;
 if(++visited>600000000||depth>=74){
    printf("[FAIL] %lld d%d",visited,depth);
    for(auto r:b)printf(" %.7f-%.7f",double(r.l)/S,double(r.h)/S);
    puts("");exit(1);
 }
 deep=max(deep,I(depth));
 if(ok(b))return;
 int weight[]={5,5,4,3,3,1},k=0;
 for(int i=1;i<6;i++)
    if(weight[i]*(b[i].h-b[i].l)>weight[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;
 check(b[k].l<mid);
 A a=b;a[k].h=b[k].l=mid;
 visit(a,depth+1);
 visit(b,depth+1);
}
void certify(int j,A b){
 visited=deep=0;
 visit(b);
 printf("[PASS] active comparison %d %lld visits depth %lld\n",j,visited,deep);
 fflush(stdout);
}
int main(){
 R u(0,S),v(5*S/6,S),m(S/2,up(5*S,6)),l(0,3*S/4),h(3*S/4,S);
 certify(1,{v,m,l,u,u,u});
 certify(2,{u,m,l,v,u,u});
 certify(3,{u,m,l,u,v,u});
 certify(4,{u,R(S/2,3*S/4),h,u,u,u});
 certify(5,{u,v,l,u,h,u});
 certify(6,{u,v,l,h,u,u});
}
