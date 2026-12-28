#define SECONDHIGH7_PROBE
#include "third.cpp"
namespace first6{
using G=uw::G;
int dim;
bool trim(B &b){
 auto &[x,y,w,c,d,e,t]=b;
 for(int i=0;i<2;i++){
   e.h=min(e.h,c.h);c.l=max(c.l,e.l);
   for(auto ij:{std::pair<int,int>{3,0},{0,1},{0,4},{4,2}}){
      R &a=b[ij.first],&v=b[ij.second];
      a.h=min(a.h,v.h);v.l=max(v.l,a.l);
   }
   for(R q:b)if(q.l>q.h)return false;
 }
 return true;
}
G old(B b){
 return qopen::Old{{b[0],b[1],1,b[2],b[3],b[4]},b[6],b[5]}.go();
}
I rate(B b){
 b[0]=b[4]=R(b[0].l,b[4].h);
 auto o=old(b);return o.d[0].l-o.d[5].h;
}
R extra(B a,R t,R u,int k,int m){
 if(k+abs(m)>=8)return 0;
 R h=a[k];
 if(k==6)return gain(h,u);
 if(u.l>=h.h)return extra(a,t,u,k+1,1+m);
 return gain(h,u)+mix(prob(u,h,t),extra(a,t,plusK(u,h,t),k+1,1+m),extra(a,t,km(u,h,t),k+1,1-m));
}
using Id=std::array<int,5>;
R midpoint(B a,Id id,bool ST){
 B s={a[id[0]],a[id[1]],a[id[2]],1,a[id[3]],a[id[4]],a[5]};
 if(ST)std::swap(s[2],s[3]);
 return s[0]+extra(s,a[6],half(s[0]),1,1);
}
bool center(B b){
 B p=b;for(auto &v:p)v=pt((v.l+v.h)/2);
 int t[]={1,2,4};std::sort(t,t+3,[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 int h=t[0],u=t[1],v=t[2];
 Id ids[]={{h,u,v,0,3},{0,u,v,h,3},{0,h,v,u,3},{h,u,v,3,0}};
 R g=midpoint(p,{0,1,2,3,4},true);
 Id id=ids[0];I gap=0;
 for(Id q:ids){I s=midpoint(p,q,false).l-g.h;if(s>gap)gap=s,id=q;}
 if(gap<=0)return false;
 auto N=ex::Tree{{b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[id[4]]},b[6],b[5]}.go(),O=old(b);
 B H,L={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t};
 for(int k=0;k<5;k++)H[id[k]]=N.d[k+(k>=3)];
 H[5]=N.de;H[6]=N.t;
 I mx=0;
 for(int k=0;k<7;k++){
   I f=-((H[k]-L[k])*(b[k]-p[k])).l;
   gap-=f;
   if(f>mx&&b[k].h-b[k].l>1)dim=k,mx=f;
 }
 return gap>0;
}
bool suffix(B b){
 return third::score({b[0],b[1],b[2],lo(1,b[3]/b[4]),b[4],b[6]}).l>0;
}
int wt[]={5,6,7,4,6,2,3};
I visits,depth,promotions,sorts,centers;
void branch(B b,int dep=0){
 if(!trim(b))return;
 if(++visits>30000000||dep>55){
   printf("[FAIL] first6 depth %d",dep);
   for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);
   puts("");exit(1);
 }
 depth=max<I>(depth,dep);
 dim=-1;
 if(dep>=8&&suffix(b)){++sorts;return;}
 if(dep>=6&&center(b)){++centers;return;}
 if(dep>=9&&rate(b)>0){++promotions;return;}
 int k=0;
 for(int i=1;i<7;i++)if((b[i].h-b[i].l)*wt[i]>(b[k].h-b[k].l)*wt[k])k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 B a=b;a[k].h=b[k].l=mid;
 branch(a,dep+1);branch(b,dep+1);
}
void panel(int j){
 R h(S/2,S),t(0,S),w(j*S/8,(j+1)*S/8);
 visits=depth=centers=promotions=sorts=0;
 branch({h,h,w,h,h,t,t});
 printf("[PASS] first6 j%d visits %lld max %lld promotion %lld sorting %lld centers %lld\n",j,visits,depth,promotions,sorts,centers);
 fflush(stdout);
}
}
#ifndef FIRST6_PROBE
int main(int argc,char**argv){
 if(argc==1){for(int j:{7,6,5,4})first6::panel(j);}
 else{
   check(argc==2);int j=atoi(argv[1]);
   check(j>=4&&j<=7);first6::panel(j);
 }
}
#endif
