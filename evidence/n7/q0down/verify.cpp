#define Q1THIRD_PROBE
#include "../q1third/verify.cpp"

namespace fall {
using q1t::Id;
using q1t::midpoint;
using q1t::fresh;
using qopen::inc;
int dim;
bool test(B b){
 B p=b;
 for(auto&v:p)v=pt((v.l+v.h)/2);
 std::array<int,6> rank{0,1,2,3,4,5};
 std::sort(rank.begin(),rank.end(),[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 auto [f,a,h,c,d,e]=rank;
 Id ids[]={{c,d,e,h,a,f},{h,d,e,c,a,f},{h,c,e,d,a,f},{c,d,e,a,h,f}};
 R o=midpoint(p,{0,1,2,3,4,5},true);I s=0;
 Id id=ids[0];
 for(Id seq:ids){
    I gap=midpoint(p,seq,false).l-o.h;
    if(gap>s)id=seq,s=gap;
 }
 if(s<=0)return false;
 auto O=qopen::old(b);
 auto F=fresh(b,id);
   B lo={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},hi;
   hi[id[0]]=F.d[0];hi[id[1]]=F.d[1];hi[id[2]]=F.d[2];
   hi[id[3]]=F.d[4];hi[id[4]]=F.d[5];hi[id[5]]=F.de;hi[6]=F.t;
   I loss=0;int who=-1;
   for(int k=0;k<7;k++){
      I fee=-((hi[k]-lo[k])*(b[k]-p[k])).l;
      s-=fee;if(fee>loss&&b[k].h-b[k].l>1){loss=fee;who=k;}
   }
 dim=who;
 return s>0;
}

I visits,maxdepth,ni,nc;
void go(B b,int level=0){
 auto &[x,y,w,c,d,e,t]=b;
 x.l=max(x.l,y.l);y.h=min(y.h,x.h);d.l=max(d.l,e.l);e.h=min(e.h,d.h);
 if(max({x.h,w.h,c.h,d.h})<=2*S/3)return;
 if(x.l>2*S/3&&w.l>=7*S/8)return;
 if(w.l>=7*S/8)x.h=min(x.h,2*S/3+1);
 for(R v:b)if(v.h<v.l)return;
 if(++visits>12000000||level>=59){
   printf("[FAIL] guard %lld %d",visits,level);
   for(auto i:b)printf(" %.5f-%.5f",i.l/double(S),i.h/double(S));
   puts("");exit(1);
 }
 maxdepth=max<I>(level,maxdepth);
 if(level>=12&&inc(b)){ni++;return;}
 dim=-1;
 if(level>=5&&test(b)){nc++;return;}
 const int wt[]={7,8,6,6,5,4,4};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim!=-1)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 B a=b;a[k].h=b[k].l=mid;
 check(b[k].l>a[k].l&&b[k].h>b[k].l);
 go(a,level+1);go(b,level+1);
}
void panel(int i,int j){
 visits=maxdepth=ni=nc=0;
 R h(S/2,S),T(0,S),X(i*S/8,(i+1)*S/8),Z(j*S/8,(j+1)*S/8);
 go({X,h,Z,h,h,h,T});
 printf("[PASS] q0down x%d w%d visits %lld depth %lld swap %lld centered %lld\n",i,j,visits,maxdepth,ni,nc);
 fflush(stdout);
}
}
#ifndef Q0DOWN_PROBE
int main(int argc,char **argv){
 check(argc==1||argc==3);
 int i=argc==1?4:std::atoi(argv[1]),j=argc==1?4:std::atoi(argv[2]);
 check(i>=4&&i<=7&&j>=4&&j<=7);
 for(int a=i;a<=(argc==1?7:i);a++)
   for(int b=j;b<=(argc==1?7:j);b++)fall::panel(a,b);
}
#endif
