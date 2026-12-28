#define T4ZC_PROBE
#include "../t4zc/verify.cpp"
namespace uw {
// Remaining gains at ballots five through seven, with derivatives.
struct G{
 R v,t,g,de;
 A d;
};
G hull7(G a,G b){
 for(int j=1;j<6;j++)a.d[j]=hull(a.d[j],b.d[j]);
 a.de=hull(a.de,b.de);a.v=hull(a.v,b.v);a.t=hull(a.t,b.t);a.g=hull(a.g,b.g);
 return a;
}
struct Engine{
 A a;
 R t,e;

 G get(R u,int k,int m){
   G o{};
   if(k+abs(m)>=8)return o;
   if(k==6){
     o.de=frac(e,u)*(2-frac(e,u));o.g=gain(e,u);o.v=0-2*frac(e,u);return o;
   }
   R h=a[k];
   if(k==5&&!e.h){
     R w=frac(h,u);o.g=gain(h,u);o.v=0-2*w;o.d[k]=w*(2-w);
     return o;
   }
   if(k>=4&&u.l>=max({h.h,a[5].h,e.h}))return o;
   if(k>=4&&u.l>=h.h)return get(u,k+1,1+m);
   bool copy=k>=4&&u.h>=h.l;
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

   if(k>=4){
     R w=frac(h,v);
     o.g=o.g+gain(h,v);o.v=o.v-2*w;o.d[k]=o.d[k]+w*(2-w);
     if(copy){
       R z(max(u.l,a[k].l),u.h);
       o=hull7(o,get(z,k+1,1+m));
     }
   }

   return o;
 }
 G go(){
    G p=get(half(a[0]),1,1);
    p.d[0]=half(p.v);p.d[3]=p.t;
    return p;
 }
};
R sq(R y){return y*y;}
R mag(R y,R t){R z=t*y*y;return (12-z*(4-z))/16;}
R slope(R x,R z,R t){
 R T=t*x,k=lo(1,t*pos(z*z-x)/(1-T));
 return 1-(1-T)*(1+k)/(4-k*T)+k*(1-T)*(k-T)/sq(4-k*T);
}
bool face(A a,R t,R e){
 auto g=Engine{a,t,e}.go();auto [x,y,z,m,h,d]=a;
 R xq=half(x);
 R fx=g.d[0]+mag(z,t)*slope(xq*xq,y,t)*xq;
 R fy=g.d[1]+mag(z,t)*(1-t*xq*xq)*y/2;
 auto fz=g.d[4],fd=g.d[5];
 return min(fx.l,fy.l)>fd.h&&fx.l+fy.l>fz.h+fd.h&&fy.l>fz.h;
}
}

