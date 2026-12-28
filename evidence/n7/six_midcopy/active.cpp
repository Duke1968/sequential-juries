#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
namespace dr{
#include "../six_positions/bounds.cpp"
bool direct(A b){
 auto [x,y,z,c,d,t]=b;
 A a{x,y,z,1,c,d};
 I un[]={y.h,z.h,S,c.h,d.h};
 I ub=up(x.h,4)+future(x.h/2,t.l,un,5);
 A s=a;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
    if(s[i].l>s[j].l)std::swap(s[i].l,s[j].l);
    if(s[i].h>s[j].h)std::swap(s[i].h,s[j].h);
 }
 A best={s[2],s[3],s[4],1,s[1],s[0]};
 I lo=lower(best,t,4);
 if(lo>ub)return true;
 ub-=correction(half(x),1,0,&a[1],t,false);
 return lo>ub||lower(best,t)>ub||lower({s[1],s[3],s[4],1,s[2],s[0]},t)>ub||
 lower({s[1],s[2],s[4],1,s[3],s[0]},t)>ub||
 lower({s[2],s[3],1,s[4],s[1],s[0]},t)>ub||
 lower({s[2],s[4],1,s[3],s[1],s[0]},t)>ub||
 lower({s[3],s[4],1,s[2],s[1],s[0]},t)>ub;
}
}
bool fast(Box b){
 auto [j,h,r,c,d,t]=b;
 auto lift=[](R v){return dr::R(v.l*4,v.h*4);};
 return dr::direct({lift(2*j*h),lift(h),lift(r*h),lift(c),lift(d),lift(t)});
}
struct Sec:Eval{
 Pair extra(Pair v,int m,R mass){
   R p=prob(v.a,1,t,1),q=prob(v.b,1,t,1);
   R r=mass*v.d*(2+t*(1-sq(v.a)-v.a*v.b-sq(v.b)))/4;
   Pair A=run(bypass(v,1,1),2,m+1,mass*p,mass*sq(D(v.a,1,t))/4),
        B=run(bypass(v,1,-1),2,1-m,mass*(1-p),mass*sq(D(0-v.a,1,t))/4);
   return {blend(p,A.a,B.a),blend(q,A.b,B.b),A.d+B.d+r*(A.b-B.b)};
 }
 bool better(Box b){
   auto [j,h,r,c,d,G]=b;
   Dlt=1-r;t=G;w[2]=c;w[3]=d;
   R T=t*sq(h);
   R P=prob(j,1,T,1),Q=prob(j,r,T,1);
   R dp=j*(2-T*(r+sq(j)))/(4*r);
   R gain1,gain2;
   for(int ie=0;ie<2;ie++){
     int e=1-2*ie;
     R V=bias(j,1,T,e),U=bias(j,r,T,e);
     R du=(0-2*(1-T*sq(j)))/(D(e*j,1,T)*D(e*j,r,T));
     R p=prob(V,r,T,1),q=prob(U,1,T,1);
     R dq=(du*(2+T*(1-sq(V)-V*U-sq(U)))-V/r*(2-T*(r+sq(V))))/4;
     R mass=ie?1-P:P;
     Pair child[2];
     for(int is=0;is<2;is++){
        int i=1-2*is;
        R v=bias(V,r,T,i),u=bias(U,1,T,i);
        R dD=T*(i*(mean(V,U)+mean(r,1)*du)-(V+U)*du);
        R dv=(1+i*du-mean(v,u)*dD)/mean(D(i*V,r,T),D(i*U,1,T));
        if(Dlt.l>0)dv=meet(dv,(u-v)/Dlt);
        int m=ie?1:(is?-1:3);
        child[is]=extra({v*h,u*h,dv*h},m,mass*(is?1-p:p));
     }
     auto [a1,b1,d1]=child[0];auto [a2,b2,d2]=child[1];
     R adj=d1+d2+mass*dq*(b1-b2);
     R bs=blend(q,b1,b2);
     if(!ie)gain1=adj+dp*bs;
     else gain2=adj-dp*bs;
   }
   R Z=right(T);
   R F=1-Z*(2-Z+(10-4*Z)*sq(right(j)))/4;
   R score=sq(h)*(1+r)*F/32+gain1+gain2;
   return score.l>0;
 }
};
bool reduce(Box&b){
 auto [j,h,r,c,d,t]=b;
 if(max(h.h,c.h)<8*S/13)return false;
 if(h.h<8*S/13)b[3].l=max(c.l,8*S/13);
 if(c.h<8*S/13)b[1].l=max(h.l,8*S/13);
 b[2].l=max(r.l,bias(j,1,t*sq(h),1).l);
 b[4].h=min(d.h,c.h);
 b[3].l=max(b[3].l,d.l);
 for(auto a:b)if(a.l>a.h)return false;
 return true;
}
I visits,deepest;
void traverse(Box b,int depth=0){
 if(!reduce(b))return;
 if(++visits>220000000||depth>72){
   printf("[FAIL] budget %lld, depth %d",visits,depth);
   for(auto j:b)printf(" %.8g..%.8g",double(j.l)/S,double(j.h)/S);
   puts("");std::exit(1);
 }
 deepest=max<I>(deepest,depth);
 if(fast(b)||Sec{}.better(b))return;
 int ww[]={5,6,4,5,3,2},k=0;
 for(int i=1;i<6;i++)if(ww[i]*(b[i].h-b[i].l)>ww[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].h+b[k].l)/2;check(m>b[k].l);
 Box a=b;a[k].h=b[k].l=m;
 traverse(a,depth+1);traverse(b,depth+1);
}
int main(){
 R u(0,S),l(S/2,S),p(0,S/2);
 traverse({p,u,l,u,u,u});
 printf("[PASS] active third exchange or rank comparison, %lld visits depth %lld\n",visits,deepest);
}
