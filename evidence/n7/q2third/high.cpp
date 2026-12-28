#define Q2OPEN_PROBE
#include "../q2open/verify.cpp"
namespace sthigh {
I rotate_lower(B b){
 auto [x,y,w,c,d,e,t]=b;
 if(d.h<=S/256)d=e=0;
 R X(w.l,x.h),Y(x.l,y.h),H(y.l,S),M(w.l,S);
 auto g=qopen::Old{{X,Y,H,M,c,d},t,e}.go();
 return g.d[3].l-max({g.d[1].h,g.d[2].h,g.d[0].h});
}

I visits,maxdepth,ni,nc;
void go(B b,int level=0){
 auto &[x,y,w,c,d,e,t]=b;
 R &z0=w,&g=x;
 g.l=max(g.l,z0.l);y.l=max(y.l,g.l);c.l=max(c.l,z0.l);
 g.h=min(g.h,y.h);z0.h=min({z0.h,g.h,c.h});d.l=max(d.l,e.l);e.h=min(e.h,d.h);
 if(max({x.h,w.h,c.h})<=2*S/3)return;
 for(R v:b)if(v.h<v.l)return;
 if(++visits>2500000||level>=59){
   printf("[FAIL] guard %lld %d",visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 
 if(rotate_lower(b)>0){ni++;return;}
 qopen::dim=-1;
 if(level>=3&&qopen::test(b)){nc++;return;}
 const int wt[]={8,8,8,6,3,2,4};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(qopen::dim!=-1)k=qopen::dim;
 I mid=(b[k].l+b[k].h)/2;
 B a=b;a[k].h=b[k].l=mid;
 check(b[k].l>a[k].l&&b[k].h>b[k].l);
 go(a,level+1);go(b,level+1);
}
void panel(int j){
 visits=maxdepth=ni=nc=0;
 R h(S/2,S),T(0,S);
 I L[]={0,S/256,S/64,S/16,S/2};
 go({h,h,R(7*S/8,S),h,R(L[j],L[j+1]),R(0,L[j+1]),T});
 printf("[PASS] q2third high j%d visits %lld depth %lld rotate %lld centered %lld\n",j,visits,maxdepth,ni,nc);
 fflush(stdout);
}
}
#ifndef Q2THIRD_PROBE
int main(int argc,char **argv){
 check(argc==1||argc==2);
 int j=argc==1?0:std::atoi(argv[1]);check(j>=0&&j<=3);
 for(int b=j;b<=(argc==1?3:j);b++)sthigh::panel(b);
}
#endif
