#define HIGH_SIXTH_PAIR
#define Q2TOP_PROBE
#include "../q2top/high.cpp"
namespace sixmid {
using edge::Arr;using edge::keep;using edge::ratio1;
// The terminal voter is bounded by c as well as by d.
I pair_floor(R v,R d,R t,R dm,R vel,int sign,R c){
 if(v.l>=d.h||(dm.l>=0&&vel.h<=0))return 0;
 bool copy=v.h>=d.l;
 d.l=max(d.l,v.l);v.h=min(v.h,d.h);
 R r=ratio1(v,d),u=1-r,T=t*sq(d);
 R den=2+sign*T*r*(1-sign*r),q=bias(r,1,T,sign);
 R A=d*dm,B=vel,P=(1+sign*r)*den/4;
 R price=A*P+sign*B*(2+T*(1-3*sq(r)))/4;
 R force=sign*B*(1+sign*r)*(1-T*q*(1-2*sign*r))/2;
 R base=u*(A*u-2*B);
 I ex=0;R tau=right(keep(c/d)),b=plus(1-left(q)/tau);
 if(price.l<=0)ex=min<I>(0,(b*(left(price)*tau*b-right(force))).l);
 else if(force.h>0){
   R z=right(force);
   ex=max((0-z*b).l, -up(force.h*force.h,4*(left(price)*left(q)).l+force.h));
 }
 I ans=base.l+ex;
 return copy?min<I>(0,ans):ans;
}
// Both orders have the same suffix. Confirmation at five can copy
// even when the sixth ballot is still informative.
I tail(R delta,int g,R a,R b,R r,R s,R dr,R dm,R c,R d,R t){
 if(min(r.l,s.l)>=max(c.h,d.h))return 0;
 R x=cap(r,c),y=cap(s,c),dx=max(r.h,s.h)<=c.l?dr:min(r.l,s.l)>=c.h?R(0):hull(0,dr);
 if(delta.l>0)dx=meet(dx,(y-x)/delta);
 I val=0;
 for(int j:{1,-1}){
   int f=1+j*g;if(abs(f)>1)continue;
   R U=bias(x,c,t,j),V=bias(y,c,t,j);
   if(j>0)U=big(r,U),V=big(s,V);
   if(U.l>=d.h)continue;
   R p=prob(x,c,t,j),q=prob(y,c,t,j);
   R dp=j*dx*(2+t*(sq(c)-sq(x)-x*y-sq(y)))/(4*c);
   R dv=j*dx*(1-t*mean(U,V)*(c-j*(x+y)))/mean(D(j*x,c,t),D(j*y,c,t));
   if(j>0&&max(r.h,s.h)>=c.l){
     R U0=bias(x,c,t,1),V0=bias(y,c,t,1);
     R kv=(1-t*mean(U0,V0)*(c-(x+y)))/mean(D(x,c,t),D(y,c,t));
     dv=dr*hull(1,kv);
   }
   if(delta.l>0)dv=meet(dv,(V-U)/delta);
   R ma=meet(dm*p+b*dp,dm*q+a*dp);
   val+=pair_floor(U,d,t,ma,b*q*dv,-f,c);
 }
 return val;
}
I score(Arr b,int m){
 R a=b[0],z=b[1],c=b[2],d=b[3],t=b[4];
 R X=sq(right(a)),T=left(t)*X;
 R M=cap((1+3*X)/4,X+(1-X)*sq(1-T)/(sq(2-T)-T*left(t)));
 // Both third–fourth orders are active since w >= 7/8.
 R Dlt=1-z;
 auto first=[&](R w){
  R V=left(t)*X,k1=left(t)*(1-X)/(1-V),kw=left(t)*(sq(w)-X)/(1-V);
  R L=4*(1-V)/((4-V*k1)*(4-V*kw));
  return (1-M/w-(1+w)*L).l;
 };
 I ans=min(first(left(z)),first(right(z)));
    I tailCost=0,correction=0;
    for(int i:{1,-1}){
       R u=bias(a,1,t,i),v=bias(a,z,t,i);
       R p=prob(a,1,t,i),q=prob(a,z,t,i);
       R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
       R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
       for(int j:{1,-1}){
         int margin=1+j*(1+i*m);
         
         R r=bias(u,z,t,j),s=bias(v,1,t,j);
         R pa=prob(u,z,t,j),pb=prob(v,1,t,j);
         R E=j*mean(u,v),A=mean(r,s),C=mean(z,1);
         R dr=(1-A*t*E+j*(1-A*t*(C-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
         R dpa=j*((t*C+(2-t*(sq(u)+u*v+sq(v)))*C/z)*du+t*mean(u,v)-mean(u*(2-t*sq(u)),v*(2-t*sq(v)))/z)/4;
         R dm=meet(dp*pa+q*dpa,dp*pb+p*dpa);
         if(Dlt.l>0){dr=meet(dr,(s-r)/Dlt);dm=meet(dm,(q*pb-p*pa)/Dlt);}


         // Hypothetical fifth observation on the four-vote terminal path.
         if(margin==4){
           R l=r-c,h=s-c,k=dr*(l+h);
           correction+=meet(dm*sq(l)+q*pb*k,dm*sq(h)+p*pa*k).h;
           continue;
         }
         R x=cap(r,c),y=cap(s,c);
         R dx=max(r.h,s.h)<=c.l?dr:min(r.l,s.l)>=c.h?R(0):hull(0,dr);
         if(Dlt.l>0)dx=meet(dx,(y-x)/Dlt);
         R dg=0-2*slp(x,y,c)*dx;
         ans+=meet(dm*(2*gain(x,c))+q*pb*dg,dm*(2*gain(y,c))+p*pa*dg).l;
         if(j==1){
           R l=plus(r-c),h=plus(s-c);
           R e=min(r.l,s.l)>=c.h?dr:hull(0,dr);
           if(Dlt.l>0)e=meet(e,(h-l)/Dlt);
           R k=e*(l+h);
           correction+=meet(dm*sq(l)+q*pb*k,dm*sq(h)+p*pa*k).h;
         }
         tailCost+=tail(Dlt,margin,p*pa,q*pb,r,s,dr,dm,c,d,t);
       }
    }
 {
      R Z=right(t),F=1-Z*(2-Z+(10-4*Z)*X)/4;
      ans=max(ans,(((1+z)*F/16-point(correction))/c).l);
    }
    return ans+tailCost;
}
I nh,maxdep;
int m;
int wt[]={5,4,4,3,2};
void walk(Arr b,int dep=0){
 auto &[a,w,c,d,t]=b;
 d.h=min(d.h,w.h);c.h=min(c.h,d.h);d.l=max(d.l,c.l);
 if(c.l>c.h||d.l>d.h)return;
 if(m){
  a.h=min(a.h,bias(c/2,1,t,1).h);
  c.l=max(c.l,4*a.l-2*S);
 }
 for(auto x:b)if(x.h<x.l)return;
 if(++nh>95000000||dep>=45){printf("[FAIL] m%d dep %d",m,dep);for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
 maxdep=max<I>(maxdep,dep);
 if(dep>=4&&score(b,m)>0)return;
 int k=0;
 for(int i=1;i<5;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Arr p=b;p[k].h=b[k].l=mid;
 walk(p,dep+1);walk(b,dep+1);
}
}
#ifndef SIXMID_PROBE
int main(int argc,char**argv){
 using namespace sixmid;
 check(argc==1||argc==3);
 for(m=0;m<=2;m+=2)for(int i=4;i<8;i++){
   if(argc==3){int f=atoi(argv[1]),j=atoi(argv[2]);check((f==0||f==2)&&j>=4&&j<=7);if(f!=m||i!=j)continue;}
   R a=m?R(4*S/11,3*S/4):R(S/8,4*S/9+1);
   Arr b={a,R(7*S/8,S),R(i*S/8,(i+1)*S/8),R(S/2,S),R(0,S)};
   nh=maxdep=0;
   walk(b);
   printf("[PASS] m%d c%d visits %lld depth%lld\n",m,i,nh,maxdep);fflush(stdout);
 }
}
#endif
