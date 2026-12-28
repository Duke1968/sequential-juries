// Swapping ballots two and three when z,w >= 3/4.
// See README.md for the stopped objective and the alternative final swap.
#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
struct Sec:Eval{
 R momentL(R X,R h){
   auto ev=[](R X,R h,R t){
      R T=t*X,F=1-T,K=cap(1,t*(1-X)/F),J=cap(1,t*(sq(h)-X)/F);
      return 4*F/((4-K*T)*(4-J*T));
   };
   return R(ev(right(X),left(h),right(t)).l,ev(left(X),right(h),left(t)).h);
 }
 R slope(R X,R h){
   auto ev=[](R T,R k){
     R A=1-T,D=4-k*T;
     return 1-A*(1+k)/D+k*A*(k-T)/sq(D);};
   R T=t*X,k=cut(t*(sq(h)-X)/(1-T),0,S);
   return R(ev(left(T),right(k)).l,ev(right(T),left(k)).h);
 }
 R before(R a,R z){
   R x=momentL(sq(a),z),P=prob(a,1,t,1),Q=prob(a,z,t,1);
   R A=bias(a,1,t,1),B=bias(a,1,t,-1),C=bias(a,z,t,1),D1=bias(a,z,t,-1);
   R s=slope(sq(A),z),f=slope(sq(B),z),E=blend(Q,momentL(sq(C),z),momentL(sq(D1),z));
   R l=-2*(1-t*sq(a))/(D(0-a,1,t)*D(0-a,z,t));
   R dp=a*(2-t*sq(a)-t*z)/(4*z);
   R J=plus(s-f);
   R F=0-l*(B+D1),G=dp*plus(sq(A)-sq(B)),Z=F*(1-Q)-G;
   return ((1+z)*(E-s*x)+Z*J)/(2*w[1]);
 }
 bool yes(Box B){
 R x=B[0],z=B[1];t=B[2];Dlt=1-z;
 for(int i=1;i<4;i++)w[i]=B[i+2];
 R a=x/2;
 // Through four, treating ballot four as active everywhere for now.
 I ans=before(a,z).l, tail=0; R c=w[2],d=w[3]; bool alt=c.h<=d.l;
 for(int i:{1,-1}){
  R u=bias(a,1,t,i),v=bias(a,z,t,i);
  R p=prob(a,1,t,i),q=prob(a,z,t,i);
  R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
  R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
  for(int j:{1,-1}){
   R r=bias(u,z,t,j),s=bias(v,1,t,j);
   R pa=prob(u,z,t,j),pb=prob(v,1,t,j);
   R E=j*mean(u,v),A=mean(r,s),V=mean(z,1);
   R dr=(1-A*t*E+j*(1-A*t*(V-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
   R dpa=j*((t*V+(2-t*(sq(u)+u*v+sq(v)))*V/z)*du+t*mean(u,v)-mean(u*(2-t*sq(u)),v*(2-t*sq(v)))/z)/4;
   R dm=dp*pa+q*dpa;
    R h=w[1];
   // Omitted fourth gain outside the active region.
   bool clip=max(r.h,s.h)>h.l;
   if(clip){
     R L=plus(r-h),T=plus(s-h),Y=hull(L,T);
     ans-=((dm*sq(T)+p*pa*dr*2*Y)/(2*h)).h;
   }
   for(int e:{1,-1}){
    if(i>0&&j>0&&e>0)continue;
    if(clip)check(e<0&&i>0&&j>0);
    R R0=cap(r,h),S0=cap(s,h);
    R y=bias(R0,h,t,e),b=bias(S0,h,t,e),P=prob(R0,h,t,e),Q=prob(S0,h,t,e);
    // Alternative: reverse the final two, retaining the old prefix.
    if(alt){
      if(y.l<c.h)tail-=(p*pa*P*plus(sq(c)-sq(y))).h;
      else if(e*(i<0?1:(j>0?3:-1))==1)tail+=(4*p*pa*P*sq(plus(d-y))).l;
    }
    R dr0=clip?hull(dr,0):dr;
    R dy=e*(1-mean(y,b)*t*(h-e*(R0+S0)))*dr0/mean(D(e*R0,h,t),D(e*S0,h,t));
    R dP=e*(2+t*(sq(h)-sq(R0)-R0*S0-sq(S0)))*dr0/(4*h);
    R dmass=dm*P+q*pb*dP;
    R J=p*pa*sq(D(e*R0,h,t))/(4*h);
    // Common conditional continuation from ballot five.
    Pair T=run({y,b,dy},2,1+e*((i<0?1:(j>0?3:-1))),p*pa*P,J);
    ans+=T.d.l+(dmass*T.b).l;
   }
  }
 }
 return ans>0||tail>0;
 }
};
I n=0;
const int W[]={2,4,3,3,2,1};
void search(Box b,int dep=0){
 if(++n>150000000||dep>75){
   printf("[FAIL] at %lld depth %d",n,dep);for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(Sec{}.yes(b)){deep=max(deep,I(dep));return;}
 int k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;search(b,dep+1);
 b[k]={m,h};search(b,dep+1);
}
int main(){
 R unit(0,S),high(3*S/4,S);
 search({unit,high,unit,high,unit,unit});
 printf("[PASS] two strong successors, %lld nodes, depth %lld\n",n,deep);
}
