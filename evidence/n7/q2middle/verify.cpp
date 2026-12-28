#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <ctime>
namespace flips {
#define V3FRONT_PROBE
#include "../v3front/active.cpp"
}
#define U7XY_PROBE
#include "../u7xy/verify.cpp"
namespace ex{
// Derivative slots follow incumbent positions. Slot 3 is t in both trees.
G freshTree(A a,R t,R e,Ind id){
 auto u=Tree{place(a,id),t,e}.go();
 G v=u;for(int j=0;j<6;j++)v.d[id[j]]=u.d[j];return v;
}
bool centerY(Arr p){
 auto [x,y,z,t,c,d,e]=p;
 A a{x,y,z,1,c,d},u;
 for(int j=0;j<6;j++)u[j]=pt((a[j].l+a[j].h)/2);
 R T=pt((t.l+t.h)/2),E=pt((e.l+e.h)/2);
 G o=Tree{u,T,E}.go(),O;bool ready=false;
 int k[4]={1,2,4,5};
 std::sort(k,k+4,[&](int l,int r){return u[l].l==u[r].l ? l<r : u[l].l<u[r].l;});
 I best=-(1LL<<45);
 for(Ind id:{Ind{0,2,1,3,4,5},Ind{k[0],k[2],k[3],3,k[1],0},Ind{k[1],k[2],k[3],3,k[0],0},Ind{k[0],k[1],k[3],3,k[2],0}}){
    bool omit=id[0]&&x.l<S/16;
    G z0=freshTree(u,T,omit?0:E,id);
    I margin=z0.g.l-o.g.h;
    if(margin<=0)continue;
    if(!ready){O=Tree{a,t,e}.go();ready=true;}
    G G1=freshTree(a,t,omit?0:e,id);
    I last=0;int who=-1;
    for(int j=0;j<7;j++){
       R grad=j==6?G1.de-O.de:G1.d[j]-O.d[j];
       R range=j==6?e-E:j==3?t-T:a[j]-u[j];
       I loss=-(grad*range).l; margin-=loss;
       if(loss>last){last=loss;who=j;}
    }
    if(margin>0)return true;
    if(margin>best){best=margin;dim=who;}
 }
 return false;
}
bool activeY(Arr p){
 static_assert(S==4*flips::S);
 auto [x,y,z,t,c,d,e]=p;
 if(z.l<plusK(half(x),y,t).h)return false;
 R j=half(x)/y,r=lo(1,z/y);
 auto cv=[](R a){return flips::R(a.l/4,up(a.h,4));};
 return flips::front::Exchange{}.margin({cv(j),cv(y),cv(r),cv(c),cv(d),cv(e),cv(t)})>0;
}
I swaps;
void goY(Arr p,int dep=0){
 p[2].h=min(p[1].h,p[2].h);p[1].l=max(p[1].l,p[2].l);
 if(p[1].l>p[1].h||p[2].l>p[2].h)return;
 if(++n>25000000||dep>56){
   printf("[FAIL] limit %lld depth %d\n",n,dep);
   exit(1);
 }
 maxdep=max(maxdep,I(dep));
 if(activeY(p)){++swaps;return;}
 dim=-1;
 if(dep>4&&centerY(p)){++centered;return;}
 int k=dim;
 if(k<0){
   const int wt[]={5,7,7,3,5,4,1};
   k=0;for(int j=1;j<7;j++)if(wt[j]*(p[j].h-p[j].l)>wt[k]*(p[k].h-p[k].l))k=j;
 }
 I mid=(p[k].l+p[k].h)/2;check(mid>p[k].l&&mid<p[k].h);
 Arr b=p;p[k].h=b[k].l=mid;
 goY(b,dep+1);goY(p,dep+1);
}
void workY(int j){
 R high(S/2,S),v(0,S),l(0,S/2);
 n=swaps=centered=maxdep=0;
 goY({l,R(j*S/8,(j+1)*S/8),high,v,high,high,l});
 printf("[PASS] q2 y%d visits %lld swap %lld center %lld depth %lld\n",j,n,swaps,centered,maxdep);
 fflush(stdout);
}
}
#ifndef Q2MID_PROBE
int main(int argc,char**argv){
 check(argc<=2);
 int i=argc==2?atoi(argv[1]):4;
 check(4<=i&&i<=7);
 for(int j=i;j<=(argc==2?i:7);j++)ex::workY(j);
}
#endif
