#define V3ACB_PROBE
#include "../v3third/acb.cpp"
#include "../v3b0/suffix.hpp"
namespace midfour {
using lab::Old;
using uw::G;
using Id=std::array<int,6>;
int dim;
I visits,cent,dep,dom;
bool trim(B&b){
 auto& [x,y,w,a,c,e,t]=b;
 auto sort=[](R &l,R &h){l.h=min(l.h,h.h);h.l=max(h.l,l.l);};
 for(int i:{0,1}){
 sort(x,w);sort(w,y);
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
bool use_swap=false;
bool swap24(B b){
 auto [x,y,w,a,c,e,t]=b;
 R W=hull(w,y);
 auto d=Old{{x,W,1,W,a,c},t,e}.go();
 return d.d[3].l>d.d[1].h;
}
bool test(B b){
 dim=-1;
 if(sorting(b)){++dom;return true;}
 if(b[3].l<S/64)return false;
 B p=b;
 for(auto &u:p)u=pt((u.l+u.h)/2);
 G o=old(p),O;bool ready=false;

 I best=-(1LL<<50);
 for(Id id:{Id{4,0,1,2,3,5},Id{0,2,1,4,3,5},Id{4,2,1,0,3,5}}){
   G z=rival(p,id);I s=z.g.l-o.g.h;
   if(s<=0)continue;
   if(!ready){O=old(b);ready=true;}
   G F=rival(b,id);
   B lo={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},hi;
   hi[id[0]]=F.d[0];hi[id[1]]=F.d[1];hi[id[2]]=F.d[2];
   hi[id[3]]=F.d[4];hi[id[4]]=F.d[5];hi[id[5]]=F.de;hi[6]=F.t;
   I loss=0;int who=-1;
   for(int k=0;k<7;k++){
      I fee=-((hi[k]-lo[k])*(b[k]-p[k])).l;
      s-=fee;if(fee>loss){loss=fee;who=k;}
   }
   if(s>0){++cent;return true;}
   if(s>best){best=s;dim=who;}
 }
 if(use_swap && swap24(b)){dom++;return true;}
 return false;
}
void visit(B b,int d=0){
 if(!trim(b))return;
 if(++visits>14000000||d>58){
    printf("[FAIL] boxes %lld depth %d",visits,d);
    for(auto i:b)printf(" %.6f..%.6f",double(i.l)/S,double(i.h)/S);
    puts("");exit(1);
 }
 dep=max<I>(d,dep);
 if(test(b))return;
 const int wt[]={4,4,5,6,5,3,2};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visit(a,d+1);visit(b,d+1);
}
void panel(int j){
 visits=cent=dom=dep=0;
 R hi(S/2,S),lo(0,S/2),u(0,S),b(S/16,S/2);
 visit({hi,hi,R(j*S/16,j==13?27*S/32:(j+1)*S/16),b,b,lo,u});
 printf("[PASS] 3564120 slab %d visits %lld depth %lld center %lld sort %lld\n",j,visits,dep,cent,dom);
 fflush(stdout);
}
void upper(int j,int k){
 use_swap=true;
 visits=cent=dom=dep=0;
 R hi(S/2,S),lo(0,S/2),u(k*S/16,(k+2)*S/16),b(S/16,S/2);
 visit({hi,hi,R(j==13?27*S/32:j*S/16,(j+1)*S/16),b,b,lo,u});
 printf("[PASS] 3564120 slab %d t %d visits %lld depth %lld center %lld sort or swap %lld\n",j,k,visits,dep,cent,dom);
 fflush(stdout);
}
}
#ifndef BCA1_PROBE
int main(int argc,char**argv){
 if(argc==3){
   int j=atoi(argv[1]),k=atoi(argv[2]);
   check(13<=j&&j<=15&&k>=4&&k<=14&&k%2==0&&(k>4||j<=13));
   midfour::upper(j,k);
   return 0;
 }
 check(argc<=2);
 int a=argc==2?atoi(argv[1]):8,b=argc==2?a:13;
 check(8<=a&&b<=13);
 for(int j=a;j<=b;j++)midfour::panel(j);
 if(argc==1)for(int k=14;k>=4;k-=2)
    for(int j=13;j<=(k>4?15:13);j++)midfour::upper(j,k);
}
#endif
