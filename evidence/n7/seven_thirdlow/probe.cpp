#define N7_THIRDLOW_PROBE
#include "verify.cpp"
int main(){
 int id;
 while(scanf("%d",&id)==1) {
   if(id==-1){
      int m;
      if(scanf("%d",&m)!=1)return 1;
      R box[5];
      for(auto &r:box)if(scanf("%lld %lld",&r.l,&r.h)!=2)return 1;
      auto [v,c,d,e,t]=box;
      I u=trial::three<true>(v.l,c,d.h,e.h,t,m);
      I l=c.l>=d.l?trial::three<false>(v.h,c,d.l,e.l,t,m):0;
      printf("%lld %lld\n",l,u);
      continue;
   }
   bool rev=id%2==0;
   check(id>=0&&id<54);
   int j=id/6-(id>=36),k=id/2%3;
   R u(0,S),h=id<36?R(j*S/8,min((j+1)*S/8,up(2*S,3)))
                   :R(max(2*S/3,j*S/8),(j+1)*S/8);
   U7 a={rev?h:u,rev?u:h,R(S/8,S/2),u,u,u,u};
   U7 b;
   for(auto &r:b)if(scanf("%lld %lld",&r.l,&r.h)!=2)return 1;
   for(int depth=0;depth<40;depth++){
      check(trial::trim(a,k,rev));
      for(int i=0;i<7;i++)check(a[i].l<=b[i].l&&a[i].h>=b[i].h);
      int W[]={4,6,6,4,3,2,2},idx=0;
      for(int i=1;i<7;i++)if(W[i]*(a[i].h-a[i].l)>W[idx]*(a[idx].h-a[idx].l))idx=i;
      I m=(a[idx].l+a[idx].h)/2;
      if(b[idx].h<=m)a[idx].h=m;
      else a[idx].l=m;
   }
   for(int tag=0;tag<2;tag++){
      U7 z=tag?b:a;
      auto [x,y,w,c,d,e,t]=z;
      R r[]={w,c,d,e};trial::sortR(r);
      printf("%lld %lld %lld %lld\n",trial::pending(z),trial::inc(x,y,t,r[3]),trial::insert(x,y,t,r[3],r[2],r[1],r[0]),trial::insert(x,y,t,r[2],r[3],r[1],r[0]));
   }
 }
}
