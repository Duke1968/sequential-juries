#define N7_FIRST_D_BELOW_HELPERS_ONLY
#include "../first_d_below/verify.cpp"
void dist(Box b,int dep=0){
 auto [x,y,H,t,c,d]=b;
 y.h=min(H.h,y.h);H.l=max(y.l,H.l);
 if(y.h<y.l||H.h<H.l)return;
 if(++nodes>3000000||dep>70){
 printf("[FAIL] visits%lld depth%d",nodes,dep);for(auto z:b)printf(" %.7g..%.7g",double(z.l)/S,double(z.h)/S);puts("");exit(1);}
 R v=bias(x/2,y,t,1),m=bias(x/2,y,t,-1),u=bias(v,H,t,1),s=bias(m,H,t,1),r=bias(s,1,t,-1);
 R product=ks(x/2,0-x/2,y,t,1)*ks(v,m,H,t,1)*ks(u,s,1,t,-1);
 if(r.l>=up(69*S,200)||8*69*x.h<100*r.l||product.l>=S/32){leaves++;deep=max<I>(dep,deep);return;}
 int k=0;
 for(int i=1;i<4;i++)if(b[i].h-b[i].l>b[k].h-b[k].l)k=i;
 I mid=(b[k].h+b[k].l)/2;check(mid>b[k].l);
 Box q=b;q[k].l=b[k].h=mid;
 dist(b,dep+1);dist(q,dep+1);
}
int main(){
 dist({R(0,S/2),R(S/2,S),R(8*S/13,S),R(0,S),0,0});
 printf("[PASS] distance visits%lld leaves%lld depth%lld\n",nodes,leaves,deep);
}
