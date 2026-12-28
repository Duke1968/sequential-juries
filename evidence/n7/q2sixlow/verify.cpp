#include "../q2open/old.hpp"
namespace trial {
using uw::G;
using qopen::Old;
// B coordinates are x, y, w, a, c, e, t. Mode 1 means a<e.
int mode=0,dim=-1;
bool trim(B& b){
 auto &[x,y,w,a,c,e,t]=b;
 if(max({x.h,y.h,w.h,c.h})<=2*S/3)return false;
 if(mode){
   a.h=min(a.h,e.h);e.l=max(e.l,a.l);
   if(15*e.l>=7*a.h+8*c.h)return false;
   e.h=min(e.h,up(7*a.h+8*c.h,15));
   c.l=max(c.l,(15*e.l-7*a.h)/8);
   a.l=max(a.l,(15*e.l-8*c.h)/7);
 }else{
   e.h=min(e.h,a.h);a.l=max(a.l,e.l);
 }
 R m=km(half(x),y,t),s=plusK(m,1,t),d=km(m,1,t);
 if(s.l>=w.h)a.l=max(a.l,km(d,w,t).l);
 else if(s.h<=w.l)a.l=max(a.l,km(s,w,t).l);
 if(mode)e.l=max(e.l,a.l);
 for(auto r:b)if(r.l>r.h)return false;
 return true;
}

using Id=std::array<int,6>;

// Derivatives in original ability slots, with the scale derivative in t.
G score(B b,Id id,bool third){
 G o=third ? Old{{b[id[0]],b[id[1]],1,b[id[2]],b[id[3]],b[id[4]]},b[6],b[id[5]]}.go()
           : ex::Tree{{b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[id[4]]},b[6],b[id[5]]}.go();
 G z=o;
 for(int i=0;i<5;i++)z.d[id[i]]=o.d[i+(i>=(third?2:3))];
 z.d[id[5]]=o.de;return z;
}
// Compare a raised seventh voter against four fixed ranks through six.
bool direct(B b){
 auto [x,y,w,z,d,e,t]=b;
 e.l=e.h;
 R seq[]={y,1,w,z,d,e};
 I u[]={y.h,S,w.h,z.h,d.h,e.h};

 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 B a=sorted7(b);
 A best={a[3],a[4],a[5],1,a[2],a[1]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=loss(half(x),1,0,seq,t);
 if(low>val||lower(best,t)>val)return true;
 return lower({a[2],a[4],a[5],1,a[3],a[1]},t)>val||lower({a[2],a[3],a[5],1,a[4],a[1]},t)>val||lower({a[3],a[4],1,a[5],a[2],a[1]},t)>val;
}
// Midpoint scores use the stopped gain recursion directly.
R extra(const B&seq,R t,R v,int k,int m){
 if(k+abs(m)>=8)return 0;
 R h=seq[k];
 if(k==6)return gain(h,v);
 if(v.l>=h.h)return extra(seq,t,v,k+1,m+1);
 R a=extra(seq,t,plusK(v,h,t),k+1,m+1);
 R b=extra(seq,t,km(v,h,t),k+1,1-m);
 return gain(h,v)+mix(prob(v,h,t),a,b);
}
R pointscore(B b,Id id,bool third){
 B seq={b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[id[4]],b[id[5]]};
 if(third)std::swap(seq[2],seq[3]);
 return seq[0]+extra(seq,b[6],half(seq[0]),1,1);
}
bool test(B b){
 dim=-1;
 if(direct(b))return true;
 if(b[3].l<S/16)return false;
 B p=b;for(auto&v:p)v=pt((v.l+v.h)/2);
 int z[]={0,1,2,4};
 std::sort(z,z+4,[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 int h=z[3],u=z[0],v=z[1],w=z[2],L=mode?5:3,D=8-L;
 Id org={0,1,2,3,4,5};
 R o=pointscore(p,org,true);G O;bool ready=false;
 I best=-(1LL<<48);
 Id choices[]={{0,1,2,3,4,5},{v,w,h,u,L,D},{u,v,h,w,L,D},{u,w,h,v,L,D},
             {u,v,w,h,L,D},{v,w,h,u,L,D},{u,v,h,w,L,D},{u,w,h,v,L,D},{0,1,2,4,L,D}};
 for(int j:{1,2,3,0,4,5,6,7,8}){
   bool third=j>=5;
   Id id=choices[j];
   if(third&&b[id[2]].l<7*S/8)continue;
   I gap=pointscore(p,id,third).l-o.h;
   if(gap<=0)continue;
   if(!ready){O=score(b,org,true);ready=true;}
   G N=score(b,id,third);
   I biggest=0;int who=-1;
   for(int i=0;i<7;i++){
     R d=i==6?N.t-O.t:N.d[i]-O.d[i];
     I fee=-(d*(b[i]-p[i])).l;gap-=fee;
     if(fee>biggest&&b[i].h-b[i].l>1){biggest=fee;who=i;}
   }
   if(gap>0)return true;
   if(gap>best){dim=who;best=gap;}
 }
 return false;
}

I cnt=0,highest=0;
void visit(B b,I d=0){
 if(!trim(b))return;
 if(++cnt>14000000||d>62){
   printf("[FAIL] q2sixlow %lld depth %lld",cnt,d);
   for(auto u:b)printf(" %lld..%lld",u.l,u.h);
   puts("");std::exit(1);
 }
 highest=max(d,highest);
 if(d>=6&&test(b))return;
 int k=0;
 constexpr int wt[]={6,6,7,5,5,1,2};
 for(int i=1;i<7;i++)
   if(wt[k]*(b[k].h-b[k].l)<wt[i]*(b[i].h-b[i].l))k=i;
 if(d>=6&&dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l&&mid<b[k].h);
 B p=b;p[k].h=b[k].l=mid;
 visit(p,d+1);visit(b,d+1);
}
void panel(int j,int order,int part){
 cnt=highest=0;mode=order;
 R hi(S/2,S),lo(0,S/2);
 visit(B{hi,hi,R(j*S/8,(j+1)*S/8),part?R(S/16,S/2):R(0,S/16),hi,lo,R(0,S)});
 printf("[PASS] q2sixlow %d %d %d visits %lld depth %lld\n",j,order,part,cnt,highest);
 fflush(stdout);
}
}
#ifndef Q2SIXLOW_PROBE
int main(int argc,char**argv){
 check(argc==1||argc==4);
 if(argc==4){
   int j=std::atoi(argv[1]),m=std::atoi(argv[2]),p=std::atoi(argv[3]);
   check(j>=4&&j<=6&&m>=0&&m<=1&&p>=0&&p<=1);
   trial::panel(j,m,p);
 }else{
   for(int p:{0,1})for(int j:{6,4,5})for(int m:{1,0})trial::panel(j,m,p);
 }
}
#endif
