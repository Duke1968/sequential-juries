#define U8_HIGH_PROBE
#include "../third_high5/high.cpp"

namespace tp {
// Compare third/fourth by exact path secants and an e-free tangent.
using edge::Arr;
I score(Arr b,int m){
 R a=b[0],z=b[1],c=b[2],d=b[3],t=b[4];
 R X=sq(right(a)),T=left(t)*X;
 // Bound H_1 above at X.h, L above at X.l. Both use t.l.
 R M=X+(1-X)*sq(1-T)/(sq(2-T)-T*left(t));
 R x=sq(left(a)),V=left(t)*x,k1=left(t)*(1-x)/(1-V);
 auto lead=[&](R h){
    R k=left(t)*(sq(h)-x)/(1-V);
    R L=4*(1-V)/((4-V*k1)*(4-V*k));
    return (1-M/h-(1+h)*L).l;
 };
 R Dlt=1-z;
 I ans=min(lead(left(z)),lead(right(z)));
 for(int i:{1,-1}){
   R u=bias(a,1,t,i),v=bias(a,z,t,i),h=cap(u,z);
   R p=prob(a,1,t,i),q=prob(a,z,t,i);
   R du=(-2*(1-t*sq(a)))/(D(i*a,1,t)*D(i*a,z,t));
   R dp=i*a*(2-t*sq(a)-t*z)/(4*z);
   check(u.h<=z.l);
   for(int j:{1,-1}){
     int margin=1+j*(1+i*m);
     if(margin==4)continue;
     R r=bias(h,z,t,j),s=bias(v,1,t,j);
     if(j>0)r=big(u,r);
     R pa=prob(h,z,t,j),pb=prob(v,1,t,j);
     R dr,dm;
     {
        R E=j*mean(u,v),A=mean(r,s),C=mean(z,1);
        dr=(1-A*t*E+j*(1-A*t*(C-2*E))*du)/mean(D(j*u,z,t),D(j*v,1,t));
        R dpa=j*((t*C+(2-t*(sq(u)+u*v+sq(v)))*C/z)*du+t*mean(u,v)-mean(u*(2-t*sq(u)),v*(2-t*sq(v)))/z)/4;
        dm=meet(dp*pa+q*dpa,dp*pb+p*dpa);
        if(Dlt.l>0){dr=meet(dr,(s-r)/Dlt);dm=meet(dm,(q*pb-p*pa)/Dlt);}
     }
     ans+=edge::tail(margin,p*pa,q*pb,r,s,dr,dm,c,d,t);
   }
 }
 return ans;
}
I nh,maxdep;
int m;
int wt[]={4,3,4,2,1};
bool trim(Arr &b){
 auto &[a,w,c,d,t]=b;
 if(m==0){
    a.h=min(a.h,bias(point(S/4),w,t,-1).h);
    return a.l<=a.h;
 }
 R X=cap(w,c)/2;
 a.h=min(a.h,bias(X,w,t,1).h);
 if(a.l>a.h)return false;
 w.l=max({w.l,4*a.l/3,2*a.l-(c.h+1)/2});
 c.l=max(c.l,4*a.l-2*w.h);
 return c.l<=c.h&&w.l<=w.h;
}

void branch(Arr b,int dep=0){
 if(++nh>30000000||dep>=48){printf("[FAIL] dep %d",dep);for(R x:b)printf(" %.7f:%.7f",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
 maxdep=max<I>(maxdep,dep);
 if(!trim(b)||score(b,m)>0)return;
 int k=0;
 for(int i=1;i<5;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Arr a=b;a[k].h=b[k].l=mid;
 branch(a,dep+1);branch(b,dep+1);
}
}
#ifndef Q2TOP_PROBE
int main(){
 using namespace tp;
 for(m=2;m>=0;m-=2){
   R a=m?R(4*S/11,3*S/4):R(S/8,4*S/9+1);
   Arr b={a,R(7*S/8,S),R(S/2,S),R(0,S/2),R(0,S)};
   nh=maxdep=0;
   branch(b);
   printf("[PASS] q2top high m%d visits %lld max %lld\n",m,nh,maxdep);fflush(stdout);
 }
}
#endif
