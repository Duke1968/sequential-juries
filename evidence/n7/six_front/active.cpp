// Active second-to-third exchange with all three final abilities <= 3/8.
#define ASCENDING_FRONT
#include "verify.cpp"

Pair product(Pair a,Pair b){return {a.a*b.a,a.b*b.b,a.d*b.a+a.b*b.d};}
struct Step{ Pair u,p; };
struct Active:Eval{
 Step vote(Pair a,Pair b,int i){
   R x=bias(a.a,b.a,t,i),y=bias(a.b,b.b,t,i);
   R p=prob(a.a,b.a,t,i),q=prob(a.b,b.b,t,i);
   R V=i*mean(a.a,a.b),H=mean(b.a,b.b),K=mean(x,y);
   R den=mean(D(i*a.a,b.a,t),D(i*a.b,b.b,t));
   R dk=((1-K*t*V)*b.d+i*(1-K*t*(H-2*V))*a.d)/den;
   R dp=i*((t*H+(2-t*(sq(a.a)+a.a*a.b+sq(a.b)))*H/(b.a*b.b))*a.d+
     (t*mean(a.a,a.b)-mean(a.a*(2-t*sq(a.a)),a.b*(2-t*sq(a.b)))/(b.a*b.b))*b.d)/4;
   if(Dlt.l>0){
      dk=meet(dk,(y-x)/Dlt);
      dp=meet(dp,(q-p)/Dlt);
   }
   return {{x,y,dk},{p,q,dp}};
 }
 R mom(R v){
   R T=t*sq(v);
   return sq(v)+(1-sq(v))*sq(1-T)/(sq(2-T)-T*t);
 }
 R speed(R v,R b){
   R T=t*sq(v),u=1-T;
   return cap((1-T/2)/4,4*sq(u)*u/((sq(2-T)-T*t)*(sq(2-T)-T*t*sq(b))));
 }
 R slope(R v,R b){
   R T=t*sq(v),k=cut(t*(sq(b)-sq(v))/(1-T),0,S),A=4-k*T;
   return cap((3+T)/4,1-(1-T)*(1+k)/A+k*(1-T)*(k-T)/sq(A));
 }
 bool checkBox(Box B,bool high){
   R s=B[0],z=B[1];t=B[2];Dlt=1-z;
   R x=high?1-(1-s)*(1-z):s;
   if(!high&&x.l>z.h)return true;
   if((high?x.h:z.h)*6<5*S)return true;
   if(bias(x/2,1,t,1).l>z.h)return true;
   if(!high)x.h=min(x.h,z.h);
   R r=high?z:x,b=high?x:z,L=high?s:R(0);
   for(int i=1;i<4;i++)w[i]=B[i+2];
   R a=x/2;
   // Costs in the through-three comparison.
   R M=mom(right(a));
   M.h=min(M.h,(sq(right(a))+(1-sq(right(a)))/4).h);
   R cost=blend(L,(x+z)*slope(right(a),b)/4,(1+b)*speed(a,b));
   I ans=((1-M/z-cost)/2).l;
   for(int i:{1,-1}){
     Step U=vote({a,r/2,0-L/2},{1,b,L-1},i);
     if(i==1)U.u.a.h=min(z.h,U.u.a.h);
     for(int j:{1,-1}){
       Step V=vote(U.u,{z,1,1},j);
       Pair p=product(U.p,V.p);
       R J=U.p.a*sq(D(j*U.u.a,z,t))/(4*z);
       Pair H=run(V.u,1,i<0?1:(j>0?3:-1),p.a,J);
       ans+=H.d.l+(p.d*H.b).l;
     }
   }
   return ans>0;
 }
};

void rec(Box b,bool hi,int dep=0){
 if(++nodes>12000000||dep>98){
   printf("[FAIL] active mode %d unresolved at %lld depth %d",hi,nodes,dep);for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(Active{}.checkBox(b,hi)){deep=max(deep,I(dep));return;}
 const int W[]={2,4,1,2,2,1};
 int k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;rec(b,hi,dep+1);
 b[k]={m,h};rec(b,hi,dep+1);
}
int main(){
 R u(0,S),h(0,3*S/8);for(int m=0;m<=1;m++){
  nodes=deep=0;
  rec({u,R(m?5*S/8:5*S/6,7*S/8),u,h,h,h},m);
  printf("[PASS] active mode%d %lld nodes, depth %lld\n",m,nodes,deep);fflush(stdout);
 }
}
