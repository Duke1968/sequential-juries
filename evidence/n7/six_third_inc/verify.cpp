#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
struct Swap:Eval{
 R posterior(R u,R h,int i){
  R a=bias(cap(u,h),h,t,i);
  return i>0?big(a,u):a;
 }
 R hg(R x,R c,R d,int m){
   R p=prob(cap(x,c),c,t,1);
   return gain(x,c)+blend(p,m==2?R(0):gain(posterior(x,c,1),d),m==-2?R(0):gain(posterior(x,c,-1),d));
 }
 I reversal(R v,int m){
   R h=w[1],p=prob(cap(v,h),h,t,1);
   auto f=[&](int i){
     int j=i*m+1;
     if(abs(j)==4)return I(0);
     R r=posterior(v,h,i),c=w[2],d=w[3];
     I b=(hg(r,d,c,j)-hg(r,c,d,j)).l;
     return j!=0||r.l>=c.h?max<I>(0,b):b;
   };
   return mixlo(p,f(1),f(-1));
 }
 R slope1(R X){
   R T=t*X,k=cut(t*(1-X)/(1-T),0,S);
   auto f=[](R T,R k){R A=1-T,D=4-k*T;return 1-A*(1+k)/D+k*A*(k-T)/sq(D);};
   return R(f(left(T),right(k)).l,f(right(T),left(k)).h);
 }
 bool three(Box B){
   R x=B[0],r=B[1];t=B[2];Dlt=1-r;
   for(int i=1;i<=3;++i)w[i]=B[i+2];
   R T=t*sq(x),m=point(S/2);
   R P=prob(r/2,1,T,1),Q=prob(m,r,T,1);
   R L=(1+1/r)*(8-T*(1+sq(r)))/32;
   R DD=2*(24-T*(2*sq(r)+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1)));
   R DV=2*(8-T*(2*sq(r)+r+2))/((8+T*(1-sq(1-r)))*(8+T*(2*r-1)));
   R Rhi=right(r),Thi=right(T);
   I ans=(sq(x)*(1+r)/32*(1-Thi*(1+(1-Thi)*sq(Rhi))/4)).l;
   I alt=0;
   for(int i:{1,-1}){
     R u=x*bias(m,r,T,i),v=x*bias(r/2,1,T,i),du=x*(i==1?DV:DD);
     R old=i==1?Q:1-Q,now=i==1?P:1-P;
     for(int j:{1,-1}){
      int g=i<0?1:(j>0?3:-1);
      R a=bias(u,1,t,j),b=bias(v,1,t,j);
      R p=prob(u,1,t,j),q=prob(v,1,t,j);
      R slope=(1-t*mean(a,b)*(1-j*(u+v)))/mean(D(j*u,1,t),D(j*v,1,t));
      R dv=j*du*slope;
      R dp=j*du*(2+t*(1-sq(u)-u*v-sq(v)))/4;
      R dm=now*dp-i*L*p;
      R J=old*sq(D(j*u,1,t))/4;
      Pair C=run({a,b,dv},1,g,old*p,J);
      ans+=C.d.l+(dm*C.b).l;
      if(w[2].h<=w[3].l)alt+=(now*q*point(reversal(b,g))).l;
     }
   }
   return ans>0||(Dlt*point(ans)).l+alt>0;
 }
 bool checkBox(Box B){
   R x=B[0],r=B[1];t=B[2];Dlt=1-r;
   for(int i=1;i<=3;++i)w[i]=B[i+2];
   R T=t*sq(x),m=point(S/2);
   R P=prob(r/2,1,T,1),Q=prob(m,r,T,1);
   R L=(1+1/r)*(8-T*(1+sq(r)))/32;
   R DD=2*(24-T*(2*sq(r)+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1)));
   R DV=2*(8-T*(2*sq(r)+r+2))/((8+T*(1-sq(1-r)))*(8+T*(2*r-1)));
   R Rhi=right(r),Thi=right(T);
   I ans=(sq(x)*(1+r)/32*(1-Thi*(1+(1-Thi)*sq(Rhi))/4)).l;
   if(w[1].l==0)return false;
   R s=slope1(sq(x*bias(m,r,T,1))),f=slope1(sq(x*bias(m,r,T,-1)));
   R split=DD*sq(x)*(bias(r/2,1,T,-1)+bias(m,r,T,-1));
   R G=2*s*point(ans)-plus(s-f)*(1-Q)*split;
   R h=w[1];
   I alt=0;
   ans=0;
   for(int i:{1,-1}){
     R u=x*bias(m,r,T,i),v=x*bias(r/2,1,T,i),du=x*(i==1?DV:DD);
     R old=i==1?Q:1-Q,now=i==1?P:1-P;
     for(int j:{1,-1}){
      int g=i<0?1:(j>0?3:-1);
      R a=bias(u,1,t,j),b=bias(v,1,t,j);
      R p=prob(u,1,t,j),q=prob(v,1,t,j);
      R slope=(1-t*mean(a,b)*(1-j*(u+v)))/mean(D(j*u,1,t),D(j*v,1,t));
      R dv=j*du*slope;
      R dp=j*du*(2+t*(1-sq(u)-u*v-sq(v)))/4;
      R dm=now*dp-i*L*p;
      if(a.h>h.l||b.h>h.l){
        R l=plus(a-h),u=plus(b-h);
        G=G-dm*sq(u)-old*p*2*dv*hull(l,u);
      }
      R u0=cap(a,h),v0=cap(b,h);
      R dr=a.h>h.l||b.h>h.l?hull(dv,0):dv;
      for(int e:{1,-1}){
        int margin=1+g*e;
        if(margin==4)continue;
        R A=posterior(a,h,e),B=posterior(b,h,e);
        R PP=prob(u0,h,t,e);
        R dA=e*dr*(1-mean(bias(u0,h,t,e),bias(v0,h,t,e))*t*(h-e*(u0+v0)))/mean(D(e*u0,h,t),D(e*v0,h,t));
        if(e>0&&(a.h>h.l||b.h>h.l))dA=dA+(dv-dr);
        R dP=e*(2+t*(sq(h)-sq(u0)-u0*v0-sq(v0)))*dr/(4*h);
        R dmass=dm*PP+now*q*dP;
        R J=old*p*sq(D(e*u0,h,t))/(4*h);
        Pair C=run({A,B,dA},2,margin,old*p*PP,J);
        ans+=C.d.l+(dmass*C.b).l;
      }
      if(w[2].h<=w[3].l)alt+=(now*q*point(reversal(b,g))).l;
     }
   }
   ans+=(G/(2*h)).l;
   return ans>0||(Dlt*point(ans)).l+alt>0;
 }
};
namespace capped{
#include "../six_positions/bounds.cpp"
bool direct(A b){
 auto [x,z,w,e,f,t]=b;
 A a{x,z,1,w,e,f};
 I u[]={z.h,S,w.h,e.h,f.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,5);
 A c=a;

 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
  if(c[i].l>c[j].l)std::swap(c[i].l,c[j].l);
  if(c[i].h>c[j].h)std::swap(c[i].h,c[j].h);
 }
 A best={c[2],c[3],c[4],1,c[1],c[0]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=correction(half(x),1,0,&a[1],t,false);
 if(low>val||lower(best,t)>val)return true;
 return lower({c[1],c[2],c[4],1,c[3],c[0]},t)>val||lower({c[2],c[3],1,c[4],c[1],c[0]},t)>val||lower({c[1],c[3],c[4],1,c[2],c[0]},t)>val;
}
}
bool fast(Box b){
 auto [x,r,t,w,c,d]=b;
 R y=x*r;
 auto lift=[](R a)->capped::R{return {a.l*4,a.h*4};};
 return capped::direct({lift(x),lift(y),lift(w),lift(c),lift(d),lift(t)});
}
I seen,depth0,accepted[3];
void walk(Box b,int j,int dep=0){
 int d=j?5:4,c=9-d;
 if(b[d].h<b[c].l)return;
 b[c].h=min(b[c].h,b[d].h);b[d].l=max(b[c].l,b[d].l);
 if(++seen>220000000||dep>=86){
     printf("[FAIL] %lld d%d",seen,dep);
     for(R a:b)printf(" %.7g..%.7g",double(a.l)/S,double(a.h)/S);
     puts("");exit(1);
 }
 depth0=max<I>(depth0,dep);
 if(fast(b)){accepted[0]++;return;}
 Swap ev{};
 if(b[3].l>=3*S/4){
    if(ev.checkBox(b)){accepted[2]++;return;}
    if(ev.three(b)){accepted[1]++;return;}
 }else{
    if(ev.three(b)){accepted[1]++;return;}
    if(b[3].l>=S/4&&ev.checkBox(b)){accepted[2]++;return;}
 }
 const int W[]={4,3,1,2,2,1};
 int k=0;
 for(int r=1;r<6;r++)if((b[r].h-b[r].l)*W[r]>(b[k].h-b[k].l)*W[k])k=r;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 Box a=b;a[k].h=b[k].l=m;
 walk(a,j,dep+1);walk(b,j,dep+1);
}
int main(int argc,char**argv){
 int start=argc==2?atoi(argv[1]):0;
 int end=argc==2?start+1:8;
 check(start>=0&&end<=8);
 for(int k=start;k<end;k++){
    R unit(0,S);int i=k/2;
    seen=depth0=accepted[0]=accepted[1]=accepted[2]=0;
    walk({R(3*S/5,S),R(S/2,S),unit,R(i*S/4,(i+1)*S/4),unit,unit},k%2);
    printf("[PASS] case %d %lld depth %lld leaves %lld %lld %lld\n",k,seen,depth0,accepted[0],accepted[1],accepted[2]);fflush(stdout);
 }
}
