#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
#include <ctime>
namespace lowfour {
I band_visits,depth,resolved;
bool compare(B b){
 auto [x,y,z,c,d,e,t]=b;
 e.l=min(d.l,e.h);
 R seq[]={y,z,1,c,d,e};
 I u[]={y.h,z.h,S,c.h,d.h,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 B a=sorted7(b);
 A best={a[3],a[4],a[5],1,a[2],a[1]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=loss(half(x),1,0,seq,t);
 if(low>val||lower(best,t)>val)return true;
 return lower({a[2],a[4],a[5],1,a[3],a[1]},t)>val||lower({a[2],a[3],a[5],1,a[4],a[1]},t)>val;
}
template<bool refined=false>
void walk(B b,int dep=0){

 auto& [x,y,z,c,d,e,t]=b;
 d.l=max(d.l,e.l);e.h=min({e.h,d.h,up(7*c.h+8*d.h,15)});
 x.h=min(x.h,2*y.h);y.l=max(y.l,x.l/2);
 for(R a:b)if(a.l>a.h)return;
 I split=km(half(x),y,t).l;
 if(split>z.h)return;
 if constexpr(refined)z.l=max(z.l,split);
 if(++band_visits>180000000||dep>56){
    printf("[FAIL] visits%lld depth%d",band_visits,dep);
    for(auto a:b)printf(" %g:%g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 depth=max<I>(depth,dep);
 if(compare(b)){resolved++;return;}
 const int whole[]={4,5,6,4,3,2,1},piece[]={5,5,6,2,2,1,1};
 const int* w=refined?piece:whole; int k=0;
 for(int i=1;i<7;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B g=b;g[k].h=b[k].l=mid;walk<refined>(g,dep+1);walk<refined>(b,dep+1);
}
}
#ifndef N7_TOP_COMPONENTS_ONLY
int main(int argc,char**argv){
 using namespace lowfour;
 long first=0,last=9;
 if(argc==2){
   char* end=nullptr; first=strtol(argv[1],&end,10);
   if(end==argv[1]||*end||first<0||first>9)return 2;
   last=first;
 }else if(argc!=1)return 2;
 const R u(0,S/2),h(8*S/13,S),scale(0,S);
 for(int i=first;i<=last;i++){
   int j=i-2;
   bool divided=i>=2&&j%4==3;
   for(int p=0;p<(divided?8:1);p++){
     band_visits=lowfour::depth=resolved=0;
     if(i<2)walk({u,u,u,i?u:h,i?h:u,u,scale});
     else{
       R x((j%4)*S/8,(j%4+1)*S/8),z(j<4?0:3*S/8,j<4?3*S/8:S/2);
       if(divided){
         R y=p%2?R(3*S/4,S):R(8*S/13,3*S/4),c((p/2)*S/8,(p/2+1)*S/8);
         walk<true>({x,y,z,c,u,u,scale});
       }else walk({x,h,z,u,u,u,scale});
     }
     printf("[PASS] sector%d part%d visits%lld depth%lld resolved%lld\n",
            i,p,band_visits,lowfour::depth,resolved);
     fflush(stdout);
   }
 }
}
#endif
