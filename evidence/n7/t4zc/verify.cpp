#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
R operator*(R a,R b){
 I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return {floorq(min(min(x,y),min(z,w)),S),ceilq(max(max(x,y),max(z,w)),S)};
}
R operator/(R a,R b){
 check(b.l>0);
 return {floorq(a.l*S,a.l>=0?b.h:b.l),ceilq(a.h*S,a.h>=0?b.l:b.h)};
}
R pt(I x){return {x,x};}
R mean(R x,R y){return half(x+y);}
R den(R v,R w,R t){return 2+t*v*(w-v);}
R lo(R a,R b){return {min(a.l,b.l),min(a.h,b.h)};}
R hi(R a,R b){return {max(a.l,b.l),max(a.h,b.h)};}
R hull(R a,R b){return {min(a.l,b.l),max(a.h,b.h)};}
R pos(R a){return hi(0,a);}
R mix(R p,R a,R b){
 I u=a.l>=b.l?p.l:p.h,v=a.h>=b.h?p.h:p.l;
 return {floorq(u*a.l+(S-u)*b.l,S),ceilq(v*a.h+(S-v)*b.h,S)};
}
R gain(R d,R x){
 return {4*g(d.l,x.h),4*gainup(d.h,x.l)};
}
R frac(R d,R a){
 return {d.l<=a.h?0:down(S*(d.l-a.h),d.l),d.h<=a.l?0:up(S*(d.h-a.l),d.h)};
}
// Adapted from six_zc. The incumbent has two final voters of ability d.
struct Deriv{
 R score,v,t;
 A grad;
};
struct Tree{
 A a;
 R t;
 bool old;
 // Ratio-coordinate derivative of gain at six and (incumbent only) seven.
 Deriv final(R v,R h,int m){
   Deriv o{};
   if(v.l>=h.h)return o;
   R w=frac(h,v),u=1-w;
   o.score=gain(h,v);o.v=0-2*w;o.grad[5]=1-u*u;
   if(!old)return o;
   int i=-m;
   R L=t*h*h,j=1-i*u,D=2+i*L*u*j,P=(1+i*u)*D/4;
   R a=lo(1,j*(1+i*L*u)/D);
   R F=P*a*a;
   R U=a*(a*i*(2+L*(1-3*u*u))/4-(1+i*u)*i*(1-(1-a)*L*(1-2*i*u))/2);
   R T=a*(a*i*u*(1-u*u)/4+(1+i*u)*(1-a)*i*u*j/2);
   o.score=o.score+h*F;o.v=o.v+U;o.grad[5]=o.grad[5]+F-u*U+2*L*T;o.t=h*h*h*T;
   if(v.h>=h.l){
     o.score=hull(0,o.score);o.v=hull(0,o.v);o.grad[5]=hull(0,o.grad[5]);o.t=hull(0,o.t);
   }
   return o;
 }
 void push(Deriv& o,R u,R h,R M,int i,int k,R r,R slope){
    R D=den(i*u,h,t);
    R du=(1-r*t*(h-2*i*u))/D;
    R dh=(1-r*t*i*u)/D;
    R dt=(0-r*i*u*(h-i*u))/D;
    o.v=o.v+M*i*du*slope;
    o.grad[k]=o.grad[k]+M*dh*slope;
    o.t=o.t+M*dt*slope;
 }
 Deriv get(R u,int k,int m){
    Deriv o{};
    R h=a[k];
    if(k==5)return final(u,h,m);
    if(k==4&&u.l>=h.h)return o;
    bool crossed=k==4&&u.h>=h.l;
    R v=u;
    if(crossed){
       h.l=max(h.l,u.l);
       v.h=min(v.h,h.h);
    }
    R plus=plusK(v,h,t),minus=km(v,h,t),p=prob(v,h,t);
    Deriv x{},y{};
    if(k+1+abs(1+m)<8)x=get(plus,k+1,1+m);
    if(k+1+abs(1-m)<8)y=get(minus,k+1,1-m);
    o.score=mix(p,x.score,y.score);
    o.t=mix(p,x.t,y.t);
    for(int i=k+1;i<6;i++)o.grad[i]=mix(p,x.grad[i],y.grad[i]);
    R delta=x.score-y.score;
    o.v=delta*(2+t*(h*h-3*v*v))/(4*h);
    o.grad[k]=delta*v*(t*(v*v+h*h)-2)/(4*h*h);
    o.t=o.t+delta*v*(h*h-v*v)/(4*h);
    push(o,v,h,p,1,k,plus,x.v);
    push(o,v,h,1-p,-1,k,minus,y.v);
    if(k==3){
        o.score=o.score+v*v;
        o.v=o.v+2*v;
    }
    if(k==4){
       o.score=o.score+gain(h,v);
       R w=frac(h,v);
       o.v=o.v-2*w;o.grad[k]=o.grad[k]+w*(2-w);
       if(crossed){
         o.score=hull(o.score,0);o.v=hull(o.v,0);o.t=hull(o.t,0);
         o.grad[4]=hull(o.grad[4],0);o.grad[5]=hull(o.grad[5],0);
       }
    }
    return o;
 }
 Deriv go(){
    Deriv f=get(half(a[0]),1,1);
    f.grad[0]=half(f.v);f.grad[3]=f.t;
    return f;
 }
};
// Promotion uses the active through-four formulas and clipped probability
// secants of q4zd, with ballot five changing instead of ballot six.
namespace swap_test {
R diff(R z,R c,R a,R b,R da){
 R k=pt(S+da.h),L=hull(frac(c,a),frac(z,b));
 R r=hi(pt(L.l),lo(pt(L.h),k));
 return r*(r-2*k);
}

R bound(R e,R f,R a,R b,R da){
 R A=frac(f,a),B=frac(e,b);
 R u=(A+B)*lo(0,-1-da)+A*B;
 if(f.l>e.h)u=hi(u,(gain(e,b)-gain(f,a))/(f-e));
 return hi(u,diff(e,f,a,b,da));
}
struct T{R a,b,s;};
T operator+(T x,T y){return {x.a+y.a,x.b+y.b,x.s+y.s};}
R meet(R x,R y){return {max(x.l,y.l),min(x.h,y.h)};}
T prod(T x,T y){
 return {x.a*y.a,x.b*y.b,meet(x.s*y.a+x.b*y.s,x.s*y.b+x.a*y.s)};
}

R rel; // e/d, common to both orders
R terminal(R v,R d,R t,int i){
 R j=gain(d,v);
 if(v.l>=d.h)return j;
 R v0=lo(v,d),k=i>0?plusK(v0,d,t):km(v0,d,t),q=prob(v0,d,t);
 j=j+(i>0?q:1-q)*gain(d*rel,k);
 return j;
}
T last(T v,R d,R t,int m){
 if(min(v.a.l,v.b.l)>=d.h)return {0,0,0};
 int i=-m;
 R a=terminal(v.a,d,t,i),b=terminal(v.b,d,t,i);
 R h=hull(v.a,v.b),u=1-frac(d,h),L=t*d*d;
 R k=lo(1,(1+i*u)/den(i*u,1,L));
 R w=frac(rel,k);
 R der=0-2*(1-u)+i*w*(pos(rel-k)*(2+L*(1-3*u*u))/4-(1+i*u)*(1-k*L*(1-2*i*u))/2);
 if(h.h>=d.l)der=hull(0,der);
 return {a,b,der*v.s};
}
T fifth(T x,R z,R d,R c,R t,int m){
 auto [v,w,r]=x;
 if(v.l>=d.h&&w.l>=z.h)return {0,0,0};
 T value={gain(d,v),gain(z,w),bound(z,d,v,w,r)};
 // bound is one-sided, so retain the full upper secant for subsequent products.
 R range=hull(frac(d,v),frac(z,w));
 R raw=range*(range-2*(1+r));
 value.s={max(value.s.l,raw.l),raw.h};

 R V=lo(v,d),W=lo(w,z);
 R D=v.h<=d.l&&w.h<=z.l?r:hull(r,-1);
 R q=prob(V,d,t),p=prob(W,z,t);
 for(int i:{1,-1}){
   if(m==2*i)continue;
   R dp=i*(V*(2-t*(V*V+z*d))/(z*d)+D*(2+t*(z*z-V*V-V*W-W*W))/z)/4;
   T mass=i>0?T{q,p,dp}:T{1-q,1-p,dp};
   R K=i>0?plusK(V,d,t):km(V,d,t),J=i>0?plusK(W,z,t):km(W,z,t);
   if(c.h<=min(K.l,J.l))continue;
   R avg=mean(K,J);
   R der=(i*t*avg*mean(V,W)-1+i*D*(1-t*avg*(mean(z,d)-i*(V+W))))/mean(den(i*V,d,t),den(i*W,z,t));
   value=value+prod(mass,last({K,J,der},c,t,1+i*m));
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
      if(m==4)continue;
      R h=j>0?plusK(r,1,t):km(r,1,t),hp=j>0?plusK(rp,1,t):km(rp,1,t);
      
      R b=j>0?prob(r,1,t):1-prob(r,1,t),bp=j>0?prob(rp,1,t):1-prob(rp,1,t);
      R V=j*r,U=j*rp;
      R db=(2+t*(1-V*V-V*U-U*U))*j*dr/4;
      R dh=(1-h*t*(1-V-U))*j*dr/den(U,1,t);
      T path=prod(prod({A,Ap,dA},{b,bp,db}),fifth({h,hp,dh},z,d,c,t,m));
      if(d.l>z.h)path.s=meet(path.s,(path.b-path.a)/(d-z));
      ans=ans+path.s;
    }
 }
 return ans.l;
}

