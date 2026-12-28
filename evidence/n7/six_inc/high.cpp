// Stronger fifth voter, no suppression after two confirmations.
#define SIX_INC_IMPORT
#include "verify.cpp"
using Cub=std::array<R,3>;
R point(I v){return R(v,v);}
R beta0(R a){return (12-4*a+sq(a))/16;}
void sqrtCheck(R u,R t,int dep=0){
 R Q=prob(u,1,t,-1),s=bias(u,1,t,-1);
 R A=(2+t*(1-3*sq(u)))/4;
 R h=plus(2-t*(1+2*u-sq(u)))/sq(D(0-u,1,t));
 if((5*(sq(h)*Q/2+sq(plus(A-Q*h/(1-s)))*(1-s)/(8*Q))).h<=S)return;
 check(dep<40);
 if(u.h-u.l>=t.h-t.l){
   I m=(u.l+u.h)/2;sqrtCheck({u.l,m},t,dep+1);sqrtCheck({m,u.h},t,dep+1);
 }else{
   I m=(t.l+t.h)/2;sqrtCheck(u,{t.l,m},dep+1);sqrtCheck(u,{m,t.h},dep+1);
 }
}
struct Bound{
 R weight,tilt;
 I lo=10*S,hi=-10*S;
 void H(R v,R r,R a){lo=min(lo,(v+tilt*r+weight*a/2).l);}
 void F(R v,R r,R a){hi=max(hi,(v+tilt*r+weight*a/2).h);}
};
// Bounds on V', vV'-V, V''. Use H for both extra gains, F for confirmation only.
Bound tail(R v,R c,R d,R t,R weight,R tilt,bool high){
 Bound h{weight,tilt};
 if(v.h>=c.l){h.H(2,0,0);h.F(2,0,0);}
 if(v.l>=c.h)return h;
 c=lower(c,v.l);v=upper(v,c.h);
 R r=bias(v,c,t,1),s=bias(v,c,t,-1);
 R V0=2*v/c,B0=(sq(v)-sq(c))/c,Y0=2/c;
 if(d.l<=r.h)h.F(V0,B0,Y0);
 R p=prob(v,c,t,1),q=1-p,dd=D(v,c,t),pp=(2+t*(sq(c)-3*sq(v)))/(4*c);
 R k=(2+t*(sq(v)+2*v*c-sq(c)))/dd,uh=(c+v)*k/(4*c);
 if(!high&&d.h>=r.l){
    R e=lower(d,r.l);
    R l=plus(1-r/e),g=plus(e-r)*l;
    R df=V0+pp*g-2*uh*l;
    R a=B0+(v*pp-p)*g-2*v*uh*l;
    R b=(2-(1+3*t*v*r)*l-3*t*v*g/2+r*sq(k)/(2*e))/c;
    h.F(df,a,b);
    R z=t*sq(v),T=t*sq(c),m=cut(t*plus(sq(c)-sq(v))/(1-z),0,S);
    R den=4-m*z;
    R M=1-(1-z)*(1+m)/den+m*(1-z)*(m-z)/sq(den);
    M=big(M,beta0(T));
    R curv=2*z*(sq(m)*m+16-8*m+4*z*(1-m))/(sq(den)*den);
    R inc=plus(sq(c)-sq(v))*sq(1-z)/(sq(2-z)-z*T);
    R a0=(2*sq(v)*M-sq(v)-inc-sq(e))/e;
    h.H(2*v*M/e,a0,2*(M+2*curv)/e);
 }
 if(d.l<=s.h)h.H(V0,B0,Y0);
 if(d.h>=s.l&&d.l<=r.h){
    R e=cut(d,s.l,r.h),gap=plus(e-s);
    R b=plus(2-t*(sq(c)+2*c*v-sq(v))),a=D(0-v,c,t);
    R C=(c-v)*b/(4*c*a);
    R l=e.l?plus(1-s/e):R(0,S);
    R H1=V0+l*(2*C-pp*gap);
    R A=B0+l*(2*v*C-(v*pp+q)*gap);
    R H2=(2-l*(1-3*t*v*(e+s)/2))/c;
    if(e.h)H2=H2+(c-v)*sq(b)/(2*c*sq(a)*a*right(e));
    h.H(big(H1,V0*beta0(t*sq(c))),A,big(H2,1/c));
 }
 return h;
}
struct Window{
 I phi=10*S,h=10*S,psi=0,j=0,totalLo=0,totalHi=0;
 void sample(int i,I lo,I hi,int m,I dmin){
   I prev=i>1?up(totalHi,i-1):hi;
   h=min(h,lo);j=max(j,hi);totalLo+=lo;totalHi+=hi;
   phi=min(phi,down(totalLo,i));
   if(6LL*i*S>=m*dmin)psi=max({psi,prev,up(totalHi,i)});
 }
 bool checklo(R t){
    R a=point(phi),u=point(psi)+point(j-psi)/16;
    R L=a*beta0(right(t)/4)-(a-point(h))/4;
    R U=big(u,u*(3+right(t)/4)/4+(point(j)-u)/4);
    return (12*L-5*U).l>0;
 }
 bool checkhi(R t){
    R a=point(phi),u=point(psi)+point(j-psi)/16;
    for(R T:{R(0),right(t)}){
       R f=12*R(1)/5+29*T/50;
       R A=f*a-u,B=f*(a-point(h))+point(j)-u;
       if(A.l<=0)return false;
       R y=big(2-right(t),cap(2,B/A));
       R v=A/2+(A*sq(y)-2*B*y)/16-u*13*T/80;
       if((100*v).l<=21*S)return false;
    }
    return true;
 }
};
bool accept(Cub box,int m){
 auto [t,c,d]=box;
 R r=bias(R(1)/2,c,t,1);
 if(d.l>r.h)return true;
 d=upper(d,r.h);
 Window win;
 for(int i=1;i<=3*m;i++){
   R u((i-1)*S/(4*m),up(i*S,4*m));
   R a=bias(u,1,t,1),b=bias(u,1,t,-1);
   R D1=D(u,1,t),D2=D(0-u,1,t);
   R m1=plus(2+t*(2*u+sq(u)-1))/D1,m2=plus(2-t*(2*u+1-sq(u)))/D2;
   R x=a*sq(m1),y=b*sq(m2);
   Bound A=tail(a,c,d,t,x,3*t*u,true),B=tail(b,c,d,t,y,0-3*t*u,false);
   win.sample(i,down(A.lo+B.lo,4),up(A.hi+B.hi,4),m,d.l);
   if(i==2*m&&!win.checklo(t))return false;
 }
 return win.checkhi(t);
}
void sweep(Cub box,int dep=0){
 if(++nodes>100000||dep>54){
    printf("[FAIL] high %lld dep=%d",nodes,dep);
    for(auto r:box)printf(" %.6f-%.6f",double(r.l)/S,double(r.h)/S);
    puts("");exit(1);
 }
 int m=dep<12?8:dep<18?16:dep<24?32:dep<33?64:dep<42?128:256;
 if(accept(box,m)){deep=max<I>(deep,dep);leaves++;return;}
 int wt[]={1,3,2};int k=0;
 for(int i=1;i<3;i++)if((box[i].h-box[i].l)*wt[i]>(box[k].h-box[k].l)*wt[k])k=i;
 Cub a=box;I mid=(a[k].l+a[k].h)/2;check(mid>a[k].l);
 a[k].h=mid;box[k].l=mid;sweep(a,dep+1);sweep(box,dep+1);
}
int main(){sqrtCheck({0,3*S/4},{0,S});sweep({R(0,S),R(S/2,S),R(0,3*S/4)});printf("[PASS] high %lld %lld\n",leaves,deep);}

