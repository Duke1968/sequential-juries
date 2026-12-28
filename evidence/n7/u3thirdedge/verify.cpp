#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"
namespace swp{
struct Val{R g,v,h;};
struct Tail{
 R y,w,c,d,e,t;
 // At six, d,e are fixed along the segment.
 Val last(R v,int m){
   Val o{};
   if(v.l>=d.h)return o;
   R V=cap(v,d),g=2*gain(v,d),P=prob(V,d,t,-m);
   int i=-m;
   R u=1-slp(v,v,d),L=t*d*d,K0=cap(1,K(i*u,1,L)),yK=d*K0;
   R k=gain(yK,e)*2;
   o.g=g+P*k;
   R C=slp(yK,yK,e),B=plus(R(0,S)-K0);
   if(d.l>0)B=meet(B,plus(cap(1,e/d)-K0));
   o.v=0-2*(1-u)+i*C*(B*(2+L*(1-3*u*u))/4-(1+i*u)*(1-K0*L*(1-2*i*u))/2);
   if(v.h>=d.l)o.v=hull(o.v,0);
   return o;
 }
 Val get(R a,int k,int m){
   if(k+abs(m)>=8)return {};
   if(k==5)return last(a,m);
   R h=k==1?y:k==2?R(1):k==3?w:c;
   if(k==4&&a.l>=h.h)return get(a,k+1,1+m);
   bool cp=k==4&&a.h>=h.l;
   R v=cp?cap(a,h):a;
   Val g{};
   R s=bias(v,h,t,1),f=bias(v,h,t,-1),p=prob(v,h,t,1);
   Val A=get(s,k+1,1+m),B=get(f,k+1,1-m);
   R gap=A.g-B.g;
   g.g=blend(p,A.g,B.g);
   g.v=gap*(2+t*(sq(h)-3*sq(v)))/(4*h);
   g.h=blend(p,A.h,B.h);
   for(int i:{1,-1}){
     R r=i>0?s:f;
     R z=(i>0?p*A.v:(1-p)*B.v)/D(i*v,h,t);
     g.v=g.v+i*z*(1-r*t*(h-2*i*v));
     if(k==4)g.h=g.h+z*(1-r*t*i*v);
   }
   if(k==4){
     R b=slp(v,v,h);
     g.g=g.g+2*gain(v,h);
     g.h=g.h+gap*v*(t*(sq(v)+sq(h))-2)/(4*sq(h))+b*(2-b);
     g.v=g.v-2*b;
     if(cp){
        Val f=get(big(a,h),k+1,1+m);g.v=hull(g.v,f.v);g.g=hull(g.g,f.g);g.h=hull(g.h,0);
     }
   }
   return g;
 }
 // F_x minus F_c for arbitrary x,c in the common interval.
 I test(R x){
    Val p=get(x/2,1,1);
    R X=sq(x/2),b=t*X,j=t*(sq(y)-X)/(1-b);
    R slope=1-(1-b)*(1+j)/(4-j*b)+j*(1-b)*(j-b)/sq(4-j*b);
    R m=(12-t*(4-t))/16;
    return (p.v/2+m*slope*x/(2*w)-p.h).l;
 }
};
using B=std::array<R,5>;
I middle(R x,R y,R w,R c,R d,R e,R t){
 R u=x/2,p=prob(u,y,t,1);
 I f=Exchange{}.check4({bias(u,y,t,1),w,t,c,d,e},2);
 I g=Exchange{}.check4({bias(u,y,t,-1),w,t,c,d,e},0);
 I q=f<g?p.h:p.l;
 return q*f+(S-q)*g;
}
I cnt,fa,fb,depth;
I radius;
void visit(B b,int dep=0){
 auto &[y,w,d,e,t]=b;d.l=max(d.l,e.l);e.h=min(e.h,d.h);
 if(d.l>d.h||e.l>e.h)return;
 if(++cnt>2000000||dep>45){
   printf("[FAIL] visits%lld depth%d",cnt,dep);for(auto a:b)printf(" %.4f-%.4f",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 R tube(S/2-radius,S/2+radius);
 depth=max(depth,I(dep));
 if(Tail{y,w,tube,d,e,t}.test(tube)>0){fa++;return;}
 R x(S/2-radius,S/2),c(S/2,S/2+radius);
 if(middle(x,y,w,c,d,e,t)>0){fb++;return;}
 int wt[]={6,7,4,2,2};int j=0;
 for(int i=1;i<5;i++)if(wt[i]*(b[i].h-b[i].l)>wt[j]*(b[j].h-b[j].l))j=i;
 I mid=(b[j].l+b[j].h)/2;check(mid>b[j].l);B a=b;a[j].h=b[j].l=mid;
 visit(a,dep+1);visit(b,dep+1);
}
}
#ifndef U3_EDGE_PROBE
int main(){
 swp::radius=S/128;R d(0,S/2);
 swp::visit({R(S/2,S),R(7*S/8,S),d,d,R(0,S)});
 printf("[PASS] %lld visits %lld swap %lld middle %lld depth\n",swp::cnt,swp::fa,swp::fb,swp::depth);
}
#endif
