#define Q2OPEN_PROBE
#include "../q2open/verify.cpp"
namespace q1t{
using Id=std::array<int,6>;
using qopen::extra;
int dim;
R midpoint(B p,Id id,bool old){
 B s={p[id[0]],p[id[1]],p[id[2]],1,p[id[3]],p[id[4]],p[id[5]]};
 if(old)std::swap(s[2],s[3]);
 return s[0]+extra(s,p[6],half(s[0]),1,1);
}
uw::G fresh(B p,Id id){
 return ex::Tree{{p[id[0]],p[id[1]],p[id[2]],1,p[id[3]],p[id[4]]},p[6],p[id[5]]}.go();
}
// For w >= 7/8, the first four ballots remain active throughout the swap.
I rotate_lower(B b){
 R W(b[2].l,S);
 auto g=qopen::Old{{b[0],b[1],W,W,b[3],b[4]},b[6],b[5]}.go();
 return g.d[3].l-g.d[2].h;
}
bool test(B b){
 if(b[0].l>=3*S/8&&b[2].l>=7*S/8&&rotate_lower(b)>0)return true;
 B p=b;
 for(auto&v:p)v=pt((v.l+v.h)/2);
 std::array<int,5> rank{1,2,3,4,5};
 std::sort(rank.begin(),rank.end(),[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 auto [a,h,c,d,e]=rank;
 Id ids[]={{c,d,e,h,a,0},{h,d,e,c,a,0},{h,c,e,d,a,0},{c,d,e,a,h,0}};
 R o=midpoint(p,{0,1,2,3,4,5},true);uw::G O;bool ready=false;
 I best=-(1LL<<50);
 for(Id id:ids){
   I s=midpoint(p,id,false).l-o.h;
   if(s<=0)continue;
   if(!ready){O=qopen::old(b);ready=true;}
   auto F=fresh(b,id);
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

I visits,maxdepth,nc;
void go(B b,int level=0){
 auto &[x,y,w,c,d,e,t]=b;
 d.l=max(d.l,e.l);e.h=min(e.h,d.h);
 if(max({y.h,w.h,c.h,d.h})<=2*S/3)return;
 for(R v:b)if(v.h<v.l)return;
 if(++visits>12000000||level>=59){
   printf("[FAIL] guard %lld %d",visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);

 dim=-1;
 if(level>=3&&test(b)){nc++;return;}
 const int wt[]={5,7,7,6,6,5,3};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim!=-1)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 B a=b;a[k].h=b[k].l=mid;
 check(b[k].l>a[k].l&&b[k].h>b[k].l);
 go(a,level+1);go(b,level+1);
}
void panel(int i,int j){
 visits=maxdepth=nc=0;
 R h(S/2,S),T(0,S),X(i*S/8,(i+1)*S/8),Z(j*S/8,(j+1)*S/8);
 go({X,h,Z,h,h,h,T});
 printf("[PASS] q1third x%d w%d visits %lld depth %lld accepted %lld\n",i,j,visits,maxdepth,nc);
 fflush(stdout);
}
}
#ifndef Q1THIRD_PROBE
int main(int argc,char **argv){
 check(argc==1||argc==3);
 int i=argc==1?0:std::atoi(argv[1]),j=argc==1?4:std::atoi(argv[2]);
 check(i>=0&&i<=3&&j>=4&&j<=7);
 for(int a=i;a<=(argc==1?3:i);a++)
   for(int b=j;b<=(argc==1?7:j);b++)q1t::panel(a,b);
}
#endif
