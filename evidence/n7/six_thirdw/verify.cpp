#include "../six_positions/bounds.cpp"
using B=std::array<R,6>;
R low(R u,R v){return R(min(u.l,v.l),min(u.h,v.h));}
R high(R u,R v){return R(max(u.l,v.l),max(u.h,v.h));}
// Minimum slope of the squared-magnitude map over this box.
I m0(I t,I h){
 I a=mulup(t,mulup(h,h));
 return 3*S/4-up(a,4)+mul(a,a)/16;
}
// Four-vote insertion gain before counting either remaining ballot.
I I0(R x,R y,R t,R H){
 I A=min(min(x.h,y.h),H.h),q=max(min(x.h,y.h),H.h),b=max(x.h,y.h);
 I v=mul(H.l,H.l)-mulup(S-m0(t.h,q),mulup(A,A));
 v=max(v,mul(m0(t.h,q),mul(H.l,H.l)));
 return mul(m0(t.h,b),v)/16;
}
I lo(R p,I u,I v){I a=u>=v?p.l:p.h;return down(a*u+(S-a)*v,S);}
I hi(R p,I u,I v){I a=u>=v?p.h:p.l;return up(a*u+(S-a)*v,S);}
// m is the vote margin of the current posterior favorite.
I last(R v,R t,R J,R L,int m){
 I s=g(J.l,v.h);
 if(L.l==0)return s;
 I a=m==2?0:g(L.l,plusK(v,J,t).h),b=m==-2?0:g(L.l,km(v,J,t).h);
 return s+lo(prob(v,J,t),a,b);
}
I tail(R r,R q,R b,R t,R J,R L){
 R v=half(r),p=prob(v,q,t),one(1);
 I f[2];
 for(int i=0;i<2;i++){
   R u=i?km(v,q,t):plusK(v,q,t),P=prob(u,b,t);
   I e[2];
   for(int j=0;j<2;j++){
     R V=j?km(u,b,t):plusK(u,b,t);
     I F=last(km(V,one,t),t,J,L,i?0:(j?2:-2));
     if(J.l>S/2||L.l>S/2){
       I G=(!i&&!j)?0:last(plusK(V,one,t),t,J,L,(i?2:0));
       e[j]=lo(prob(V,one,t),G,F);
     }else e[j]=mul(S-prob(V,one,t).h,F);
   }
   f[i]=lo(P,e[0],e[1]);
 }
 return lo(p,f[0],f[1]);
}
I finalup(R v,R t,R c,R d,int m){
 I f=gainup(c.h,v.l);
 if(d.h==0)return f;
 I a=m==2?0:gainup(d.h,plusK(v,c,t).l),b=m==-2?0:gainup(d.h,km(v,c,t).l);
 return f+hi(prob(v,c,t),a,b);
}
I old(R x,R y,R w,R c,R d,R t){
 R v=half(x),p=prob(v,y,t),one(1);
 I f[2],seq[]={w.h,c.h,d.h};
 for(int i=0;i<2;i++){
   R u=i?km(v,y,t):plusK(v,y,t),P=prob(u,one,t);
   // Third confirmation: w copies, decision except after an initial split.
   I A=i?finalup(plusK(u,one,t),t,c,d,2):0;
   R z=km(u,one,t);
   I D=future(z.l,t.l,seq,3);
   R Z=i?plusK(z,w,t):km(z,w,t);
   I Q=i?prob(z,w,t).l:S-prob(z,w,t).h;
   D-=mul(mul(Q,prob(Z,c,t).l),g(d.l,plusK(Z,c,t).h));
   I D2=gainup(w.h,z.l)+hi(prob(z,w,t),finalup(plusK(z,w,t),t,c,d,i?2:0),finalup(km(z,w,t),t,c,d,i?0:2));
   f[i]=hi(P,A,min(D,D2));
 }
 return hi(p,f[0],f[1]);
}
I sqhi(I v){return mulup(v,v);}
I sqlo(I v){return mul(v,v);}
I near(R a,R b){return sqlo(max<I>(0,max(a.l-b.h,b.l-a.h)));}
I far(R a,R b){return sqhi(max(a.h-b.l,b.h-a.l));}
I old_d(R z,R c,R d,R t,int m){
 if(z.l>=d.h && z.l>=c.h)return 0;
 R P=prob(z,c,t);
 I a=m==2?0:gainup(d.h,plusK(z,c,t).l),b=m==-2?0:gainup(d.h,km(z,c,t).l);
 return hi(P,a,b);
}
I new_d(R z,R c,R d,R t,int m){
 R P=prob(z,c,t);
 I a=m==2?0:g(d.l,plusK(z,c,t).h),b=m==-2?0:g(d.l,km(z,c,t).h);
 return lo(P,a,b);
}
// Corrections to the fictitious active c ballot, in units of 4c.
I M4old(R x,R y,R w,R c,R d,R t){
 R v=half(x),P=prob(v,y,t);
 I cost[2]={},rebate[2]={};
 for(int i=0;i<=1;i++){
   R u=i?km(v,y,t):plusK(v,y,t),Q=prob(u,1,t),m=plusK(u,1,t),h=km(u,1,t);
   I loss=i?sqlo(max<I>(0,m.l-c.h)):near(m,c);
   rebate[i]=mul(Q.l,loss);
   I g=i?old_d(m,c,d,t,2):0;
   I l=old_d(plusK(h,w,t),c,d,t,i?2:0),r=old_d(km(h,w,t),c,d,t,i?0:2);
   I G=hi(prob(h,w,t),l,r);
   I B=up(max<I>(0,sqhi(w.h)-sqlo(h.l)),4);
   cost[i]=hi(Q,4*mulup(c.h,g),B+4*mulup(c.h,G));
 }
 return hi(P,cost[0],cost[1])-lo(P,rebate[0],rebate[1]);
}
I M4new(R x,R y,R w,R c,R d,R t){
 R v=half(w),P=prob(v,x,t);
 I cost[2]={},rebate[2]={};
 for(int i=0;i<=1;i++){
   R u=i?km(v,x,t):plusK(v,x,t),Q=prob(u,y,t);
   I A[2]={},B[2]={};
   for(int j=0;j<=1;j++){
      R r=j?km(u,y,t):plusK(u,y,t),m=plusK(r,1,t),h=km(r,1,t),T=prob(r,1,t);
      I loss=!i&&!j?far(m,c):sqhi(max<I>(0,m.h-c.l));
      A[j]=mulup(T.h,loss);
      int mm=i?1:(j?-1:3);
      I a=mm==3?0:new_d(m,c,d,t,1+mm),b=new_d(h,c,d,t,1-mm);
      B[j]=lo(T,a,b);
   }
   cost[i]=hi(Q,A[0],A[1]);
   rebate[i]=lo(Q,B[0],B[1]);
 }
 return hi(P,cost[0],cost[1])-4*mul(c.l,lo(P,rebate[0],rebate[1]));
}
bool M4(R x,R y,R w,R c,R d,R t){
 if(c.l<S/2||x.l<(w.h+1)/2)return false;
 I inc=mul(mul(mul(m0(t.h,S),m0(t.h,y.h)),m0(t.h,x.h)),sqlo(w.l))/4;
 I need=inc-M4old(x,y,w,c,d,t);
 return need>M4new(x,y,w,c,d,t);
}

