#define V3ACB_PROBE
#include "../v3third/acb.cpp"
namespace trial {
using uw::G;using lab::Old;
int dim=-1;
bool trim(B &b){
 auto &[x,y,w,c,d,e,t]=b;
 if(max({y.h,w.h,d.h})<=2*S/3)return false;
 d.l=max(d.l,e.l);c.l=max(c.l,(w.l-3*S/4)/2);
 e.h=min(d.h,e.h);
 e.h=min(e.h,up(7*c.h+8*d.h,15));
 d.l=max(d.l,(15*e.l-7*c.h)/8);
 c.l=max(c.l,(15*e.l-8*d.h)/7);
 for(auto r:b)if(r.l>r.h)return false;
 return true;
}
using Id=std::array<int,6>;
G old(B b){auto [x,y,w,c,d,e,t]=b;return Old{{x,y,1,w,c,d},t,e}.go();}
G rival(B b,Id id){
 return ex::Tree{{b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[id[4]]},b[6],b[id[5]]}.go();
}
bool test(B b){
 dim=-1;
 auto [X,Y,W,C,D,E,T]=b;
 W.h=S;
 auto slope=Old{{X,Y,W,W,C,D},T,E}.go();
 if(slope.d[3].l>slope.d[2].h)return true;
 B p=b;
 for(auto &u:p)u=pt((u.l+u.h)/2);
 G o=old(p),O;bool ready=false;
 std::array<int,4> rank={1,2,4,5};
 std::sort(rank.begin(),rank.end(),[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 auto [c,d,f,g]=rank;
 I best=-(1LL<<50);
 int x=p[0].l>p[3].l&&b[0].l>=S/32?0:3,a=3-x;
 int s=p[1].l<=p[2].l?1:2,h=3-s;
 for(Id id:{Id{d,f,g,c,x,a},Id{c,f,g,d,x,a},Id{c,d,g,f,x,a},Id{4,s,h,5,x,a},Id{0,s,h,4,5,3},Id{0,s,h,3,4,5}}){
   G z=rival(p,id);
   I s=z.g.l-o.g.h;
   if(s<=0)continue;
   if(!ready){O=old(b);ready=true;}
   G F=rival(b,id);
   B lo={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},hi;
   hi[id[0]]=F.d[0];hi[id[1]]=F.d[1];hi[id[2]]=F.d[2];
   hi[id[3]]=F.d[4];hi[id[4]]=F.d[5];hi[id[5]]=F.de;hi[6]=F.t;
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
I cnt=0,highest=0;
void visitLow(B b,I d=0){
 if(!trim(b))return;
 if(++cnt>9500000||d>65){
  printf("[FAIL] q2last visits %lld depth %lld",cnt,d);
  for(auto u:b)printf(" %lld..%lld",u.l,u.h);
  puts("");std::exit(1);
 }
 highest=max(highest,d);
 if(d>=6&&test(b))return;
 const int wt[]={9,9,8,5,4,1,2};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(d>=6&&dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visitLow(a,d+1);visitLow(b,d+1);
}
void panel(int j){
 cnt=highest=0;
 R hi(S/2,S),lo(0,S/2);
 visitLow(B{lo,hi,R(j*S/16,(j+1)*S/16),lo,hi,hi,R(0,S)});
 printf("[PASS] q2last %d visits %lld depth %lld\n",j,cnt,highest);
 fflush(stdout);
}
}
#ifndef Q2LAST_PROBE
int main(int argc,char**argv){
 check(argc<=2);
 int j=argc==2?std::atoi(argv[1]):15;
 check(14<=j&&j<=15);
 for(int i=j;i>=(argc==2?j:14);--i)trial::panel(i);
}
#endif
