#define U7XY_PROBE
#include "../u7xy/verify.cpp"
namespace ext{
using Box=std::array<R,6>;
int m,dim,side;
R target(){
 return pt(m?S/16:-13*S/128);
}
uw::G g(Box a,bool sw){
 auto [v,z,h,c,e,t]=a;
 R H=sw?h:z,D=sw?z:h;
 return ex::Tree{{0,0,H,1,c,D},t,e}.get(v,2,m);
}
bool test(Box b){
 auto [v,z,h,c,e,t]=b;
 R tg=target(),L(z.l,h.h);
 if(h.h-z.l<=S/6){
    auto a=g({v,L,L,c,e,t},false);
    if(a.d[2].l-a.d[5].h>tg.h)return true;
 }
 if(h.l<=z.h)return false;
 Box p=b;for(auto&x:p)x=pt((x.l+x.h)/2);
 I diff=(g(p,true).g-g(p,false).g-tg*(p[2]-p[1])).l;
 if(diff<=0)return false;
 auto A=g(b,false),B=g(b,true);
 Box d={B.v-A.v,B.d[5]-A.d[2]+tg,B.d[2]-A.d[5]-tg,B.d[4]-A.d[4],B.de-A.de,B.t-A.t};
 I top=0;
 for(int i=0;i<6;i++){
   I cost=-(d[i]*(b[i]-p[i])).l;diff-=cost;
   if(cost>top&&b[i].h-b[i].l>1)dim=i,top=cost;
 }
 return diff>0;
}

I n,dep;
void go(Box b,int d0=0){
 auto &[v,z,h,c,e,t]=b;
 h.l=max(h.l,z.l);z.h=min(z.h,h.h);
 if(side){
   c.l=max(c.l,h.l);h.h=min(h.h,c.h);e.h=min(e.h,h.h);h.l=max(e.l,h.l);
 }else{
   h.l=max(h.l,c.l);c.h=min(c.h,h.h);e.h=min(e.h,c.h);c.l=max(c.l,e.l);
 }
 if(m){
   v.h=min(v.h,plusK(half(z),z,t).h);
   z.l=max(z.l,4*v.l/3);
 }else v.h=min(v.h,km(pt(S/4),z,t).h);
 for(auto a:b)if(a.h<a.l)return;
 n++;dep=max<I>(dep,d0);
 if(n>20000000||d0>=55){
  printf("[FAIL] guard %lld depth%d",n,d0);for(auto a:b)printf(" %.4f-%.4f",a.l/double(S),a.h/double(S));puts("");exit(1);
 }
 dim=-1;if(d0>=4&&test(b))return;
 int wt[]={5,6,6,5,2,3},k=0;
 for(int i=1;i<6;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Box a=b;a[k].h=b[k].l=mid;
 go(a,d0+1);go(b,d0+1);
}
void run(int i,int mm){
 n=dep=0;
 R hi(S/2,S);
 side=mm/2;m=mm%2?2:0;
 go({m?R(4*S/11,3*S/4):R(S/8,4*S/9+1),R(i*S/8,(i+1)*S/8),hi,hi,R(0,S),R(0,S)});
 printf("[PASS] side%d m%d z%d nodes %lld depth %lld\n",side,m,i,n,dep);fflush(stdout);
}
}
#ifndef PUSH_SIX_PROBE
int main(int argc,char**argv){
 if(argc==1)for(int j=0;j<4;j++)for(int i=4;i<8;i++)ext::run(i,j);
 else {
  check(argc==3);
  int panel=atoi(argv[1]),kind=atoi(argv[2]);
  check(panel>=4&&panel<8&&kind>=0&&kind<=3);
  ext::run(panel,kind);
 }
}
#endif
