#define SECANT
#include "verify.cpp"
struct Der:Eval{
 R b,d;bool project=true;
 R clip(R x,R y){return project&&Dlt.l>0?meet(x,y/Dlt):x;}
 Pair tail(Pair v,int m,R mass){
   R k=v.a,n=v.b,dk=v.d;
   R u=cap(n,b),du=n.h<=b.l?dk:hull(dk,-1);
   du=clip(du,u-k);
   R a=gain(k,1),z=gain(n,b);
   R D1=::plus(1-sq(u)/b)/2;
   if(n.h>b.l){D1.l=0;D1.h=max(D1.h,up(S-b.l,2));}
   R base=(0-dk*slp(k,n,1)-D1);
   base=clip(base,z-a);
   int i=-m;
   R K=bias(k,1,t,i),R0=bias(u,b,t,i),P=prob(k,1,t,i),Q=prob(u,b,t,i);
   R db=(0-1+i*du-t*mean(K,R0)*(i*(mean(b,1)*du-mean(k,u))-(k+u)*du))/mean(D(i*k,1,t),D(i*u,b,t));
   R L=i==1?big(n,R0):R0;
   if(i==1&&n.h>b.l)db=db+(dk-du);
   db=clip(db,L-K);
   R dp=i*((du*(2-t*(sq(k)+k*u+sq(u)))+k*(2-t*sq(k)))/b+t*(b*du-k))/4;
   dp=clip(dp,Q-P);
   R X=gain(K,d),Y=gain(L,d);
   R e=Q*Y-P*X;
   R A=mass*(base+dp*Y-P*db*slp(K,L,d));
   return {a+P*X,z+Q*Y,clip(A,mass*(z-a+e))};
 }
 Pair fifth(Pair v,R c,int m,R mass,R ratio){
    R a=gain(v.a,c),b=gain(v.b,c);
    Pair base{a,b,0-mass*v.d*slp(v.a,v.b,c)};
    if(min(v.a.l,v.b.l)>=c.h)return m==2?base:tail(v,1+m,mass);
    R u=cap(v.a,c),z=cap(v.b,c);
    R p=prob(u,c,t,1),q=prob(z,c,t,1);
    R slope=R(0,up(3*ratio.h,4));
    if(c.l>0)slope=cap(point(slope.h),mass*::plus((2+t*(sq(c)-sq(u)-u*z-sq(z)))/(4*c)));
    auto calc=[&](int lambda){
      bool sec=project;
      project=lambda<0;
      R r=lambda==0?R(0):clip(v.d*slope,mass*(q-p));
      auto next=[&](int i){
        if(m==2*i)return Pair{};
        Pair w=bypass(v,c,i);
        if(lambda==0)w.d=i>0?v.d:R(0);
        if(lambda==1){
           R j=(1-t*mean(bias(u,c,t,i),bias(z,c,t,i))*(c-i*(u+z)))/mean(D(i*u,c,t),D(i*z,c,t));
           w.d=i*j*v.d;
        }
        return tail(w,1+i*m,mass*(i==1?p:1-p));
      };
      Pair A=next(1),B=next(-1);
      R old=blend(p,A.a,B.a),now=blend(q,A.b,B.b);
      R delta=A.d+B.d+r*(A.b-B.b);
      project=sec;
      return Pair{a+old,b+now,delta};
    };
    bool cross=max(v.a.h,v.b.h)>c.l||c.l==0;
    Pair res=calc(cross?0:-1);
    if(cross)res.d=hull(res.d,calc(1).d);
    res.d=base.d+clip(res.d,mass*(res.b-b-res.a+a));
    return res;
 }
 I delta(int m,R v,R b0,R c,R d0){
   b=b0;d=d0;Dlt=1-b;
   if(m==3&&v.l>=b.h)return (gain(v,1)/Dlt).l;
   R f=cap(v,b);R base=(1-sq(f)/b)/2;
   R p=prob(f,b,t,1),q=prob(f,1,t,1);
   R dp=clip((0-f)*(2-t*(sq(f)+b))/(4*b),q-p);
   auto child=[&](int i){
      if(m==3&&i==1)return Pair{};
      R k=bias(f,b,t,i),n=bias(f,1,t,i);
      R dk=clip(2*(1-t*sq(f))/(D(i*f,b,t)*D(i*f,1,t)),n-k);
      return fifth({k,n,dk},c,1+i*m,i==1?p:1-p,sq(D(i*f,b,t))/(4*b));
   };
   Pair A=child(1),B=child(-1);
   R score=base+A.d+B.d+dp*(A.b-B.b);
   if(v.h>b.l)score.l=min(score.l,(gain(v,1)/right(Dlt)).l);
   return score.l;
 }
 bool test(Box a,int mode,I H){
    auto [u,z,b,c,d,T]=a;t=T;
    if(mode==0)return delta(1,u,b,c,d)>-H;
    if(mode==1)return delta(3,u,b,c,d)>H;
    if(u.l>z.h)return true;
    R x=cap(u,z),r=bias(x,z,t,1),s=bias(x,z,t,-1),p=prob(x,z,t,1);
    I A=delta(3,r,b,c,d);
    I B=delta(-1,s,b,c,d);
    return mixlo(p,A,B)>H;
 }
};
I calls,maxdepth;
void visit(Box a,int mode,I H,int dep=0){
  if(++calls>350000000||dep>64){printf("[FAIL] unresolved mode%d depth%d",mode,dep);for(R x:a)printf(" %.8g..%.8g",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
  maxdepth=max<I>(maxdepth,dep);
  if(Der{}.test(a,mode,H))return;
  if(a[2].h<S&&(mode==2||a[4].h>a[2].l)&&Cmp{}.test(a,mode,down(H*(S-(mode?a[2].l:a[2].h)),S)))return;
  int w[]={5,5,3,4,2,3},k=0;
  for(int i=1;i<6;i++)if((a[i].h-a[i].l)*w[i]>(a[k].h-a[k].l)*w[k])k=i;
  I mid=(a[k].h+a[k].l)/2;check(mid>a[k].l);
  Box b=a;b[k].h=a[k].l=mid;
  visit(b,mode,H,dep+1);visit(a,mode,H,dep+1);
}
int main(){
  R u(0,S),m(0,3*S/4),b(3*S/4,S);
  for(int k=0;k<3;k++){
     calls=maxdepth=0;
     visit({m,k==2?u:R(0),b,u,u,u},k,S/23);
     printf("[PASS] secant mode%d %lld visits depth%lld\n",k,calls,maxdepth);fflush(stdout);
  }
}
