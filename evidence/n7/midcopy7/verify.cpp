#define Q1OPEN_PROBE
#include "../q1open/verify.cpp"

namespace mid{
I seen,maxdepth,accepted,limit=3500000;
bool trim(B& b){
 auto& [x,y,z,t,c,d,e]=b;
 for(int i=0;i<2;i++){
  e.h=min({e.h,c.h,d.h});d.l=max(d.l,e.l);c.l=max(c.l,e.l);
  x.h=min(x.h,y.h);y.l=max(y.l,x.l);
  z.h=min(z.h,plusK(half(x),y,t).h);
  x.l=max(x.l,4*z.l-2*y.h);
  y.l=max(y.l,2*z.l-up(x.h,2));
  for(R v:b)if(v.l>v.h)return false;
 }
 return true;
}
void walk(B b,int dep=0){
 if(!trim(b))return;
 if(++seen>limit||dep>55){
   printf("[FAIL] count %lld depth %d",seen,dep);for(R v:b)printf(" %.6f~%.6f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 maxdepth=max<I>(maxdepth,dep);
 qq::dim=-1;
 if(dep>=4&&qq::test(b)){++accepted;return;}
 int weights[]={6,7,6,3,6,6,3};
 int k=0;
 for(int i=1;i<7;i++)if(weights[i]*(b[i].h-b[i].l)>weights[k]*(b[k].h-b[k].l))k=i;
 if(qq::dim>=0)k=qq::dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 walk(a,dep+1);walk(b,dep+1);
}
void panel(int m,int j){
 R hi(S/2,S),x(j*S/8,(j+1)*S/8),e(m*S/2,(m+1)*S/2);
 seen=maxdepth=accepted=0;
 walk({x,hi,R(S/2,3*S/4),R(0,S),hi,hi,e});
 printf("[PASS] m%d j%d visits %lld leaves %lld depth %lld\n",m,j,seen,accepted,maxdepth);
 fflush(stdout);
}
}
#ifndef MIDCOPY7_PROBE
int main(int argc,char**argv){
 check(argc==3);int m=atoi(argv[1]),j=atoi(argv[2]);
 check(0<=m&&m<=1&&4<=j&&j<=7);mid::panel(m,j);
}
#endif
