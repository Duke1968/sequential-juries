#define V3ACB_PROBE
#include "../v3third/acb.cpp"
#include "suffix.hpp"
namespace trial {
using namespace lab;
using Id=std::array<int,6>;
// Coordinates x,y,w,b,c,e,t for order x,y,1,w,b,c,e (a below denotes b).
int dim;
I visits,cent,dep,dom;
bool trim(B&b){
 auto& [x,y,w,a,c,e,t]=b;
 auto sort=[](R &l,R &h){l.h=min(l.h,h.h);h.l=max(h.l,l.l);};
 for(int i:{0,1}){
 sort(w,x);sort(x,y);
 sort(e,a);sort(a,c);
 if(y.h<=2*S/3)return false;
 y.l=max(y.l,2*S/3);
 for(auto r:b)if(r.l>r.h)return false;
 }
 R m=km(half(x),y,t),u=plusK(m,1,t),v=km(m,1,t);
 if(u.l>=w.h)a.l=max(a.l,km(v,w,t).l);
 else if(w.l>=u.h)a.l=max(a.l,km(u,w,t).l);
 sort(a,c);
 return a.l<=a.h&&c.l<=c.h;
}
G old(B b){auto [x,y,w,a,c,e,t]=b;return Old{{x,y,1,w,a,c},t,e}.go();}
G rival(B b,Id id){
 return ex::Tree{{b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[id[4]]},b[6],b[id[5]]}.go();
}
// First vote positive by reflection, subsequent signs relative to the last.
bool sorting(B b){
 auto [x,y,w,a,c,e,t]=b;
 if(a.l<1)return false;
 R beta=lo(1,a/c),T=t*c*c;
 R q=half(x);
 R ans=0;
 for(int i:{1,-1}){
   R v=i>0?plusK(q,y,t):km(q,y,t);
   R pa=i>0?prob(q,y,t):1-prob(q,y,t);
   for(int j:{1,-1}){
     R u=j>0?plusK(v,1,t):km(v,1,t);
     if(u.l>=w.h)continue;
     R m=pa*(j>0?prob(v,1,t):1-prob(v,1,t));
     R p=prob(u,w,t);
     for(int k:{-1,1}){
       int g=1+k*(1+j*(1+i));
       if(g==4)continue;
       R v4=k>0?plusK(lo(u,w),w,t):km(u,w,t);
       if(v4.l>=c.h||(g==0&&v4.l>=a.h))continue;
       R r=lo(v4/c,1),h;
       if(g==0)h=vs::T(r,beta,T,lo(beta,e/c));
       else {
          if(beta.l>=S)continue;
          h=vs::F(r,beta,T,g<0?1:-1);
       }
       ans=ans+m*(k>0?p:1-p)*h;
     }
   }
 }
 return ans.l>0;
}
bool test(B b){
 dim=-1;
 if(sorting(b)){++dom;return true;}
 B p=b;
 for(auto &u:p)u=pt((u.l+u.h)/2);
 G o=old(p),O;bool ready=false;
 I best=-(1LL<<50);
 for(Id id:{Id{4,0,1,2,3,5},Id{2,0,1,4,3,5},Id{4,2,1,0,3,5},Id{7}}){
   G z=id[0]==7 ? old(B{p[2],p[1],p[0],p[3],p[4],p[5],p[6]}) : rival(p,id);
   I s=z.g.l-o.g.h;
   if(s<=0)continue;
   if(!ready){O=old(b);ready=true;}
   G F=id[0]==7 ? old(B{b[2],b[1],b[0],b[3],b[4],b[5],b[6]}) : rival(b,id);
   B lo={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},hi;
   if(id[0]==7)hi=B{F.d[3],F.d[1],F.d[0],F.d[4],F.d[5],F.de,F.t};
   else {
   hi[id[0]]=F.d[0];hi[id[1]]=F.d[1];hi[id[2]]=F.d[2];
   hi[id[3]]=F.d[4];hi[id[4]]=F.d[5];hi[id[5]]=F.de;hi[6]=F.t;
   }
   I loss=0;int who=-1;
   for(int k=0;k<7;k++){
      I fee=-((hi[k]-lo[k])*(b[k]-p[k])).l;
      s-=fee;if(fee>loss){loss=fee;who=k;}
   }
   if(s>0){++cent;return true;}
   if(s>best){best=s;dim=who;}
 }
 // Integrate the first-to-fourth exchange, including fourth-position clipping.
 if(b[0].h-b[2].l<=S/8){
   R W=hull(b[0],b[2]);
   auto G=old(B{W,b[1],W,b[3],b[4],b[5],b[6]});
   if(G.d[3].l>G.d[0].h)return true;
 }

 return false;
}

void visit(B b,I d=0){
 if(!trim(b))return;
 if(++visits>15000000||d>60){
  printf("[FAIL] %lld visits depth %lld",visits,d);
  for(auto v:b)printf(" %lld..%lld",v.l,v.h);
  puts("");std::exit(1);
 }
 dep=max(dep,d);
 if(d>=6&&test(b))return;
 const int wt[]={4,4,5,6,5,3,2};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(d>=6&&dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visit(a,d+1);visit(b,d+1);
}
}
#ifndef V3B0_PROBE
int main(int argc,char**argv){
 using namespace trial;
 check(argc==1||argc==2);
 int one=argc==2?std::atoi(argv[1]):8;
 check(8<=one&&one<=15);
 for(int j=argc==2?one:15;j>=one;--j){
   trial::visits=trial::cent=trial::dep=trial::dom=0;
   R hi(S/2,S),lo(S/16,S/2),u(0,S);
   B b={hi,hi,R(j*S/16,(j+1)*S/16),lo,lo,R(0,S/2),u};
   trial::visit(b);
   printf("[PASS] BCA %d/16 visits %lld depth %lld sort %lld centered %lld\n",j,trial::visits,trial::dep,trial::dom,trial::cent);
   fflush(stdout);
 }
}
#endif
