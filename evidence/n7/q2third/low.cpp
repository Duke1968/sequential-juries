#define Q2OPEN_PROBE
#include "../q2open/verify.cpp"
namespace stlow {
int mode;

I visits,maxdepth,nc;
void go(B b,int level=0){
 auto &[x,y,w,c,d,e,t]=b;
 R &z0=mode?w:x,&g=mode?x:w;
 g.l=max(g.l,z0.l);y.l=max(y.l,g.l);c.l=max(c.l,z0.l);
 g.h=min(g.h,y.h);z0.h=min({z0.h,g.h,c.h});d.l=max(d.l,e.l);e.h=min(e.h,d.h);
 if(max(y.h,c.h)<=2*S/3)return;
 for(R v:b)if(v.h<v.l)return;
 if(++visits>6000000||level>=59){
   printf("[FAIL] guard %lld %d",visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 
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
void panel(int i,int j){
 mode=i;visits=maxdepth=nc=0;
 R h(S/2,S),l(0,S/2),T(0,S),Z(j*S/8,(j+1)*S/8);
 go({h,h,Z,h,R(0,S/16),R(0,S/16),T});
 go({h,h,Z,h,R(S/16,S/2),l,T});
 printf("[PASS] q2third low m%d w%d visits %lld depth %lld centered %lld\n",i,j,visits,maxdepth,nc);
 fflush(stdout);
}
}
int main(int argc,char **argv){
 check(argc==1||argc==3);
 int i=argc==1?0:std::atoi(argv[1]),j=argc==1?4:std::atoi(argv[2]);
 check(i>=0&&i<=1&&j>=4&&j<=6);
 for(int a=i;a<=(argc==1?1:i);a++)
   for(int b=j;b<=(argc==1?6:j);b++)stlow::panel(a,b);
}
