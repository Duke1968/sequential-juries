#define U7XY_PROBE
#include "../u7xy/verify.cpp"
namespace copied{
using namespace ex;
I visits,dc,cc,depth;
bool cut(Arr &p){
 auto &[x,y,z,t,c,d,e]=p;
 auto sort=[](R&a,R&b){a.h=min(a.h,b.h);b.l=max(b.l,a.l);};
 for(int i=0;i<2;i++){
  if(mode&2){sort(z,x);sort(x,y);}else{sort(x,z);sort(z,y);}
  sort(p[5-bca],p[4+bca]);
  for(auto a:p)if(a.l>a.h)return false;
  z.h=min(z.h,plusK(half(x),y,t).h);
  if(z.l>z.h)return false;
 }
 return true;
}
void visit(Arr p,int dep=0){
 if(!cut(p))return;
 if(++visits>5000000||dep>60){printf("[FAIL] visits%lld dep%d",visits,dep);for(auto r:p)printf(" %.5f..%.5f",double(r.l)/S,double(r.h)/S);puts("");exit(1);}
 depth=max<I>(depth,dep);
 auto [x,y,z,t,c,d,e]=p;
 A a{x,y,z,1,c,d};
 Ind id{mode&2?2:0,mode&2?0:2,1,3,4+bca,5-bca};
 if(uw::direct(a,place(a,id),p[5-bca],t)){++dc;return;}
 dim=-1;
 if(dep>4&&(!bca||d.l>=S/1024)&&centeredTest(a,t,id)){++cc;return;}
 int k=dim;
 if(k<0){
   const int wt[]={5,6,7,2,5,4,1};
   k=0;for(int j=1;j<7;j++)if(wt[j]*(p[j].h-p[j].l)>wt[k]*(p[k].h-p[k].l))k=j;
 }
 I mid=(p[k].l+p[k].h)/2;check(mid>p[k].l);
 Arr b=p;p[k].h=b[k].l=mid;
 visit(p,dep+1);visit(b,dep+1);
}
void slab(int m){
 init(m);
 R hi(S/2,S),lo(0,S/2);
 visits=dc=cc=depth=0;
 visit({hi,R(8*S/13,S),hi,R(0,S),lo,lo,0});
 printf("[PASS] copy%d visits%lld direct%lld center%lld depth%lld\n",m,visits,dc,cc,depth);fflush(stdout);
}
}
int main(){
 for(int i=0;i<4;i++)copied::slab(i);
}
