#define V3REVERSE_PROBE
#include "../v3reverse/center.cpp"

namespace farq {
int side;
void visit(A a,int depth0=0) {
 using namespace vz;
 auto&[x,y,z,t,w,h]=a;
 if(side==0)z.l=max(z.l,x.l);else x.l=max(x.l,z.l);
 y.l=max({y.l,x.l,z.l+S/8});
 z.h=min(z.h,y.h-S/8);x.h=min(x.h,y.h);
 if(side==0)x.h=min(x.h,z.h);else z.h=min(z.h,x.h);
 for(R v:a)if(v.l>v.h)return;
 // w<=threshold uses conditional sorting.
 w.l=max(w.l,km(plusK(km(half(x),y,t),z,t),1,t).l);
 if(w.h<w.l)return;
 if(++n>3000000||depth0>55){
   printf("[FAIL] visits %lld depth %d",n,depth0);
   for(R v:a)printf(" %.6f~%.6f",double(v.l)/S,double(v.h)/S);
   puts("");exit(1);
 }
 I maxw=0;int weights[]={3,4,5,2,5,4};
 for(int i=0;i<6;i++){
   I width=weights[i]*(a[i].h-a[i].l);if(width>maxw){maxw=width;vz::split=i;}
 }
 A b=a;b[3]=1;
 if(pass(b,t)){accepted++;depth=max<I>(depth,depth0);return;}
 int j=vz::split;
 I old=a[j].h,m=(a[j].l+old)/2;
 check(m>a[j].l&&m<old);
 a[j].h=m;farq::visit(a,depth0+1);
 a[j]={m,old};farq::visit(a,depth0+1);
}
}
void use_q2late_side(int index){
 check(index==0||index==1);
 farq::side=index;vz::mode=0;
 vz::roles[0][0]=index?2:0;vz::roles[0][1]=index?0:2;
}
#ifndef Q2LATE_PROBE
int main(int argc,char**argv){
 using namespace vz;
 check(argc<=2);
 int first=argc>1?atoi(argv[1]):8,last=argc>1?first:15;
 check(first>=8&&last<=15);
 for(int index=0;index<2;index++){
  use_q2late_side(index);
 for(int j=first;j<=last;j++){
   n=accepted=depth=0;
   farq::visit({R(S/2,S),R(S/2,S),R(S/2,S),R(0,S),R(S/8,S/2),R(j*S/16,(j+1)*S/16)});
   printf("[PASS] q2late center s%d j%d visits %lld accepted %lld depth %lld\n",farq::side,j,n,accepted,depth);
   fflush(stdout);
 }
 }
}
#endif
