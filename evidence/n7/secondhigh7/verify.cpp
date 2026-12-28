#define U7XY_PROBE
#include "../u7xy/verify.cpp"
#include "../v3b0/suffix.hpp"

namespace high{
using C6=std::array<R,6>;
// Per-branch lower bounds in 4/(M*(d-c)) units.
R score(C6 box){
 auto [x,y,z,b,d,t]=box;
 R c=b*d,theta=t*d*d;
 if(b.l>=S)return 0;
 R q=half(x);R cond[2];
 int n=0;
 for(int m:{2,0}){
    R v=m?plusK(q,y,t):km(q,y,t);
    R term[2];int o=0;
    for(int i:{1,-1}){
      R h=i>0?plusK(v,z,t):km(v,z,t);
      R values[2];int l=0;
      for(int j:{1,-1}){
         int g=1+j*(1+i*m);
         R r=j>0?plusK(h,1,t):km(h,1,t);
         R w=lo(1,r/d);
         R val=0;
         if(g==2&&r.h<d.l&&(theta*w*w).h<7*S/8)val=vs::F(w,b,theta,-1);
         if(g==0&&r.l<c.h&&(theta*w*w).h>2*S/3)return 0;
         if(g==-2)val=vs::F(w,b,theta,1);
         if(g==0&&r.l<c.h)val=vs::T(w,b,theta,b);
         values[l++]=pt(val.l);
      }
      term[o++]=mix(prob(h,1,t),values[0],values[1]);
    }
    cond[n++]=mix(prob(v,z,t),term[0],term[1]);
 }
 return mix(prob(q,y,t),cond[0],cond[1]);
}
}

namespace high{
// Coordinates x,y,z,b=c/d,d,t. Intersect x<y<z and c>1/2.
bool trim(C6&B){
 auto &[x,y,z,b,d,t]=B;
 x.h=min({x.h,y.h,z.h});y.h=min(y.h,z.h);
 z.l=max({z.l,x.l,y.l});y.l=max(x.l,y.l);
 if(x.l>=y.h||y.l>=z.h||b.l>=S)return false;
 d.l=max(d.l,S*S/2/b.h);
 b.l=max(b.l,S*S/2/d.h);
 for(R v:B)if(v.l>v.h)return false;
 return true;
}
const int wt[]={1,2,4,6,10,3};
I visits,maxdepth;
void walk(C6 b,int dep=0){
 if(!trim(b))return;
 if(++visits>75000000||dep>55){
   printf("[FAIL] secondhigh7 dep %d",dep);
   for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);
   puts("");exit(1);
 }
 maxdepth=max<I>(maxdepth,dep);
 if(score(b).l>0)return;
 int k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*wt[i]>(b[k].h-b[k].l)*wt[k])k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 C6 a=b;a[k].h=b[k].l=mid;
 walk(a,dep+1);walk(b,dep+1);
}
void panel(int j){
 R h(S/2,S),t(0,S),b(j*S/8,(j+1)*S/8);
 visits=maxdepth=0;
 walk({h,h,h,b,h,t});
 printf("[PASS] secondhigh7 j%d visits %lld max %lld\n",j,visits,maxdepth);
 fflush(stdout);
}
}
#ifndef SECONDHIGH7_PROBE
int main(int argc,char**argv){
 if(argc==1){for(int j:{7,6,5,4})high::panel(j);}
 else{
   check(argc==2);int j=atoi(argv[1]);
   check(4<=j&&j<=7);high::panel(j);
 }
}
#endif
