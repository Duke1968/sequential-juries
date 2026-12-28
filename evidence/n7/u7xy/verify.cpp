#define U3WEAK_PROBE
#include "../u3weak/verify.cpp"
namespace ex {
using uw::Engine;using uw::G;using uw::Arr;using uw::hull7;
struct Tree{
 A a; R t,e;
 G get(R u,int k,int m){
   if(k==3){
     return Engine{a,t,e}.get(u,k,m);
   }
   G o{};R h=a[k];
   if(k==2&&u.l>=h.h)return get(u,k+1,1+m);
   bool copy=k==2&&u.h>=h.l;
   R v=u;
   if(copy){h.l=max(h.l,v.l);v.h=min(v.h,h.h);}
   R p=prob(v,h,t),q=1-p,plus=plusK(v,h,t),minus=km(v,h,t);
   G x=get(plus,k+1,1+m),y=get(minus,k+1,1-m);
   R diff=x.g-y.g;
   o.de=mix(p,x.de,y.de);o.g=mix(p,x.g,y.g);o.t=mix(p,x.t,y.t);
   for(int i=k+1;i<6;i++)o.d[i]=mix(p,x.d[i],y.d[i]);
   o.v=diff*(2+t*(h*h-3*v*v))/(4*h);
   o.d[k]=diff*v*(t*(v*v+h*h)-2)/(4*h*h);
   o.t=o.t+diff*v*(h*h-v*v)/(4*h);
   for(int i:{1,-1}){
     R r=i>0?plus:minus;
     R m0=(i>0?p*x.v:q*y.v)/den(i*v,h,t);
     o.v=o.v+i*m0*(1-r*t*(h-2*i*v));
     o.d[k]=o.d[k]+m0*(1-r*t*i*v);
     o.t=o.t-m0*r*i*v*(h-i*v);
   }

   R V=v*v,T=t*V,H=pos(h*h-V);
   R r=lo(1,t*H/(1-T)),D=4-r*T;
   o.g=o.g+H*(1-T)/D;
   o.d[k]=o.d[k]+8*h*(1-T)/(D*D);
   o.v=o.v+2*v*(1-T)*(r*(r-T)/(D*D)-(1+r)/D);
   o.t=o.t-2*H*V*(2-r)/(D*D);
   if(copy)o=hull7(o,get(R(max(u.l,a[k].l),u.h),k+1,1+m));
   return o;
 }
 G go(){
   G o=get(half(a[0]),1,1);
   o.g=o.g+a[0]*a[0]/4;
   o.d[0]=half(o.v+a[0]);o.d[3]=o.t;return o;
 }
};
int order[3],mode,bca;
I n,centered,dirs,maxdep;
void init(int m){
 mode=m;bca=uw::bca=m&1;
 order[0]=!!(m&2);order[1]=1-order[0];order[2]=4+bca;
 int j=2-(m>>2);
 for(int i=2;i>j;--i)std::swap(order[i],order[i-1]);
}
bool trim(Arr &p){
 auto &[x,y,z,t,c,d,e]=p;
 for(int rep=0;rep<2;++rep){
    auto sort=[](R &x,R &y){x.h=min(x.h,y.h);y.l=max(y.l,x.l);};
    sort(e,p[5-bca]);sort(p[order[0]],p[order[1]]);sort(p[order[1]],p[order[2]]);
    p[order[2]].l=max(p[order[2]].l,8*S/13);
    for(auto a:p)if(a.l>a.h)return false;
 }
 z.l=max(z.l,km(half(x),y,t).l);
 return z.l<=z.h;
}
using Ind=std::array<int,6>;
A place(const A &a,Ind id){
 A r;for(int i=0;i<6;i++)r[i]=a[id[i]];return r;
}
int dim;
bool centeredTest(A a,R t,Ind id){
 A b=place(a,id),q;
 for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 R T=pt((t.l+t.h)/2);
 // A decreasing incumbent tail can be raised when its weak pair is near zero.
 bool fixed=!bca&&a[5].l<S/32;
 A anchor=q,box=a;
 if(fixed)anchor[5]=box[5]=pt(max(a[5].h,S/32));
 G fresh=Tree{place(q,id),T,0}.go(),old=Tree{anchor,T,anchor[5-bca]}.go();
 I gap=fresh.g.l-old.g.h;if(gap<=0)return false;
 old=Tree{box,t,box[5-bca]}.go();fresh=Tree{b,t,0}.go();
 a[3]=t;q[3]=T;old.d[5-bca]=fixed?R(0):old.d[5-bca]+old.de;
 int k=-1;I worst=0;
 auto test=[&](int i,R g,R b,R q){I cost=-(g*(b-q)).l;gap-=cost;if(cost>worst&&b.h-b.l>1){k=i;worst=cost;}};
 for(int j=0;j<6;j++){int i=id[j];test(i,fresh.d[j]-old.d[i],a[i],q[i]);}
 
 if(k>=0)dim=k;
 return gap>0;
}
void visit(Arr p,int dep=0){
 if(!trim(p))return;
 auto [x,y,z,t,c,d,e]=p;
 if(++n>50000000||dep>=75){
   printf("[FAIL] n%lld dep%d",n,dep);
   for(auto a:p)printf(" %.5f:%.5f",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 maxdep=max(maxdep,I(dep));
 A a{x,y,z,1,c,d};e=p[5-bca];
 Ind rot{2,int((mode&2)!=0),int((mode&2)==0),3,4+bca,5-bca};
 Ind sorted{order[0],order[1],order[2],3,2,5-bca};
 if(uw::direct(a,place(a,sorted),e,t)||uw::direct(a,place(a,rot),e,t)){++dirs;return;}
 dim=-1;
 if(dep>6&&z.l>=S/1024){
    if(centeredTest(a,t,sorted)||centeredTest(a,t,rot)){++centered;return;}
 }
 int k=dim;
 if(k<0){
   const int wt[]={6,7,6,2,5,5,1};
   k=0;for(int j=1;j<7;j++)if(wt[j]*(p[j].h-p[j].l)>wt[k]*(p[k].h-p[k].l))k=j;
 }
 I mid=(p[k].l+p[k].h)/2;check(mid>p[k].l);
 Arr b=p;p[k].h=b[k].l=mid;
 visit(p,dep+1);visit(b,dep+1);
}
void panel(int m){
 init(m);
 R lo(0,S/2),hi(S/2,S),u(0,S);
 Arr p{hi,hi,lo,u,bca?lo:hi,bca?hi:lo,0};
 n=dirs=centered=maxdep=0;
 visit(p);
 printf("[PASS] mode%d visits %lld centered %lld direct %lld depth %lld\n",m,n,centered,dirs,maxdep);fflush(stdout);
}
}
#ifndef U7XY_PROBE
int main(int argc,char**argv){
 if(argc==1){for(int m=0;m<12;m++)ex::panel(m);return 0;}
 for(int i=1;i<argc;i++){
   char *end;
   long v=strtol(argv[i],&end,10);
   if(end==argv[i]||*end||v<0||v>11)return 2;
   ex::panel(v);
 }
}
#endif