I levels[5]={};
#ifndef N7_THIRDW_HELPERS_ONLY
bool reduce(B&b,bool rev){
 auto [x,y,w,c,d,t]=b;
 if(rev){
 if(x.h<y.l)return false;
 b[0].l=max(x.l,y.l);
 b[1].h=min(x.h,y.h);
 if(y.h<x.l/2)return false;
 b[1].l=max(y.l,x.l/2);
 b[0].h=min(x.h,2*y.h);
 }else{
   if(x.l>y.h)return false;
   b[0].h=min(x.h,y.h);
   b[1].l=max(x.l,y.l);
 }
 I s=kminus(plusK(half(b[0]),b[1],t).h,S,t.l,false);
 if(w.h<s)return false;
 b[2].l=max(s,w.l);
 I cap=8*S/13;int k=-1;
 for(int i:{0,1,3,4})if(b[i].h>=cap){
   if(k>=0)return true;
   k=i;
 }
 if(k<0)return false;
 b[k].l=max(b[k].l,cap);
 return true;
}
bool ok(B b){
 auto [x,y,w,c,d,t]=b;
 R a=low(x,y),h=high(x,y);
 R H=high(w,high(c,d)),L=low(w,low(c,d)),J=high(low(w,c),low(high(w,c),d));
 // The orientation credit vanishes on the increasing chart.
 I v=old(x,y,w,c,d,t)-3*max<I>(0,sqlo(x.l)-sqhi(y.h))/256;
 I K=I0(x,y,t,H);
 if(K>v){levels[0]++;return true;}
 R r=low(a,H),q=low(h,high(a,H)),z=high(h,H);
 if(K+tail(r,q,z,t,J,L)>v){levels[1]++;return true;}
 if(I0(x,y,t,J)+tail(low(a,J),low(h,high(a,J)),high(h,J),t,H,L)>v){levels[2]++;return true;}
 if(M4(x,y,w,c,d,t)){levels[4]++;return true;}
 // Compare three fixed rank words using the shared stopped-score bounds.
 I arr[]={y.h,S,w.h,c.h,d.h};
 I V=up(x.h,4)+future(x.h/2,t.l,arr,5);
 A orig{x,y,1,w,c,d};
 V-=correction(half(x),1,0,&orig[1],t,false);
 A f=orig;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
    if(f[i].l>f[j].l)std::swap(f[i].l,f[j].l);
    if(f[i].h>f[j].h)std::swap(f[i].h,f[j].h);
 }
 if(lower({f[2],f[3],f[4],1,f[1],f[0]},t)>V||
    lower({f[1],f[3],f[4],1,f[2],f[0]},t)>V||
    lower({f[1],f[2],f[4],1,f[3],f[0]},t)>V){levels[3]++;return true;}
 return false;
}
I calls=0,md=0;
void run(B b,bool rev,int dep=0){
 if(!reduce(b,rev))return;
 if(++calls>700000000||dep>70){printf("[FAIL] depth %d calls %lld box",dep,(long long)calls);for(R a:b)printf(" %.6f",double(a.l)/S);puts("");exit(1);}
 md=max<I>(md,dep);
 if(ok(b))return;
 int W[]={4,5,5,4,3,1},k=0;
 for(int i=1;i<6;i++)if(W[i]*(b[i].h-b[i].l)>W[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 B c=b;c[k].h=b[k].l=m;run(c,rev,dep+1);run(b,rev,dep+1);
}
int main(int argc,char**argv){
 // No arguments traverses the whole domain. A single digit replays one chart.
 int choice=-1;
 if(argc>1){
   check(argc==2 && argv[1][0]>='0' && argv[1][0]<='3' && argv[1][1]==0);
   choice=argv[1][0]-'0';
 }
 R u(0,S),l(S/8,S/2),h(S/2,S),sm(0,S/2);
 for(int k=0;k<4;k++)if(choice<0||k==choice){
   bool rev=(k%2==0);
   calls=md=0;
   for(I&L:levels)L=0;
   B box=k<2?B{sm,sm,l,u,u,u}:(rev?B{h,u,l,u,u,u}:B{u,h,l,u,u,u});
   run(box,rev);
   printf("[PASS] chart %d calls %lld depth %lld by comparison",k,(long long)calls,(long long)md);
   for(I L:levels)printf(" %lld",(long long)L);
   puts("");fflush(stdout);
 }
}
#endif
