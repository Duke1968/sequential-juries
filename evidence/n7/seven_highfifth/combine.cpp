#include "secants.hpp"

using Quad=std::array<R,4>;
struct End:Signed{
 I active(R x){
    v=x;
    R p=prob(v,b,t,-1),q=prob(v,1,t,-1);
    R r=bias(v,b,t,-1),s=bias(v,1,t,-1);
    R cost=(1-sq(v)/b)/2;
    R delta=cost+dp()*gain(s,b)-p*((1-sq(s)/b)/2+(1-mean(r,s))*Slope(-1));
    if(del.l>0)delta=big(delta,cost+(q*gain(s,b)-p*gain(r,1))/del);
    R k=bias(r,1,t,1),K=bias(s,b,t,1);
    R dk=(k*t*s-1+Slope(-1)*(1-k*t*(1-r-s)))/D(s,b,t);
    R Q=prob(s,b,t,1),M=q*Q;
    R dq=((2+t*(1-sq(r)-r*s-sq(s)))*Slope(-1)+s*((2-t*sq(s))/b-t))/4;
    R inc=(dp()*Q+p*dq)*gain(k,c);
    if(c.l>0){
       R L=plus(1-big(k,K)/c);
       inc=inc+M*plus(0-dk)*L*7/8;
    }
    return (delta+inc-2*M*plus(dk)).l;
 }
 I copy(R x){
    R s=bias(x,1,t,-1),q=prob(x,1,t,-1);
    R k=bias(s,b,t,1);
    return ((gain(x,1)+q*(gain(s,b)+prob(s,b,t,1)*gain(k,c)))/del).l;
 }
 I third(R x){
   if(x.h<=b.l)return active(x);
   if(x.l>=b.h)return copy(x);
   R save=b;
   b=R(max(x.l,b.l),b.h);del=1-b;
   I a=active(R(x.l,min(x.h,b.h)));
   b=R(save.l,min(save.h,x.h));del=1-b;
   I d=copy(R(max(x.l,b.l),x.h));
   b=save;del=1-b;
   return min(a,d);
 }
 bool ok(Quad data,int j){
    auto [u,z,w,T]=data;b=w;t=T;del=1-b;
    c=left(ranges[j].c);
    R x=cap(u,z),p=u.l>=z.h?R(1):prob(x,z,t,1);
    R r=big(u,bias(x,z,t,1)),s=bias(x,z,t,-1);
    I C=third(r);
    R A(0,up(ranges[j].m*S,1000));
    R B=j==0?A:R(0,up(13*S,100));
    R h=cap(u,1-u);
    if(j==0){
       B=B-sq(s)/8;
       A=A-(sq(z)/4+sq(h)/2)/8;
    }
    I agree=mixlo(p,C,-B.h);
    return agree*u.l>h.h*A.h;
 }
};
I qcnt=0,qdep=0;
void checkScalar(Quad a,int j,int dep=0){
 if(++qcnt>18000000||dep>72){
    printf("[FAIL] scalar %d visits%lld dep%d",j,qcnt,dep);for(auto p:a)printf(" %.5f..%.5f",double(p.l)/S,double(p.h)/S);puts("");exit(1);
 }
 qdep=max(qdep,I(dep));
 if(End{}.ok(a,j))return;
 int W[]={4,3,3,1},m=0;
 for(int i=1;i<4;++i)if(W[i]*(a[i].h-a[i].l)>W[m]*(a[m].h-a[m].l))m=i;
 I mid=(a[m].h+a[m].l)/2;check(mid>a[m].l&&mid<a[m].h);
 Quad b=a;b[m].h=a[m].l=mid;
 checkScalar(b,j,dep+1);checkScalar(a,j,dep+1);
}

int main(){
 for(int j=0;j<6;j++){
   qcnt=qdep=0;
   checkScalar({R(S/4,3*S/4),U,ranges[j].b,ranges[j].t},j);
   printf("[PASS] combine%d visits%lld depth%lld\n",j,qcnt,qdep);fflush(stdout);
 }
 return 0;
}
