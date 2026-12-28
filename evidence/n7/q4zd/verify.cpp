#define N7_ZD_BASE_ONLY
#include "../six_zd/verify.cpp"
namespace latehigh {
struct T{R a,b,s;};
T operator+(T x,T y){return {x.a+y.a,x.b+y.b,x.s+y.s};}
R meet(R x,R y){return {max(x.l,y.l),min(x.h,y.h)};}
T prod(T x,T y){
 return {x.a*y.a,x.b*y.b,meet(x.s*y.a+x.b*y.s,x.s*y.b+x.a*y.s)};
}
T inc(R h,T x){return {gain(h,x.a),gain(h,x.b),0-2*x.s*frac(h,hull(x.a,x.b))};}
T sixth(T x,R z,R d,R e,R t,int a){
 // The sixth ability drops from d to z. Confirmation by voter 4 can force copying.
 auto [v,w,r]=x;
 if(v.l>=d.h&&w.l>=z.h)return {0,0,0};
 T value={gain(d,v),gain(z,w),bound(z,d,v,w,r)};
 // bound is one-sided, so retain the full upper secant for subsequent products.
 R range=hull(frac(d,v),frac(z,w));
 R raw=range*(range-2*(1+r));
 value.s={max(value.s.l,raw.l),raw.h};
 int i=-a;
 R V=lo(v,d),W=lo(w,z);
 R D=v.h<=d.l&&w.h<=z.l?r:hull(r,-1);
 
 R q=prob(V,d,t),p=prob(W,z,t);
 R dp=i*(V*(2-t*(V*V+z*d))/(z*d)+D*(2+t*(z*z-V*V-V*W-W*W))/z)/4;
 T mass=i>0?T{q,p,dp}:T{1-q,1-p,dp};
 R K=i>0?plusK(V,d,t):km(V,d,t),J=i>0?plusK(W,z,t):km(W,z,t);
 if(e.h<=min(K.l,J.l))return value;
 R avg=mean(K,J);
 R der=(i*t*avg*mean(V,W)-1+i*D*(1-t*avg*(mean(z,d)-i*(V+W))))/mean(den(i*V,d,t),den(i*W,z,t));
 return value+prod(mass,inc(e,{K,J,der}));
}
T fifth(T x,R z,R d,R c,R e,R t,int m){
 auto [v,w,r]=x;
 if(v.l>=c.h&&w.l>=c.h)
    return m==2?T{0,0,0}:sixth(x,z,d,e,t,1+m);
 T value=inc(c,x);
 R V=lo(v,c),W=lo(w,c),D=v.h<=c.l&&w.h<=c.l?r:hull(r,0);
 R q=prob(V,c,t),p=prob(W,c,t);
 R l=pt(min(v.l,w.l));
 R dp=D*(2+t*(c*c-V*V-V*W-W*W))/(4*hi(c,l));
 for(int i:{1,-1}){
   if(m*i==2)continue;
   auto mass=i>0?T{q,p,dp}:T{1-q,1-p,0-dp};
   R K=i>0?plusK(V,c,t):km(V,c,t),J=i>0?plusK(W,c,t):km(W,c,t);
   R der=i*D*(1-t*mean(K,J)*(c-i*(V+W)))/mean(den(i*V,c,t),den(i*W,c,t));
   if(i>0){K=plusK(v,c,t);J=plusK(w,c,t);der=der+r-D;}
   value=value+prod(mass,sixth({K,J,der},z,d,e,t,1+i*m));
 }
 return value;
}
I conditional(A a,int k){
 auto [u,z,d,c,e,t]=a;bool agree=k;
 R l=1-t*u*u,D=4*l-t*t*u*u*(d*d-u*u),F=4*l-t*t*u*u*(z*z-u*u);
 R ans=4*l*l*l*(d+z)/(D*F);
 for(int i:{1,-1}){
    R v=i*u,r=i>0?plusK(u,z,t):km(u,z,t),rp=i>0?plusK(u,d,t):km(u,d,t);
    R A=i>0?prob(u,z,t):1-prob(u,z,t),Ap=i>0?prob(u,d,t):1-prob(u,d,t);
    R dA=(0-v)*(2-t*(v*v+z*d))/(4*z*d);
    R dr=2*l/(den(v,z,t)*den(v,d,t));
    for(int j:{1,-1}){
      int m=1+j*(1+(agree?2*i:0));
      if(m==4||(m==2&&j==1))continue;
      R h=j>0?plusK(r,1,t):km(r,1,t),hp=j>0?plusK(rp,1,t):km(rp,1,t);
      
      R b=j>0?prob(r,1,t):1-prob(r,1,t),bp=j>0?prob(rp,1,t):1-prob(rp,1,t);
      R V=j*r,U=j*rp;
      R db=(2+t*(1-V*V-V*U-U*U))*j*dr/4;
      R dh=(1-h*t*(1-V-U))*j*dr/den(U,1,t);
      T path=prod(prod({A,Ap,dA},{b,bp,db}),fifth({h,hp,dh},z,d,c,e,t,m));
      if(d.l>z.h)path.s=meet(path.s,(path.b-path.a)/(d-z));
      ans=ans+path.s;
    }
 }
 return ans.l;
}
I nn,dd,covered;
void walk(A a,int k,int dep=0){
 auto &z=a[1],&d=a[2],&c=a[3],&e=a[4];
 z.h=min(z.h,d.h);d.l=max(d.l,z.l);
 e.h=min(e.h,c.h);c.l=max(c.l,e.l);
 if(z.h<z.l||e.h<e.l)return;
 if(++nn>25000000||dep>64){
  printf("[FAIL] nodes%lld depth%d",nn,dep);
  for(auto x:a)printf(" %g:%g",double(x.l)/S,double(x.h)/S);puts("");exit(1);
 }
 if(conditional(a,k)>0){covered++;dd=max<I>(dd,dep);return;}
 int wt[]={6,5,5,4,2,2},j=0;
 for(int i=1;i<6;i++)if(wt[i]*(a[i].h-a[i].l)>wt[j]*(a[j].h-a[j].l))j=i;
 I mid=(a[j].l+a[j].h)/2;check(mid>a[j].l);
 A f=a;f[j].h=a[j].l=mid;
 walk(a,k,dep+1);walk(f,k,dep+1);
}
}
#ifndef Q4ZD_SAMPLE
int main(){
 using namespace latehigh;
 R h(S/2,S),w(0,S/2),d(8*S/13,S),t(0,S);
 for(int i=0;i<2;i++){
   nn=dd=covered=0;
   walk({R(0,i?3*S/8:S/4),h,d,w,w,t},i);
   printf("[PASS] sector%d visits%lld covered%lld depth%lld\n",i,nn,covered,dd);fflush(stdout);
 }
}
#endif

