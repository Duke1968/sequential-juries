#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"
namespace edge {
using Arr=std::array<R,5>;
R keep(R x){return cut(x,0,S);}
R ratio1(R a,R b){return b.l>0?keep(a/b):R(down(S*a.l,b.h),S);}
I pair_floor(R v,R d,R t,R dm,R vel,int sign){
 if(v.l>=d.h||(dm.l>=0&&vel.h<=0))return 0;
 bool copy=v.h>=d.l;
 d.l=max(d.l,v.l);v.h=min(v.h,d.h);
 R r=ratio1(v,d),u=1-r,T=t*sq(d);
 R den=2+sign*T*r*(1-sign*r);
#ifdef HIGH_SIXTH_PAIR
 R q=bias(r,1,T,sign);
#else
 R q=keep((1+sign*r)/den);
#endif
 R A=d*dm,B=vel,P=(1+sign*r)*den/4;
 R price=A*P+sign*B*(2+T*(1-3*sq(r)))/4;
 R force=sign*B*(1+sign*r)*(1-T*q*(1-2*sign*r))/2;
 R base=u*(A*u-2*B);
 I ex=0;
 if(price.l<=0)ex=min<I>(0,((1-left(q))*(left(price)*(1-left(q))-right(force))).l);
 else if(force.h>0){
   R z=right(force);
   ex=max((0-z*(1-left(q))).l, -up(force.h*force.h,4*(left(price)*left(q)).l+force.h));
 }
 I ans=base.l+ex;
 return copy?min<I>(0,ans):ans;
}
I tail(int g,R a,R b,R r,R s,R dr,R dm,R c,R d,R t){
 if(min(r.l,s.l)>=c.h)return 0;
 R x=cap(r,c),y=cap(s,c),dx=max(r.h,s.h)<=c.l?dr:hull(0,dr);
 R da=2*gain(x,c),db=2*gain(y,c);
 R dg=0-2*slp(x,y,c)*dx;
 I val=meet(dm*da+b*dg,dm*db+a*dg).l;
 for(int j:{1,-1}){
   int f=1+j*g;if(abs(f)>1)continue;
   R U=bias(x,c,t,j),V=bias(y,c,t,j);
   if(U.l>=d.h)continue;
   R p=prob(x,c,t,j),q=prob(y,c,t,j);
   R dp=j*dx*(2+t*(sq(c)-sq(x)-x*y-sq(y)))/(4*c);
   R dv=j*dx*(1-t*mean(U,V)*(c-j*(x+y)))/mean(D(j*x,c,t),D(j*y,c,t));
   R ma=meet(dm*p+b*dp,dm*q+a*dp);
   val+=pair_floor(U,d,t,ma,b*q*dv,-f);
 }
 return val;
}
I score(Arr b,int m){
 auto [a,z,c,d,t]=b;
 R X=sq(right(a)),T=left(t)*X;
 R M=cap((1+3*X)/4,X+(1-X)*sq(1-T)/(sq(2-T)-T*left(t)));
 R k=sq(left(a)),h=right(t),L0=h*(1-k)/(1-k*h),L1=h*(sq(right(z))-k)/(1-k*h);
 R V=left(t)*k, L=cap((1-V/2)/4,4*(1-V)/((4-V*L0)*(4-V*L1)));
 R Dlt=1-z;
 I ans=(1-M/z-(1+z)*L).l;
    for(int i:{1,-1}){
       R u=bias(a,1,t,i),v=bias(a,z,t,i);
       R p=prob(a,1,t,i),q=prob(a,z,t,i);
       R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
       R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
       for(int j:{1,-1}){
         int margin=1+j*(1+i*m);
         if(margin==4)continue;
         R r=bias(u,z,t,j),s=bias(v,1,t,j);
         R pa=prob(u,z,t,j),pb=prob(v,1,t,j);
         R E=j*mean(u,v),A=mean(r,s),C=mean(z,1);
         R dr=(1-A*t*E+j*(1-A*t*(C-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
         R dpa=j*((t*C+(2-t*(sq(u)+u*v+sq(v)))*C/z)*du+t*mean(u,v)-mean(u*(2-t*sq(u)),v*(2-t*sq(v)))/z)/4;
         R dm=meet(dp*pa+q*dpa,dp*pb+p*dpa);
         if(Dlt.l>0){dr=meet(dr,(s-r)/Dlt);dm=meet(dm,(q*pb-p*pa)/Dlt);}


         ans+=tail(margin,p*pa,q*pb,r,s,dr,dm,c,d,t);
       }
    }
 return ans;
}
I nodes8,accepted8,deep8;
int id;
void sweep(Arr b,int dep=0){
 if(++nodes8>100000000||dep>=64){
    printf("[FAIL] slab %d visits %lld depth %d",id,nodes8,dep);
    for(auto x:b)printf(" %.6f:%.6f",double(x.l)/S,double(x.h)/S);puts("");exit(1);
 }
 deep8=max<I>(deep8,dep);
 I v=score(b,id&2);
 if((id==0?40*v>S:id==3?96*v>-S:v>0)){++accepted8;return;}
 const int wt[]={3,3,2,1,1};int k=0;
 for(int i=1;i<5;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Arr a=b;a[k].h=b[k].l=mid;
 sweep(a,dep+1);sweep(b,dep+1);
}
}
#ifndef U8_HIGH_PROBE
int main(int argc,char**argv){
 using namespace edge;
 int pick=-1;
 if(argc>1){check(argc==2&&argv[1][0]>='0'&&argv[1][0]<='3'&&!argv[1][1]);pick=argv[1][0]-'0';}
 for(id=3;id>=0;--id){
   if(pick>=0&&id!=pick)continue;
   I v=(id&2)?37*S/64:29*S/64;
   R x=(id&1)?R(v,id&2?5*S/8:S/2):R(0,v);
   nodes8=accepted8=deep8=0;
   sweep({x,R(13*S/16,S),R(S/2,S),R(0,S/2),R(0,S)});
   printf("[PASS] high %d visits %lld leaves %lld depth %lld\n",id,nodes8,accepted8,deep8);
   fflush(stdout);
 }
 return 0;
}
#endif
