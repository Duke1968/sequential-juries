#define U7XY_PROBE
#include "../u7xy/verify.cpp"
namespace lab{
using uw::Engine;using uw::G;using uw::Arr;using uw::hull7;
// Incumbent in 4*(rho-1/2)/M-1 units. At k=3 the fourth-vote copy
// correction replaces all remaining gains on the copy branch.
struct Old{
 A a; R t,e;
 G get(R u,int k,int m){
   if(k==3){
     R w=a[3];G h{};
     if(u.h>=w.l){
        R p=pos(u-w)/w;
        h.g=0-p*pos(u-w);h.v=0-2*p;h.d[3]=p*(2+p);
        if(u.l>=w.h)return h;
     }
     A box=a;box[3].l=max(w.l,u.l);R v=u;v.h=min(u.h,w.h);
     auto o=Engine{box,t,e}.get(v,k,m);
     return u.h>=w.l?hull7(o,h):o;
   }
   G o{};R h=a[k];
   R v=u;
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
   R W=a[3],J=H*(1-T)/D/W;
   o.g=o.g+J;o.d[3]=o.d[3]-J/W;
   o.d[k]=o.d[k]+8*h*(1-T)/(D*D)/W;
   o.v=o.v+2*v*(1-T)*(r*(r-T)/(D*D)-(1+r)/D)/W;
   o.t=o.t-2*H*V*(2-r)/(D*D)/W;
   return o;
 }
 G go(){
   G o=get(half(a[0]),1,1);
   R w=a[3],X=a[0]*a[0]/4;
   o.g=o.g+(w-1)+X/w;
   o.d[0]=half(o.v+a[0]/w);o.d[3]=o.d[3]+1-X/(w*w);return o;
 }
};

int mode,dim;
using Id=std::array<int,6>;
bool trim(B&b){
 auto& [x,y,w,a,c,e,t]=b;
 auto sort=[](R &l,R &h){l.h=min(l.h,h.h);h.l=max(h.l,l.l);};
 for(int i:{0,1}){
 if(mode==0){sort(w,x);sort(x,y);}
 if(mode==1){sort(x,w);sort(w,y);}
 if(mode==2){sort(x,y);sort(y,w);}
 if(max(y.h,w.h)<=2*S/3)return false;
 if(mode==2)w.l=max(w.l,2*S/3);else y.l=max(y.l,2*S/3);
 for(auto r:b)if(r.l>r.h)return false;
 }
 R m=km(half(x),y,t),u=plusK(m,1,t),v=km(m,1,t);
 if(u.l>=w.h)a.l=max(a.l,km(v,w,t).l);
 else if(w.l>=u.h)a.l=max(a.l,km(u,w,t).l);
 if(w.l>=7*S/8&&(mode==2||plusK(plusK(half(x),y,t),1,t).h+S/16<=w.l))return false;
 for(int i:{1,2}){
   e.h=min(e.h,up(7*a.h+8*c.h,15));
   sort(a,e);sort(e,c);
 }
 for(auto r:b)if(r.l>r.h)return false;
 return true;
}
// Conditional tests only apply to the hypothetical spacing and tie regime.
bool masses(B b){
 auto [x,y,w,a,c,e,t]=b;
 if(c.l<=0)return false;
 R q=half(x),v=plusK(q,y,t),u=plusK(v,1,t),m=km(q,y,t),s=plusK(m,1,t),d=km(m,1,t);
 if(plusK(km(v,1,t),w,t).l<c.h)return false;
 R R0=km(d,w,t);
 if(u.l>=w.h)return R0.l>=c.h||R0.h<a.l;
 if(s.h>=w.l)return false;
 R r=km(s,w,t),h=km(u,w,t);
 if((8*r*(1-575*(t*c*c)/256)).l<c.h||32*h.l<c.h)return false;
 R hr=lo(1,h/c),l=lo(1,r/c);
 I H=hr.h,B0=l.l;
 int C=H<2*S/16?120:H<3*S/16?116:H<4*S/16?102:H<5*S/16?91:H<6*S/16?80:H<7*S/16?66:H<8*S/16?57:H<9*S/16?51:H<10*S/16?46:H<11*S/16?43:H<12*S/16?30:H<13*S/16?25:15;
 int D=B0<5*S/32?68:B0<5*S/16?64:B0<6*S/16?62:B0<7*S/16?54:B0<8*S/16?48:B0<9*S/16?43:B0<10*S/16?34:B0<11*S/16?20:0;
 if(D==0&&R0.l>=c.h)return true;
 if(H>=S)return false;
 R ph=prob(q,y,t)*prob(v,1,t)*(1-prob(u,w,t));
 R pr=(1-prob(q,y,t))*prob(m,1,t)*(1-prob(s,w,t));
 R pt=(1-prob(q,y,t))*(1-prob(m,1,t))*(1-prob(d,w,t));
 return (C*ph*(1-hr)-D*pr*(1-l)-125*pos(pt-pr)*pos(1-R0/c)).l>=0;
}

G old(B b){auto [x,y,w,a,c,e,t]=b;return Old{{x,y,1,w,a,c},t,e}.go();}
G rival(B b,Id id){
 return ex::Tree{{b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[id[4]]},b[6],b[id[5]]}.go();
}
long long dom=0,project=0;
// Centered differences against 3456210, 2456310, 2356410.
bool test(B b){
 dim=-1;if(masses(b)){++dom;return true;}

 bool omit=b[3].h<=S/32,omit2=omit&&b[5].l<S/64;
 bool clamp=omit&&b[4].l<S/32;
 if(b[3].l<S/64&&!omit){dim=3;return false;}

 B p=b;
 for(auto &u:p)u=pt((u.l+u.h)/2);
 B a=b,r=p,l=b,U=p;
 if(omit){a[3]=r[3]=0;}
 if(clamp){a[4]=r[4]=pt(max(b[4].h,S/32));}
 if(omit2){l[5]=l[3]=U[5]=U[3]=0;}
 G o=old(r),O;bool ready=false;
 int i=mode==0?2:0,j=mode==1?2:mode==2?1:0,k=mode==2?2:1;
 I best=-(1LL<<50);
 for(Id id:{Id{i,j,k,4,5,3},Id{4,j,k,i,5,3},Id{4,i,k,j,5,3}}){
   G z=rival(U,id);I s=z.g.l-o.g.h-(omit?mulup(b[3].h,b[3].h):0);
   if(s<=0)continue;
   if(!ready){O=old(a);ready=true;}
   G F=rival(l,id);
   B lo={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},hi;
   hi[id[0]]=F.d[0];hi[id[1]]=F.d[1];hi[id[2]]=F.d[2];
   hi[id[3]]=F.d[4];hi[id[4]]=F.d[5];hi[id[5]]=F.de;hi[6]=F.t;
   if(omit)lo[3]=0;if(clamp)lo[4]=0;if(omit2)hi[5]=hi[3]=0;
   I loss=0;int who=-1;
   for(int k=0;k<7;k++){
      I fee=-((hi[k]-lo[k])*(b[k]-p[k])).l;
      s-=fee;if(fee>loss){loss=fee;who=k;}
   }
   if(s>0){if(omit)++project;return true;}
   if(s>best){best=s;dim=who;}
 }
 return false;
}

long long num=0,depth=0,steps=0;
void visit(B b,int dep=0){
 if(!trim(b))return;
 if(++num>6000000||dep>58){
    printf("[FAIL] boxes %lld depth %d",num,dep);
    for(auto i:b)printf(" %.9f..%.9f",double(i.l)/S,double(i.h)/S);
    puts("");exit(1);
 }
 depth=max(depth,I(dep));
 if(dep>8&&test(b)){
    ++steps;return;
 }
 const int wt[]={4,4,5,6,5,4,2};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dep>8&&dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visit(a,dep+1);visit(b,dep+1);
}
void panel(int m,int j){
 mode=m;num=depth=dom=steps=project=0;
 R hi(S/2,S),lo(0,S/2),u(0,S);
 visit({hi,hi,R(j*S/16,(j+1)*S/16),lo,lo,lo,u});
 printf("[PASS] mode %d slab %d visits %lld depth %lld accepts %lld mass %lld small %lld\n",mode,j,num,depth,steps,dom,project);
 fflush(stdout);
}
}
#ifndef V3ACB_PROBE
int main(int argc,char**argv){
 check(argc==1||argc==3);
 int a=0,b=2,c=8,d=15;
 if(argc==3){a=b=atoi(argv[1]);c=d=atoi(argv[2]);}
 check(a>=0&&b<=2&&c>=8&&d<=15);
 for(int m=b;m>=a;m--)for(int j=d;j>=c;j--)lab::panel(m,j);
}
#endif
