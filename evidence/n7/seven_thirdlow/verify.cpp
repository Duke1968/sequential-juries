#define N7_THIRDW_HELPERS_ONLY
#include "../six_thirdw/verify.cpp"
#undef N7_THIRDW_HELPERS_ONLY
#include <ctime>
using U7=std::array<R,7>;
namespace trial {
inline I inc(R x,R y,R t,R H){
 return I0(x,y,t,H)+3*max<I>(0,sqlo(x.l)-sqhi(y.h))/256;
}
// Bound gain of d,e in 3-2. lead=true when the favorite leads.
template<bool up0> inline I two(I v,I d,I e,R t,bool lead){
 if(v>=d)return 0;
 I s=up0?gainup(d,v):g(d,v);
 if(e==0)return s;
 I T=(lead==up0)?t.l:t.h;
 I h=lead?kminus(v,d,T,!up0):kplus(v,d,T,!up0);
 if(h>=e)return s;
 I P=lead?S-p(v,d,T,!up0):p(v,d,T,up0);
 return s+(up0?mulup(P,gainup(e,h)):mul(P,g(e,h)));
}
// Endpoints in magnitude, c,d,e and t. Only c can be unsorted in the upper calculation.
template<bool up0> inline I three(I v,R C,I d,I e,R t,int m){
 if(v>=max(C.h,d)||(v>=C.h&&m==2))return 0;
 if(!up0||C.h>=d||C.l==C.h){
   I c=up0?C.h:C.l;
   if(m==0)t=up0?R(t.l,t.l):R(t.h,t.h);
   if(v>=c)return two<up0>(v,d,e,t,m==0);
   I s=up0?gainup(c,v):g(c,v);
   if(!d)return s;
   if(m==2){
      I T=up0?t.l:t.h;
      I k=kminus(v,c,T,!up0);
      I val=two<up0>(k,d,e,t,false);
      return s+(up0?mulup(S-p(v,c,T,false),val):mul(S-p(v,c,T,true),val));
   }
   if(m==-2){
      I T=up0?t.h:t.l;
      I k=kplus(v,c,T,!up0);
      I val=two<up0>(k,d,e,t,false);
      return s+(up0?mulup(p(v,c,T,true),val):mul(p(v,c,T,false),val));
   }
   I k=kminus(v,c,t.l,!up0),h=kplus(v,c,t.l,!up0);
   I lowval=two<up0>(h,d,e,t,true),highval=two<up0>(k,d,e,t,true);
   R P(p(v,c,t.l,false),p(v,c,t.l,true));
   return s+(up0?hi(P,lowval,highval):lo(P,lowval,highval));
 }
 // Only m=0,2 used here.
 R V(v,v);
 if(m==0)t=R(t.l,t.l);
 R P=prob(V,C,t);
 I lowval=m?0:two<true>(plusK(V,C,t).l,d,e,t,true);
 I highval=P.l==S?0:two<true>(km(V,C,t).l,d,e,t,m==0);
 return gainup(C.h,v)+hi(P,lowval,highval);
}
I later(R r,R q,R b,R t,R j,R l,R e){
 if(!j.l)return 0;
 R v=half(r),p=prob(v,q,t),one(1);
 I f[2];
 for(int i=0;i<2;i++){
    R u=i?km(v,q,t):plusK(v,q,t),P=prob(u,b,t);
    I row[2];
    for(int k=0;k<2;k++){
       R h=k?km(u,b,t):plusK(u,b,t);
       R a=prob(h,one,t);
       I diss=three<false>(km(h,one,t).h,j,l.l,e.l,t,i?0:(k?2:-2));
       I conf=(!i&&!k)||j.l<=S/2?0:three<false>(plusK(h,one,t).h,j,l.l,e.l,t,i?2:0);
       row[k]=lo(a,conf,diss);
    }
    f[i]=lo(P,row[0],row[1]);
 }
 return lo(p,f[0],f[1]);
}
I pending(U7 b){
 auto [x,y,w,c,d,e,t]=b;
 R v=half(x),p=prob(v,y,t),one(1);
 I f[2],seq[]={w.h,c.h,d.h,e.h};
 for(int i=0;i<2;i++){
    R u=i?km(v,y,t):plusK(v,y,t),P=prob(u,one,t);
    I A=i?three<true>(plusK(u,one,t).l,c,d.h,e.h,t,2):0;
    R z=km(u,one,t),q=prob(z,w,t);
    I a=three<true>(plusK(z,w,t).l,c,d.h,e.h,t,i?2:0);
    I h=q.l==S?0:three<true>(km(z,w,t).l,c,d.h,e.h,t,i?0:2);
    I diss=gainup(w.h,z.l)+hi(q,a,h);
    diss=min(diss,future(z.l,t.l,seq,4));
    f[i]=hi(P,A,diss);
 }
 return hi(p,f[0],f[1]);
}
template<int N> void sortR(R (&a)[N]){
 for(int j=1;j<N;j++)for(int k=0;k<j;k++){
 if(a[k].l>a[j].l)std::swap(a[k].l,a[j].l);
 if(a[k].h>a[j].h)std::swap(a[k].h,a[j].h);
 }
}
I insert(R x,R y,R t,R h,R j,R l,R e){
 R f[]={x,y,h};sortR(f);
 return inc(x,y,t,h)+later(f[0],f[1],f[2],t,j,l,e);
}
I nvis,depth,by[10];
I old_d(R v,R c,R d,R e,R t,int m){
 if(v.l>=c.h)return 0;
 I a=m==2?0:two<true>(plusK(v,c,t).l,d.h,e.h,t,true);
 I b=m==-2?0:two<true>(km(v,c,t).l,d.h,e.h,t,m==0);
 return hi(prob(v,c,t),a,b);
}
I new_d(R v,R c,R d,R e,R t,int m){
 if(v.l>=c.h)return 0;
 I a=m==2?0:two<false>(plusK(v,c,t).h,d.l,e.l,t,m==0);
 I b=m==-2?0:two<false>(km(v,c,t).h,d.l,e.l,t,m==0);
 return lo(prob(v,c,t),a,b);
}
I extraold(R x,R y,R w,R c,R d,R e,R t){
 R v=half(x),P=prob(v,y,t);
 I cost[2]={},rebate[2]={};
 for(int i=0;i<=1;i++){
   R u=i?km(v,y,t):plusK(v,y,t),Q=prob(u,1,t),m=plusK(u,1,t),h=km(u,1,t);
   I loss=i?sqlo(max<I>(0,m.l-c.h)):near(m,c);
   rebate[i]=mul(Q.l,loss);
   I g=i?old_d(m,c,d,e,t,2):0;
   I l=old_d(plusK(h,w,t),c,d,e,t,i?2:0),r=old_d(km(h,w,t),c,d,e,t,i?0:2);
   I G=hi(prob(h,w,t),l,r);
   I B=up(max<I>(0,sqhi(w.h)-sqlo(h.l)),4);
   cost[i]=hi(Q,4*mulup(c.h,g),B+4*mulup(c.h,G));
 }
 return hi(P,cost[0],cost[1])-lo(P,rebate[0],rebate[1]);
}
I extranew(R x,R y,R w,R c,R d,R e,R t){
 R v=half(w),P=prob(v,x,t);
 I cost[2]={},rebate[2]={};
 for(int i=0;i<=1;i++){
   R u=i?km(v,x,t):plusK(v,x,t),Q=prob(u,y,t);
   I A[2]={},B[2]={};
   for(int j=0;j<=1;j++){
      R r=j?km(u,y,t):plusK(u,y,t),m=plusK(r,1,t),h=km(r,1,t),T=prob(r,1,t);
      I loss=!i&&!j?far(m,c):sqhi(max<I>(0,m.h-c.l));
      A[j]=hi(T,loss,sqhi(max<I>(0,h.h-c.l)));
      int mm=i?1:(j?-1:3);
      I a=mm==3?0:new_d(m,c,d,e,t,1+mm),b=new_d(h,c,d,e,t,1-mm);
      B[j]=lo(T,a,b);
   }
   cost[i]=hi(Q,A[0],A[1]);
   rebate[i]=lo(Q,B[0],B[1]);
 }
 return hi(P,cost[0],cost[1])-4*mul(c.l,lo(P,rebate[0],rebate[1]));
}
bool extra(R x,R y,R w,R c,R d,R e,R t){
 if(!c.l||x.l<(w.h+1)/2)return false;
 I inc=mul(mul(mul(m0(t.h,S),m0(t.h,y.h)),m0(t.h,x.h)),sqlo(w.l))/4;
 I need=inc-extraold(x,y,w,c,d,e,t);
 return need>extranew(x,y,w,c,d,e,t);
}


I sortedGain(U7 a,R *f){
 auto [x,y,w,c,d,e,t]=a;
 R A=f[3],B=f[4],H=f[5];
 I r=min(x.h,y.h),b=max(x.h,y.h);
 I db=max<I>(0,sqlo(H.l)-sqhi(b));
 I du=max<I>(0,sqlo(B.l)-sqhi(r))+mul(m0(t.h,B.h),sqlo(A.l));
 I inc=(mul(m0(t.h,H.h),du)+mul(db,S-up(mulup(t.h,sqhi(r)),4)))/16;
 return inc+3*max<I>(0,sqlo(x.l)-sqhi(y.h))/256+later(A,B,H,t,f[2],f[1],f[0]);
}
template<bool special=false> int accepts(U7 a){
 auto [x,y,w,c,d,e,t]=a;
 R r[]={w,c,d,e};sortR(r);
 I v=pending(a);
 if(inc(x,y,t,r[3])>v)return 1;
 if(special&&c.l>=3*S/8&&extra(x,y,w,c,d,e,t))return 8;
 if(insert(x,y,t,r[3],r[2],r[1],r[0])>v)return 2;
 if(insert(x,y,t,r[2],r[3],r[1],r[0])>v)return 3;
 if(special&&c.l<3*S/8&&extra(x,y,w,c,d,e,t))return 8;
 R sorted[]={x,y,w,c,d,e};sortR(sorted);
 if(special&&sortedGain(a,sorted)>v)return 7;
 I arr[]={y.h,S,w.h,c.h,d.h,e.h};
 I V=up(x.h,4)+future(x.h/2,t.l,arr,6);
 // subtract the unasked gains on four unanimous ballots
 R u=plusK(half(x),y,t),h=plusK(u,1,t);
 I q=mul(prob(half(x),y,t).l,prob(u,1,t).l);
 I tail[]={c.l,d.l,e.l};
 V-=mul(q,missing(h.h,t.h,tail,3));
 auto [g0,g1,g2,g3,g4,g5]=sorted;
 if(lower({g3,g4,g5,1,g2,g1},t)>V)return 4;
 if(lower({g3,g4,1,g5,g2,g1},t)>V)return 5;
 if(lower({g2,g4,g5,1,g3,g1},t)>V)return 6;
 return 0;
}
bool trim(U7&b,int tail,bool rev){
 auto&[x,y,w,c,d,e,t]=b;
 auto asc=[](R&a,R&b){a.h=min(a.h,b.h);b.l=max(a.l,b.l);};
 if(rev){asc(y,x);y.l=max(y.l,x.l/2);x.h=min(x.h,2*y.h);}else asc(x,y);
 asc(e,d);if(tail==0){asc(d,c);asc(e,d);}
 if(tail==1){asc(e,c);asc(c,d);asc(e,c);}
 if(tail==2){asc(c,e);asc(e,d);asc(c,e);e.h=min(e.h,up(7*c.h+8*d.h,15));}
 for(R h:b)if(h.l>h.h)return false;
 I cap=2*S/3;int k=-1;
 for(int i:{rev?0:1,3,4})if(b[i].h>=cap)k=k==-1?i:-2;
 if(k==-1)return false;
 if(k>=0)b[k].l=max(b[k].l,cap);
 w.l=max(w.l,kminus(plusK(half(x),y,t).h,S,t.l,false));
 return w.l<=w.h;
}
template<bool special> void visit7(U7 b,int tail,bool rev,int dep){
 if(!trim(b,tail,rev))return;
 nvis++;depth=max<I>(depth,dep);
 int r=accepts<special>(b);
 if(r){by[r]++;return;}
 if(dep>=68||nvis>220000000){
   printf("[FAIL] unresolved d%d visits%lld",dep,nvis);
   for(R v:b)printf(" %.5g-%.5g",double(v.l)/S,double(v.h)/S);
   puts("");exit(1);
 }
 const int usual[]={4,6,6,4,3,2,2},ordered[]={3,5,6,6,3,2,2};
 const int *W=special?ordered:usual;
 int k=0;
 for(int i=1;i<7;i++)if(W[i]*(b[i].h-b[i].l)>W[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 U7 c=b;c[k].h=b[k].l=m;visit7<special>(c,tail,rev,dep+1);visit7<special>(b,tail,rev,dep+1);
}
void chart(int i,int slab=-1){
 const bool rev=i%2==0,high=i>=36;
 int j=high?i/6-1:i/6,k=i/2%3;
 R u(0,S),h=high?R(max(2*S/3,j*S/8),(j+1)*S/8):R(j*S/8,min((j+1)*S/8,up(2*S,3)));
 if(high&&k==0&&slab<0){
   for(int r=0;r<8;r++)chart(i,r);
   return;
 }
 nvis=depth=0;for(I&v:by)v=0;
 U7 a={rev?h:u,rev?u:h,R(S/8,S/2),u,u,u,u};
 if(high&&k==0){
   check(0<=slab&&slab<8);
   a[3]=R(slab*S/8,(slab+1)*S/8);
   visit7<true>(a,0,rev,0);
 }else{
   check(slab==-1);
   visit7<false>(a,k,rev,0);
 }
 printf("[PASS] chart%d",i);
 if(slab!=-1)printf(".%d",slab);
 printf(" visits%lld depth%lld by",nvis,depth);
 for(int r=1;r<=8;r++)printf(" %lld",by[r]);
 printf(" cpu%.1f\n",double(clock())/CLOCKS_PER_SEC);fflush(stdout);
}
}
#ifndef N7_THIRDLOW_PROBE
int main(int argc,char**argv){
 if(argc==1){for(int i=0;i<54;i++)trial::chart(i);return 0;}
 if(argc>3)return 1;
 char*end;
 long i=strtol(argv[1],&end,10);
 if(*end||i<0||i>53||end==argv[1])return 1;
 if(argc==2)trial::chart(i);
 else{
   long k=strtol(argv[2],&end,10);
   if(*end||k<0||k>7||end==argv[2])return 1;
   trial::chart(i,k);
 }
 return 0;
}
#endif
