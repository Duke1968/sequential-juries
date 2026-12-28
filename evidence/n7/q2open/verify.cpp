#include "old.hpp"
#define V3THIRD_PROBE
namespace tri{
#include "../v3third/verify.cpp"
}
namespace qopen{
bool inc(B a){
 tri::Cube b;auto &x=a[0];auto &y=a[1];
 a[1]=lo(1,y/x);
 for(int i=0;i<7;i++)b[i]=tri::R(a[i].l*tri::S/S,up(a[i].h*tri::S,S));
 return tri::v3third::FirstSwap{}.secant(b)>0;
}
using Id=std::array<int,4>;
int dim;
G old(B b){return Old{{b[0],b[1],1,b[2],b[3],b[4]},b[6],b[5]}.go();}
G rival(B b,Id id){
 return ex::Tree{{b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[4]},b[6],b[5]}.go();
}
R extra(const B &s,R t,R v,int k,int m){
 if(abs(m)+k>=8)return 0;
 R h=s[k];
 if(k==6)return gain(h,v);
 if(v.l>=h.h)return extra(s,t,v,k+1,m+1);
 R a=extra(s,t,plusK(v,h,t),k+1,m+1);
 R b=extra(s,t,km(v,h,t),k+1,1-m);
 return gain(h,v)+mix(prob(v,h,t),a,b);
}
R pointscore(B p,Id id,bool incumbent){
 B s={p[id[0]],p[id[1]],p[id[2]],1,p[id[3]],p[4],p[5]};
 if(incumbent)std::swap(s[2],s[3]);
 return s[0]+extra(s,p[6],half(s[0]),1,1);
}
bool test(B b){
 B p=b;
 for(auto &v:p)v=pt((v.l+v.h)/2);
 const bool small=b[4].h<=S/16;
 B P=p,C=b;
 if(small){
    P[4]=P[5]=C[4]=C[5]=pt(S/16);
    p[4]=p[5]=b[4]=b[5]=0;
 }
 R o=pointscore(P,{0,1,2,3},true);G O;
 bool ready=false;
 Id rank={0,1,2,3};
 std::sort(rank.begin(),rank.end(),[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 int a=rank[0],c=rank[1],f=rank[2],g=rank[3];
 I best=-(1LL<<50);
 for(Id id:{Id{c,f,g,a},Id{a,f,g,c},Id{a,c,g,f},Id{a,c,f,g}}){
   I s=pointscore(p,id,false).l-o.h;
   if(s<=0)continue;
   if(!ready){O=old(C);ready=true;}
   G F=rival(b,id);
   B lo={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},hi;
   hi[id[0]]=F.d[0];hi[id[1]]=F.d[1];hi[id[2]]=F.d[2];
   hi[id[3]]=F.d[4];hi[4]=F.d[5];hi[5]=F.de;hi[6]=F.t;
   I loss=0;int who=-1;
   for(int k=0;k<7;k++){
      I fee=-((hi[k]-lo[k])*(b[k]-p[k])).l;
      s-=fee;if(fee>loss&&b[k].h-b[k].l>1){loss=fee;who=k;}
   }
   if(s>0)return true;
   if(s>best){best=s;dim=who;}
 }
 return false;
}

I visits,maxdepth,ni,nc;
void go(B b,int level=0){
 auto &[x,y,w,c,d,e,t]=b;
 x.l=max(x.l,y.l);y.h=min(y.h,x.h);d.l=max(d.l,e.l);e.h=min(e.h,d.h);
 if(max({x.h,w.h,c.h})<=2*S/3)return;
 for(R v:b)if(v.h<v.l)return;
 if(++visits>2500000||level>=59){
   printf("[FAIL] guard %lld %d",visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 if(level>=3&&inc(b)){ni++;return;}
 dim=-1;
 if(level>=3&&test(b)){nc++;return;}
 const int wt[]={8,8,8,6,3,2,4};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim!=-1)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 B a=b;a[k].h=b[k].l=mid;
 check(b[k].l>a[k].l&&b[k].h>b[k].l);
 go(a,level+1);go(b,level+1);
}
void panel(int i,int j){
 visits=maxdepth=ni=nc=0;
 R h(S/2,S),l(0,S/2),T(0,S),X(i*S/8,(i+1)*S/8),Z(j*S/8,(j+1)*S/8);
 go({X,h,Z,h,R(0,S/16),R(0,S/16),T});
 go({X,h,Z,h,R(S/16,S/2),l,T});
 printf("[PASS] q2open x%d w%d visits %lld depth %lld swap %lld centered %lld\n",i,j,visits,maxdepth,ni,nc);
 fflush(stdout);
}
}
#ifndef Q2OPEN_PROBE
int main(int argc,char **argv){
 check(argc==1||argc==3);
 int i=argc==1?4:std::atoi(argv[1]),j=argc==1?4:std::atoi(argv[2]);
 check(i>=4&&i<=7&&j>=4&&j<=7);
 for(int a=i;a<=(argc==1?7:i);a++)
   for(int b=j;b<=(argc==1?7:j);b++)qopen::panel(a,b);
}
#endif
