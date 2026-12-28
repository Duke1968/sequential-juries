#define T4ZC_PROBE
#include "../t4zc/verify.cpp"
#include <vector>
namespace vs{
R inv(R v,R h,R t){return 2*(1-t*v*v)/(den(v,h,t)*den(v,1,t));}
R sec(R v,R k,R h,R t){return (2-t*(h*h-h*(v+k)-v*k))/(den(v,h,t)*den(k,h,t));}
R corr(R w,R b,R k,R t,R p){
 if(k.h<=b.l)return 0;
 R r=pos(k-b);
 R f=(1-t*w*w)/den(w,1,t);
 if(b.h<S)f=lo(f,r/(1-b));
 return p*r*f/b;
}
// Signed 3-1 comparison. Above b a leader-favored input can still
// gain from sorting. This lower bound increases with b.
R leader(R w,R b,R t){
 R P=1-prob(w,1,t),k=km(w,1,t);
 return pt((P*(4*k+gain(b,k))/(1-pt(b.l))).l);
}
R F(R w,R b,R t,int i){
 if(i>0&&w.l>=b.h)return 0;
 if(i<0&&w.l>=b.h)return leader(w,b,t);
 R clip;
 bool overlap=w.h>b.l;
 if(overlap){
   if(i<0)clip=leader(R(max(w.l,b.l),w.h),b,t);
   w.h=min(b.h,w.h);b.l=max(b.l,w.l);
 }
 R r=i*w,k=i>0?plusK(w,1,t):km(w,1,t);
 R p=i>0?prob(w,1,t):1-prob(w,1,t);
 R Z=t*w*w;
 R V=(1+b*b)*(2-Z)+2*b*(1-Z)-(1+b)*r*(2-Z-t*b)-2*w*w;
 R J=(1-Z)*(1-Z)*V/(4*b*den(r,1,t)*den(r,b,t))-corr(r,b,k,t,p);
 if(k.l<b.h){
   R v=i>0?plusK(w,b,t):km(w,b,t),K=lo(k,b);
   R L=inv(v,b,t)-sec(K,v,b,t)*inv(r,b,t);
   if(L.l<0)J=J-2*(i>0?prob(w,b,t):1-prob(w,b,t))*prob(v,1,t)*frac(b,plusK(v,1,t))*pos(0-L);
 }
 J=pos(J);
 return overlap?lo(J,clip):J;
}
// Tie comparison. H and X store the optional tangent correction.
R T(R w,R b,R t){
 if(w.l>=b.h)return 0;
 w.h=min(w.h,b.h);b.l=max(b.l,w.l);
 R U=1-t*w*w,V=4*U-t*t*w*w*(1-w*w),W=4*U-t*t*w*w*(b*b-w*w);
 check(V.l>0&&W.l>0);
 R out=0-1+(w*w+(1-w*w)*U*U/V)/b+(1+b)*4*U*U*U/(V*W);
 R A[2],B[2],D[2],Y[2],H[2],X[2];int n=0;
 for(int i:{1,-1}){
  R r=i*w;
  R k=i>0?plusK(w,1,t):km(w,1,t),v=i>0?plusK(w,b,t):km(w,b,t);
  R p=i>0?prob(w,1,t):1-prob(w,1,t);
  out=out-corr(r,b,k,t,p);
  R u=km(v,1,t),Z=inv(r,b,t);
  R a=r*(2-t*(b+w*w))/(4*b);
  R M=(Z*(2+t*(b*b-k*k-k*v-v*v))+v*(2-t*(b+v*v)))/(4*b);
  R alpha=a*(1-prob(v,1,t))+p*M;A[n]=pos(alpha);
  Y[n]=u;
  R C=lo(k,b);
  R h=km(C,b,t);
  D[n]=mean(u,h);
  B[n]=0;
  if(k.l<b.h){
   R L=inv(0-v,b,t)+sec(0-C,0-v,b,t)*Z;
   R P=p*(1-prob(C,b,t));
   if(alpha.h<0&&k.h<b.l){
     P=(i>0?prob(w,b,t):1-prob(w,b,t))*(1-prob(v,1,t));
     H[n]=(0-alpha)*frac(b,h)*(2-frac(b,h));
     X[n]=lo(b,2*b*h/(b+h));
   }
   B[n]=2*P*pos(L);
  }
  n++;
 }
 R q;
 for(R e:{b,lo(b,D[0]),lo(b,D[1]),X[0],X[1]}){
  R L=0;
  for(int j:{0,1})L=L+B[j]*frac(e,D[j])-A[j]*gain(e,Y[j])+H[j]*pos(e-X[j]);
  q=lo(q,L);
 }
 return lo(0,out+q);
}
struct Paths{
 R x,y,z,c,t;
 R h,r,R0,j,ph,pr,pR,pj;
 void init(){
  R v=plusK(half(x),y,t),m=km(half(x),y,t),u=plusK(v,z,t),s=plusK(m,z,t),d=km(m,z,t),l=km(v,z,t);
  R q=prob(half(x),y,t),a=prob(v,z,t),b=prob(m,z,t);
  ph=q*a*(1-prob(u,1,t));pr=(1-q)*b*(1-prob(s,1,t));pR=(1-q)*(1-b)*(1-prob(d,1,t));pj=q*(1-a)*(1-prob(l,1,t));
  h=km(u,1,t)/c;r=km(s,1,t)/c;R0=km(d,1,t)/c;j=km(l,1,t)/c;
 }
};
}
namespace vs{
I n=0,ok=0,lim=2000000,cells=0,pan=0;
int dep=0;
struct Panel{
 R B,V;I step,N;
 std::vector<I> f,g,r;
 I visits=0,cap=20000;
 void grid(int h){
   step=S>>h;N=1+S/step;
   f.assign(2*N,S);g.assign(2*N,S);r.assign(2*N,0);
   for(I l=B.l;l<B.h;l+=step)for(I m=V.l;m<V.h;m+=2*step){
    R b(l,min(l+step,B.h)),t(m,min(m+2*step,V.h));
    for(I j=N/16;j<N;j++){
      R w(j*step,min(S,(j+1)*step));
      if(w.l<b.h){
       f[N+j]=min(f[N+j],F(w,b,t,1).l);
       r[N+j]=min(r[N+j],T(w,b,t).l);
      }else f[N+j]=0;
      g[N+j]=min(g[N+j],F(w,b,t,-1).l);
      cells++;
    }
   }
   for(auto v:{&f,&r,&g})for(int j=N-1;j>0;j--)(*v)[j]=min((*v)[2*j],(*v)[2*j+1]);
 }
 I low(std::vector<I>&v,R w){
   I L=max(N/16,w.l/step)+N,H=min(N-1,w.h/step)+N;
   check(L<=H);I q=S;
   while(L<=H){if(L%2)q=min(q,v[L++]);if(H%2==0)q=min(q,v[H--]);L/=2;H/=2;}
   return q;
 }
 bool pass(Paths q){
   I D=low(r,q.r),E=low(r,q.R0);
   if(D>=0&&E>=0)return true;
   I F=low(f,q.h),G=low(g,q.j);
   return F*q.ph.l+G*q.pj.l+D*min(q.pr.h,q.ph.h)+E*min(q.ph.h,min(q.pr.h,q.pR.h))>0;
 }
 bool go(A p,int d=0){
 auto&[x,y,z,c,b,t]=p;
 y.h=min(y.h,z.h),z.l=max(z.l,y.l);
 c.h=min(c.h,(pt(S/2)/b).h);
 t.l=max(t.l,(V/(c*c)).l);t.h=min(t.h,(V/(c*c)).h);
 if(max({y.h,z.h,c.h})*13<8*S)return true;
 for(R v:p)if(v.l>v.h)return true;
 if(n++>=lim){printf("[FAIL] cap %lld panels %lld cells %lld\n",n,pan,cells);exit(1);}
 Paths q{x,y,z,c,t};q.init();
 if(q.r.l>=b.h||pass(q)){ok++;dep=max(dep,d);return true;}
 if(d>42||visits++>cap)return false;
 I w=0;int k=0,weights[]={3,4,5,6,0,2};
 for(int i=0;i<6;i++){I v=weights[i]*(p[i].h-p[i].l);if(v>w)w=v,k=i;}
 I f=p[k].h,m=(p[k].l+f)/2;p[k].h=m;if(!go(p,d+1))return false;p[k]={m,f};return go(p,d+1);
 }
};
void solve(R B,R V,int d=0){
 if((B*B*V).l>S/4)return;
 Panel p{B,V};p.grid(7+d);pan++;
 if(p.go({R(0,S/2),R(S/2,S),R(S/2,S),R(S/2,S),B,R(0,S)}))return;
 if(d>=4){
  printf("[FAIL] %lld %lld %lld %d B %.6f V %.6f\n",n,pan,cells,d,double(B.l)/S,double(V.l)/S);exit(1);}
 I m=(B.l+B.h)/2,k=(V.l+V.h)/2;
 for(R b:{R(B.l,m),R(m,B.h)})for(R v:{R(V.l,k),R(k,V.h)})solve(b,v,d+1);
}
}
#ifndef V3LATE_PROBE
int main(int argc,char**argv){
 using namespace vs;
 check(argc<=2);
 int l=argc>1?atoi(argv[1]):2,h=argc>1?l:15;
 check(l>=2&&h<=15);
 I np=0,cnt=0,tables=0;
 for(int j=l;j<=h;j++){
  n=ok=pan=cells=0;
  for(int i=0;i<16;i++)solve(R(j*S/16,(j+1)*S/16),R(i*S/16,(i+1)*S/16));
  np+=n;cnt+=cells;tables+=pan;
 }
 printf("[PASS] v3late %d..%d histories %lld panels %lld cells %lld depth %d\n",l,h,np,tables,cnt,dep);
}
#endif
