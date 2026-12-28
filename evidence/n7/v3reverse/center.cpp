#define T4ZC_PROBE
#include "../t4zc/verify.cpp"
namespace uw {
// Expected squared third posterior plus gains after four, with derivatives.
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
   if((k>=4||k==2)&&u.l>=h.h)return get(u,k+1,1+m);
   bool copy=(k>=4||k==2)&&u.h>=h.l;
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

   if(k==3){o.g=o.g+v*v;o.v=o.v+2*v;}
   if(k>=4){
     R w=frac(h,v);
     o.g=o.g+gain(h,v);o.v=o.v-2*w;o.d[k]=o.d[k]+w*(2-w);
   }
   if(copy){
       R z(max(u.l,a[k].l),u.h);
       o=hull7(o,get(z,k+1,1+m));
   }

   return o;
 }
 G go(){
    G p=get(half(a[0]),1,1);
    p.d[0]=half(p.v);p.d[3]=p.t;
    return p;
 }
};
}

namespace vz{
I n=0,cap=1800000,accepted=0,depth=0;int mode;
int roles[5][6]={{0,2,1,3,5,4},{5,2,1,3,4,0},{2,5,1,3,4,0},{2,1,5,3,4,0},{0,2,1,3,5,4}};
A rival(A a){
 auto&[x,y,z,m,b,h]=a;
 A k;for(int i=0;i<6;i++)k[i]=a[roles[mode][i]];return k;
}
int split;
bool pass(A a,R t){
 A b=rival(a);
 auto&[x,y,z,m,w,h]=a;
 I u[]={y.h,z.h,S,w.h,h.h,w.h};
 R seq[]={y,z,1,w,pt(h.h),pt(w.h)};
 I upper=up(x.h,4)+future(x.h/2,t.l,u,6);
 I val=lower(b,t,4);
 if(val>upper)return true;
 upper-=loss(half(x),1,0,seq,t);
 if(val>upper||lower(b,t)>upper)return true;

 A q;for(int i=0;i<6;i++)q[i]=pt((a[i].l+a[i].h)/2);
 R T=pt((t.l+t.h)/2);
 A r=rival(q);
 R gap=uw::Engine{r,T,0}.go().g-uw::Engine{q,T,q[4]}.go().g;
 if(gap.l<=0)return false;
 auto O=uw::Engine{a,t,w}.go(),N=uw::Engine{b,t,0}.go();
 int perm[6];for(int i=0;i<6;i++)perm[roles[mode][i]]=i;
 I maxcost=0,k=split,g=gap.l;
 a[3]=t;q[3]=T;
 for(int i=0;i<6;i++){
   R grad=N.d[perm[i]]-O.d[i]-(i==4?O.de:R(0));
   I cost=-(grad*(a[i]-q[i])).l;
   g-=cost;
   if(cost>maxcost&&a[i].h-a[i].l>1)maxcost=cost,k=i;
 }
 split=k;return g>0;
}
void go(A a,int d0=0){
 auto&[x,y,z,t,w,h]=a;
 I dq=mode==4?S/16:mode?0:S/8;
 y.l=max(y.l,z.l+dq);z.h=min(z.h,y.h-dq);
 if(mode){y.h=min(y.h,z.h+S/8);z.l=max(z.l,y.l-S/8);}
 if(1<=mode&&mode<=3){
   for(int i:{1,2})a[roles[mode][i]].l=max(a[roles[mode][i]].l,a[roles[mode][i-1]].l);
   for(int i:{1,0})a[roles[mode][i]].h=min(a[roles[mode][i]].h,a[roles[mode][i+1]].h);
 }
 for(R v:a)if(v.l>v.h)return;
 if(mode==4){w.h=min(w.h,(h.h*7+7)/8);h.l=max(h.l,(8*w.l)/7);}
 R r=km(plusK(km(half(x),y,t),z,t),1,t);
 w.l=max(w.l,r.l);
 if(13*max(y.h,h.h)<8*S)return;
 for(R v:a)if(v.l>v.h)return;
 if(n++>=cap||d0>55){printf("[FAIL] %lld %d",n,d0);for(R v:a)printf(" %.5f~%.5f",double(v.l)/S,double(v.h)/S);puts("");exit(1);}
 I mx=0;int j=0,weights[]={3,4,5,2,5,4};
 for(int i=0;i<6;i++){I u=weights[i]*(a[i].h-a[i].l);if(u>mx)mx=u,j=i;}
 split=j;
 A b=a;b[3]=1;
 if(pass(b,t)){accepted++;depth=max<I>(depth,d0);return;}
 j=split;
 I old=a[j].h,m=(a[j].l+old)/2;a[j].h=m;go(a,d0+1);a[j]={m,old};go(a,d0+1);
}
}
#ifndef V3REVERSE_PROBE
int main(int argc,char**argv){
 using namespace vz;
 check(argc<=3);
 int l=argc>1?atoi(argv[1]):0,h=argc>1?l:4;
 int first=argc>2?atoi(argv[2]):8,last=argc>2?first:15;
 check(l>=0&&h<=4&&first>=8&&last<=15);
 for(mode=l;mode<=h;mode++){
  I total=0,hits=0;depth=0;
  for(int j=first;j<=last;j++){
   n=accepted=0;
   go({R(mode==4?S/4:0,mode>0&&mode<4?S/4:S/2),R(S/2,S),R(S/2,S),R(0,S),R(S/8,S/2),R(j*S/16,(j+1)*S/16)});
   total+=n;hits+=accepted;
  }
  printf("[PASS] v3reverse mode %d visits %lld accepted %lld depth %lld\n",mode,total,hits,depth);
  fflush(stdout);
 }
}
#endif