namespace uw{
using Arr=std::array<R,7>;
I cnt,dirs,cent,close,maxdep;
bool bca,inc;
int role;
int perm[6];
void init(int mode){
 bca=mode&1;inc=mode&2;role=mode>>2;
 perm[0]=bca?4:5;perm[1]=9-perm[0];perm[2]=2;
 if(role==1)std::swap(perm[1],perm[2]);
 if(role==2){std::swap(perm[1],perm[2]);std::swap(perm[0],perm[1]);}
 perm[3]=3;perm[4]=int(inc);perm[5]=int(!inc);
}
bool trim(Arr &o){
 auto &[x,y,z,t,h,d,e]=o;
 for(int rep=0;rep<2;rep++){
   x.h=min(x.h,2*y.h);y.l=max(y.l,x.l/2);
   auto sort=[](R &a,R &b){b.l=max(b.l,a.l);a.h=min(a.h,b.h);};
   sort(o[perm[5]],o[perm[4]]);
   o[perm[2]].l=max(o[perm[2]].l,8*S/13);
   sort(o[perm[0]],o[perm[1]]);sort(o[perm[1]],o[perm[2]]);
 }
 for(R a:o)if(a.l>a.h)return false;
 return true;
}
A reord(A a){
 A b;for(int i=0;i<6;i++)b[i]=a[perm[i]];return b;
}
// Whole-score comparison, with e raised to its upper endpoint.
bool direct(A a,A b,R e,R t){
 auto [x,y,z,m,h,d]=a;
 I u[]={y.h,z.h,S,h.h,d.h,e.h};
 R seq[]={y,z,1,bca?h:pt(h.h),pt(d.h),pt(e.h)};
 I upper=up(x.h,4)+future(x.h/2,t.l,u,6);
 I val=lower(b,t,4);
 if(val>upper)return true;
 upper-=loss(half(x),1,0,seq,t);
 return val>upper||lower(b,t)>upper;
}
// Polynomial lower bound through four and its exact partial derivatives.
struct Lead{R val;A g;};
Lead lead(A a,A b,R t){
 auto [x,y,z,m,h,d]=a;
 auto [u,v,w,n,f,r]=b;
 R k=sq(v)-sq(y),j=sq(u)-sq(x),l=perm[2]==2?R(0):sq(w)-sq(z);
 R T=1-t*x*x/4,Z=mag(z,t),V=mag(v,t);
 R X=(4*sq(v)+3*sq(u))/16,B=1-t*X,H=V*j+T*k;
 Lead p;p.val=(Z*H+B*l)/4;
 auto slope=[](R b){return (b-2)/8;};
 R sv=slope(t*sq(v)),sz=slope(t*sq(z));
 p.g[0]=0-Z*x*(V+t*k/4)/2;
 p.g[1]=0-Z*y*T/2;
 p.g[2]=z*(sz*t*H-B)/2;
 p.g[3]=(sq(z)*sz*H+Z*(sq(v)*sv*j-sq(x)*k/4)-X*l)/4;
 p.g[perm[0]]=p.g[perm[0]]+u*(Z*V-3*t*l/16)/2;
 p.g[perm[1]]=p.g[perm[1]]+v*(Z*(T+t*sv*j)-t*l/4)/2;
 p.g[perm[2]]=p.g[perm[2]]+w*B/2;
 return p;
}
int dim;
bool center(A a,A b,R e,R t,bool include){
 A q;
 for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 if(q[0].l>2*q[1].l)q[1]=pt(up(q[0].l,2));
 R T=pt((t.l+t.h)/2),E=pt((e.l+e.h)/2);
 A r=reord(q);
 auto base=lead(q,r,T);
 R p=Engine{q,T,include?E:pt(e.h)}.go().g,v=Engine{r,T,include?E:0}.go().g;
 I gap=(base.val+v-p).l;
 if(gap<=0)return false;
 auto l=lead(a,b,t);
 auto old=Engine{a,t,include?e:pt(e.h)}.go(),fresh=Engine{b,t,include?e:0}.go();
 A grad=l.g;
 for(int i=0;i<6;i++){
   int j=perm[i];grad[j]=grad[j]+fresh.d[i]-old.d[j];
 }
 a[3]=t;q[3]=T;
 I worst=0;int k=-1;
 auto test=[&](int i,R g,R a,R b){I cost=-(g*(a-b)).l;gap-=cost;if(cost>worst&&a.h-a.l>1){k=i;worst=cost;}};
 for(int j=0;j<6;j++)test(j,grad[j],a[j],q[j]);
 if(include)test(6,fresh.de-old.de,e,E);
 if(k>=0)dim=k;
 return gap>0;
}
void visit(Arr p,int dep=0){
 if(!trim(p))return;
 auto [x,y,z,t,h,d,e]=p;
 if(++cnt>4000000||dep>=66){printf("[FAIL] %lld depth%d",cnt,dep);for(auto a:p)printf(" %.4f-%.4f",double(a.l)/S,double(a.h)/S);puts("");exit(1);}
 maxdep=max(maxdep,I(dep));
 if(min(x.l,y.l)>=31*S/64&&max(h.h,d.h)<=33*S/64){close++;return;}
 A a{x,y,z,1,h,d},b=reord(a);
 if(direct(a,b,e,t)){dirs++;return;}
 dim=-1;
 if(y.l>=S/16){
   I D=h.h+d.h-x.l-y.l;
   bool inc7=D<5*S/8&&min(x.l,y.l)>=S/4;
   if(center(a,b,e,t,inc7)){cent++;return;}
   if(inc7&&dep<8)dim=-1;
 }
 int k=dim;
 if(k<0){
   const int wt[]={5,6,6,2,6,6,1};
   k=0;for(int j=1;j<7;j++)if(wt[j]*(p[j].h-p[j].l)>wt[k]*(p[k].h-p[k].l))k=j;
 }
 I mid=(p[k].l+p[k].h)/2;check(mid>p[k].l);
 Arr b0=p;p[k].h=b0[k].l=mid;visit(p,dep+1);visit(b0,dep+1);
}
}
namespace uw {
I tubecount;
using Args=std::array<R,7>;
void step(Args p,int dep=0){
 if(++tubecount>400000||dep>45){printf("[FAIL] %lld %d",tubecount,dep);for(auto a:p)printf(" %.3f-%.3f",double(a.l)/S,double(a.h)/S);puts("");exit(1);}
 auto [x,y,z,h,d,e,t]=p;
 if(face({x,y,z,1,h,d},t,e))return;
 int wt[]={6,8,5,10,8,2,2},j=0;
 for(int i=1;i<7;i++)if(wt[i]*(p[i].h-p[i].l)>wt[j]*(p[j].h-p[j].l))j=i;
 I mid=(p[j].h+p[j].l)/2;Args b=p;p[j].h=b[j].l=mid;
 step(p,dep+1);step(b,dep+1);
}

void tube(){
 R w(31*S/64,33*S/64);
 step({w,w,R(8*S/13,S),w,w,R(0,S/2),R(0,S)});
 printf("[PASS] common derivative comparison %lld visits\n",tubecount);
 fflush(stdout);
}
void panel(int mode,int k){
 cnt=dirs=cent=close=maxdep=0;
 init(mode);
 R w(0,S/2),h(S/2,S),unit(0,S);
 Arr p{w,w,h,unit,h,h,w};p[perm[2]]=R(k*S/8,(k+1)*S/8);
 visit(p);
 printf("[PASS] mode=%d slab=%d visits=%lld direct=%lld center=%lld face=%lld depth=%lld\n",mode,k,cnt,dirs,cent,close,maxdep);
 fflush(stdout);
}
}
#ifndef U3WEAK_PROBE
int main(int argc,char**argv){
 if(argc==2&&atoi(argv[1])==-1){uw::tube();return 0;}
 if(argc==1)uw::tube();
 int lo=0,hi=11,first=4,last=7;
 if(argc>=2)lo=hi=atoi(argv[1]);
 if(argc>=3)first=last=atoi(argv[2]);
 check(argc<=3&&lo>=0&&hi<=11&&first>=4&&last<=7);
 for(int mode=lo;mode<=hi;mode++)for(int k=first;k<=last;k++)uw::panel(mode,k);
}
#endif
