// Last pair c <= d. Test the additional candidate with d ahead of c.
#define ASCENDING_FRONT
#include "verify.cpp"
struct Ascending: Eval {
 R plusK(R x,R b,int s){
  if(x.l>=b.h)return s>0?x:R(0);
  R u=bias(cap(x,b),b,t,s);
  return s>0?big(u,x):u;
 }
 R pp(R x,R b){
  if(x.l>=b.h)return 1;
  return prob(cap(x,b),b,t,1);
 }
 R tail(R x,R c,R d,int m){
   R score=gain(x,c),p=pp(x,c);
   R U=m==2?R(0):gain(plusK(x,c,1),d);
   R D=m==-2?R(0):gain(plusK(x,c,-1),d);
   return score+blend(p,U,D);
 }
 I extra(R v,int k,int m){
   if(k==2){
     if(abs(m)==4)return 0;
     R c=w[2],d=w[3];
     R diff=tail(v,d,c,m)-tail(v,c,d,m);
     if(m!=0||v.l>=c.h)return max<I>(0,diff.l);
     return diff.l;
   }
   R h=w[k],p=pp(v,h);
   return mixlo(p,extra(plusK(v,h,1),k+1,m+1),extra(plusK(v,h,-1),k+1,1-m));
 }

 bool either(Box b){
    R x=b[0];t=b[1];Dlt=1-x;
    for(int i=0;i<4;i++)w[i]=b[i+2];
    R m( S/2,S/2);
    R V=bias(m,x,t,1),U=bias(x/2,1,t,1),d=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
    R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
    R L=(1+1/x)*(8-t*(1+sq(x)))/32;
    R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
    R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
    Pair A=run({V,U,DV},0,2,P,P/V),E=run({d,a,DD},0,0,1-Q,sq(D(0-m,x,t))/(4*x));
    R unit=(3-left(x)-1/left(x))/8;
    R D=unit+A.d+E.d+L*(E.b-A.a);
    if(D.l>0)return true;
    I g=mixlo(P,extra(U,0,2),extra(a,0,0));
    return (D*Dlt).l+g>0;
 }
};

#include "direct.hpp"
void rec(Box b,int dep=0){
 if(++nodes>180000000||dep>90){
   printf("[FAIL] unresolved at %lld depth %d",nodes,dep);for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(b[5].h<b[4].l)return;
 b[5].l=max(b[4].l,b[5].l);b[4].h=min(b[4].h,b[5].h);
 if(reduced(b)||direct(b)||Ascending{}.either(b)){deep=max(deep,I(dep));return;}
 const int W[]={2,1,3,3,2,1};
 int k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;rec(b,dep+1);
 b[k]={m,h};rec(b,dep+1);
}
int main(){
 R u(0,S);rec({R(S/2,S),u,u,u,u,u});
 printf("[PASS] first-six ascending %lld nodes, depth %lld\n",nodes,deep);
}
