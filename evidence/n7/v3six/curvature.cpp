#define N7_FIRST_D_BELOW_HELPERS_ONLY
#include "../first_d_below/verify.cpp"
bool ok(Box b){
 R v=b[0],t=b[1],H=b[2],c=b[3],sum=0;
 for(int j:{1,-1})for(int n:{1,-1}){
    R x=signedval(v,j),uu=bias(v,H,t,j),u=signedval(uu,n);
    R k=bias(uu,1,t,-n);
    if(k.l>=c.h)continue;
    bool may=k.h>=c.l;
    k.h=min(k.h,c.h);R w=c;w.l=max(w.l,k.l);
    R a=kv(x,H,t,1),pp=0-3*t*x/(2*H),p=P(x,H,t);
    R E=plus(2*w-1+u-w*t*u*(1+u)),Ep=1-w*t*(1+2*u);
    R kp=0-cut(kv(u,1,t,-1),0,S);
    R J=k*sq(E)/(4*w),J1=kp*sq(E)/(4*w)+k*E*Ep/(2*w);
    R J2=k*sq(Ep+E*kp/k)/(2*w)+(kp+t*sq(k))*sq(E)/(2*w*k*D(0-u,1,t))-t*k*E;
    R part=pp*J+signedval(1/(2*H)-pp*uu,n)*J1+p*sq(a)*J2;
    sum=sum+(may?cap(part,0):part);
 }
 return (sum+c/2-rational(1,16)).l>=0;
}
long long count=0,depth=0;
void visit(Box b,int dep=0){
 b[0].h=min(b[0].h,bias(rational(1,4),b[2],b[1],1).h);
 b[3].h=min(b[3].h,b[2].h);b[2].l=max(b[2].l,b[3].l);
 b[2].l=max(b[2].l,2*b[0].l-S/4);
 for(auto v:b)if(v.l>v.h)return;
 if(++count>20000000||dep>68){
  printf("[FAIL] %lld dep%d",count,dep);for(auto v:b)printf(" %.6f..%.6f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 depth=max<I>(depth,dep);
 if(ok(b))return;
 int j=0;for(int i=1;i<4;i++)if(b[i].h-b[i].l>b[j].h-b[j].l)j=i;
 I mid=(b[j].h+b[j].l)/2;check(mid>b[j].l);
 Box r=b;b[j].h=r[j].l=mid;
 visit(b,dep+1);visit(r,dep+1);
}
int main(){R hi(S/2,S),u(0,S);visit({u,u,R(8*S/13,S),hi,0,0});printf("[PASS] curvature %lld depth%lld\n",count,depth);}

