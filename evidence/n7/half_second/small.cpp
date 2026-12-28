#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
I nVisit,nWin,nDeep,nGuard;
bool oldloses(B cube){
 auto [x,y,H,b,c,a,t]=cube;
 a.l=min(b.l,a.h);
 I u[]={y.h,H.h,S,b.h,c.h,a.h};
 I upper=up(x.h,4)+future(x.h/2,t.l,u,6);
 A best={b,c,H,1,0,0};
 I new4=lower(best,t,4);
 if(new4>upper)return true;
 R seq[]={y,H,1,b,c,a};
 upper-=loss(half(x),1,0,seq,t);
 return new4>upper||lower({x,c,H,1,b,y},t,5)>upper||lower({x,c,H,1,b,y},t)>upper;
}
void walk(B cube,int dep=0){
 auto&[x,y,H,b,c,a,t]=cube;
 x.h=min(x.h,y.h);y.l=max(y.l,x.l);
 b.l=max(b.l,S/2-up(H.h,4)-up(y.h,8));
 b.h=min(b.h,c.h);c.l=max(c.l,b.l);a.h=min(a.h,b.h);
 for(auto z:cube)if(z.l>z.h)return;
 if(++nVisit>nGuard||dep>58){
 printf("[FAIL] visits%lld depth%d",nVisit,dep);for(auto a:cube)printf(" %.5f:%.5f",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(oldloses(cube)){++nWin;nDeep=max<I>(nDeep,dep);return;}
 int w[]={1,2,6,5,6,1,1},k=0;
 for(int i=1;i<7;i++)if(w[i]*(cube[i].h-cube[i].l)>w[k]*(cube[k].h-cube[k].l))k=i;
 I mid=(cube[k].l+cube[k].h)/2;check(mid>cube[k].l);
 B g=cube;g[k].h=cube[k].l=mid;walk(g,dep+1);walk(cube,dep+1);
}
int main(){
 nGuard=100000;
 R xy(0,S/8),u(3*S/16,S/2);
 for(int j=9;j<=15;j++){
   nVisit=nWin=nDeep=0;
   R H(max(8*S/13,j*S/16),(j+1)*S/16);
   walk({xy,xy,H,u,u,R(0,S/2),R(0,S)});
   printf("[PASS] small slab%d visits%lld leaves%lld depth%lld\n",j,nVisit,nWin,nDeep);
 }
}