bool test(A o){
 auto [x,y,z,c,d,t]=o;
 R q=half(x),p=prob(q,y,t);
 I f=conditional({plusK(q,y,t),z,c,d,0,t},1);
 I g=conditional({km(q,y,t),z,c,d,0,t},0);
 I r=f>g?p.l:p.h;
 return r*f+(S-r)*g>0;
}
bool passes(A o,int n){
 for(int k=0;k<n;k++){
    rel=R(k*S/n,(k+1)*S/n);
    if(!test(o))return false;
 }
 return true;
}
}
#include "bonus.hpp"
I visits,centers,directs,exempts,highdepth;
I upper(A a,R t){
 auto [x,y,z,m,c,d]=a;
 R seq[]={y,z,1,pt(c.h),pt(d.h),pt(d.h)};
 I w[]={y.h,z.h,S,c.h,d.h,d.h};
 return up(x.h,4)+future(x.h/2,t.l,w,6)-loss(half(x),1,0,seq,t);
}
int split;
// Free choice of one fixed rival per box.
bool bound(A o){
 split=-1;
 auto [x,y,z,c,d,t]=o;
 A a={x,y,z,1,c,d},b={y,z,c,1,x,d};
 I old=upper(a,t);
 if(lower(b,t,4)>old||lower(b,t)>old||lower({x,z,c,1,y,d},t)>old){directs++;return true;}
 if(y.h>=3*S/8&&swap_test::passes(o,1)){exempts++;return true;}
 A q,r;
 int ord[]={1,2,4,3,0,5};
 for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 for(int i=0;i<6;i++)r[i]=q[ord[i]];
 R mid=pt((t.l+t.h)/2);
 I gap=4*(lower(r,mid)-upper(q,mid));
 A alt={q[0],q[2],q[4],1,q[1],q[5]};
 if(lower(alt,mid)>lower(r,mid)){
   r=alt;ord[0]=0;ord[4]=1;b={x,z,c,1,y,d};gap=4*(lower(r,mid)-upper(q,mid));
 }
 if(t4zc_bonus::enable&&x.h>=3*S/8&&z.l<=3*S/4&&t.l<S/4&&d.h>=S/4)
    gap+=t4zc_bonus::more7(a,b,t);
 if(gap<=0)return false;
 auto f=Tree{a,t,true}.go(),g=Tree{b,t,false}.go();
 a[3]=t;q[3]=mid;I loss=0;int tr[]={0,1,2,5,3,4};
 for(int i=0;i<6;i++){
   int j=ord[i];
   I v=-((g.grad[i]-f.grad[j])*(a[j]-q[j])).l;gap-=v;
   if(v>loss&&a[j].h-a[j].l>=2){split=tr[j];loss=v;}
 }
 if(gap<=0)return false;centers++;return true;
}
void visit(A a,int dep=0){
 auto &[x,y,z,c,d,t]=a;
 x.l=max(x.l,d.l);y.l=max(y.l,x.l);x.h=min(x.h,y.h);d.h=min(d.h,x.h);
 z.h=min(z.h,c.h);c.l=max(c.l,z.l);
 for(auto v:a)if(v.l>v.h)return;
 if(++visits>120000000||dep>=60){
  printf("[FAIL] %lld depth%d",visits,dep);for(auto v:a)printf(" %.5f-%.5f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 highdepth=max<I>(highdepth,dep);
 if(bound(a))return;
 if(dep>=26&&swap_test::passes(a,2)){exempts++;return;}
 if(z.l<3*S/4&&dep>=32){
   int parts=dep>=45?32:dep>=39?16:dep>=35?8:4;
   if(swap_test::passes(a,parts)){exempts++;return;}
 }
 int W[]={2,4,8,8,3,4},k=0;
 for(int j=1;j<6;j++)if(W[j]*(a[j].h-a[j].l)>W[k]*(a[k].h-a[k].l))k=j;
 if(split>=0)k=split;
 I m=(a[k].l+a[k].h)/2;check(m>a[k].l);A b=a;a[k].h=b[k].l=m;
 visit(a,dep+1);visit(b,dep+1);
}

#ifndef T4ZC_PROBE
void check_panel(int j,int k){
 t4zc_bonus::enable=(j==3&&k==5);
 visits=centers=directs=exempts=highdepth=0;
 visit({R(9*S/64,S/2),R(max(9*S/64,j*S/8),(j+1)*S/8),R(k*S/8,(k+1)*S/8),R(8*S/13,S),R(0,S/2),R(0,S)});
 printf("[PASS] y=%d z=%d visits %lld direct %lld centered %lld promotion %lld depth %lld\n",j,k,visits,directs,centers,exempts,highdepth);
 fflush(stdout);
}
int main(int argc,char**argv){
 if(argc==3){
   int j=atoi(argv[1]),k=atoi(argv[2]);
   check(1<=j&&j<=3&&4<=k&&k<=7);check_panel(j,k);return 0;
 }
 check(argc==1);
 for(int j:{1,2,3})for(int k:{4,5,6,7})check_panel(j,k);
}
#endif
