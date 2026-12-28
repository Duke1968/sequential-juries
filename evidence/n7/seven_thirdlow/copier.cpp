#define N7_THIRDLOW_PROBE
#include "verify.cpp"
namespace trial {
bool allowed(U7&a){
 auto& [x,y,w,c,d,e,t]=a;
 auto asc=[](R&L,R&H){L.h=min(L.h,H.h);H.l=max(L.l,H.l);};
 asc(e,d);asc(d,x);asc(x,y);asc(d,c);asc(e,d);
 for(R v:a)if(v.l>v.h)return false;
 c.h=min(c.h, plusK(plusK(half(x),y,t),1,t).h);
 if(c.l>c.h)return false;
 R s=km(plusK(half(x),y,t),1,t);
 d.l=max(d.l,km(s,c,t).l);
 return d.l<=d.h;
}
void evaluate(U7 a,int depth0=0){
 if(!allowed(a))return;
 depth=max<I>(depth,depth0);
 if(++nvis>200000000||depth0>55){puts("[FAIL] fourth copier guard");exit(1);}
 int r=accepts(a);
 if(r){by[r]++;return;}
 const int weights[]={3,5,0,6,3,2,2};
 int k=0;
 for(int i=1;i<7;i++)if(weights[i]*(a[i].h-a[i].l)>weights[k]*(a[k].h-a[k].l))k=i;
 I m=(a[k].l+a[k].h)/2;check(m>a[k].l);
 U7 upper=a;upper[k].l=a[k].h=m;
 evaluate(a,depth0+1);
 evaluate(upper,depth0+1);
}
}
int main(){
 using namespace trial;
 R u(0,S);
 evaluate({u,R(2*S/3,S),0,R(S/2,S),u,u,u});
 printf("[PASS] copier visits%lld depth%lld by",nvis,depth);
 for(int k=1;k<=6;k++)printf(" %lld",by[k]);
 puts("");
 return 0;
}
