#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"

namespace lone {
using V=std::array<R,6>;
I dip(I a){return mul(a,a);}
I upp(I a){return mulup(a,a);}
I mix(R p,I a,I b,bool hi){
 I q=(hi==(a>b))?p.h:p.l;
 return b+(hi?ceilq(q*(a-b),S):floorq(q*(a-b),S));
}
// Lower difference through four in units of 4*(rho-1/2)/M.
I lead(R x,R y,R z,R w,R t,bool sw){
 R h=sw?y:w,l=sw?w:y,q=half(x);
 I dl=sw?max<I>(y.l-w.h,0):0,dh=sw?y.h-w.l:0;
 R p=prob(q,y,t);I gain[2];
 R a=plusK(q,l,t),b=km(q,l,t);
 for(int j=0;j<2;j++){
    R v=j?km(q,y,t):plusK(q,y,t);
    R g=j?b:a;
    R yu(0,min(h.l,y.h));
    I v0=j?km(q,yu,t).h:plusK(q,yu,t).h;
    I gap=max<I>(0,dip(h.l)-upp(max(v0,z.h)));
    I T=mulup(t.h,upp(v.h));
    I J=S-T;
    I improvement=mul(J,gap)/4;
    I den=j?mul(2*S-mulup(t.h,mulup(q.h,y.h+q.h)),2*S-mulup(t.h,mulup(q.h,w.h+q.h))):
          mul(2*S+mul(t.l,mul(q.l,y.l-q.h)),2*S+mul(t.l,mul(q.l,w.l-q.h)));
    I slope=S-J/4;
    I bound=up(2*(S-mul(t.l,dip(q.l)))*mulup(slope,v.h+g.h),den);
    I I2=mul(J,max<I>(0,dip(w.l)-upp(z.h)))/4;
    I r=mul(J,y.l+w.l)/4-bound;
    gain[j]=improvement-mulup(dh,bound);
    // When the third observation is always active, combine the coefficients of y-w.
    if(sw && v.h<=z.l)gain[j]=max(gain[j],I2+floorq(r*(r>=0?dl:dh),S));
 }
 I delta=0;
 if(dl>0){
    I pmin=mul(q.l,(2*S-mulup(t.h,upp(q.h)))*S/mulup(y.h,w.h)-t.h)/4;
    I beta=(3*S-mulup(t.h,upp(y.h)))/4;
    delta=mul(mul(pmin,dl),mul(beta,max<I>(0,dip(a.l)-upp(b.h))));
 }
 return mix(p,gain[0],gain[1],false)+delta;
}
// Tail in units of (rho-1/2)/M. Old upper uses e=l, rival lower stops at six.
I tail(R q,R y,R z,R c,R d,R t,bool hi){
 R seq[]={c,d,hi?R(min(c.l,d.l),min(c.h,d.h)):R(0)};
 I high[]={c.h,d.h,seq[2].h},low[]={c.l,d.l};
 I after2[2];R p2=prob(q,y,t);
 for(int i=0;i<2;i++){
   R v=i?km(q,y,t):plusK(q,y,t);
   I after3[2];R p3=prob(v,z,t);
   for(int j=0;j<2;j++){
    if(j&&p3.l==S){after3[j]=0;continue;}
    R u=j?km(v,z,t):plusK(v,z,t);
    int f=i?2:j?1:3;
    I A=0,B=0;
    if(hi&&f!=3){
     R a=plusK(u,1,t);
     if(a.l<max(c.h,d.h))A=future(a.l,t.l,high,3)-loss(a,f+1,3-f,seq,t);
    }
    R b=km(u,1,t);
    if(hi)B=future(b.l,t.l,high,3)-loss(b,4-f,f,seq,t);
    else if(b.h<c.l) B=max<I>(0,missing(b.h,t.h,low,2)-correction(b,4-f,f,seq,t,true));
    after3[j]=mix(prob(u,1,t),A,B,hi);
   }
   after2[i]=mix(p3,after3[0],after3[1],hi);
 }
 return mix(p2,after2[0],after2[1],hi);
}
bool improve(V b,int sector){
 auto [x,y,z,w,l,t]=b;
 bool sw=sector<2;
 R c=sector%2?l:w,d=sector%2?w:l;
 R C(max(z.l,l.l),max(z.h,l.h)),D(min(z.l,l.l),min(z.h,l.h));
 R q=half(x);
 I base=lead(x,y,z,w,t,sw);
 I upper=tail(q,y,z,c,d,t,true);
 if(base>4*upper)return true;
 R Y=sw?w:y,Z=sw?y:w;
 I lower=tail(q,Y,Z,C,D,t,false);
 if(base>4*(upper-lower))return true;
 if(!sw)return false;
 I old[]={y.h,z.h,S},fresh[]={Y.l,Z.l,S};
 I now=x.l/4+missing(q.l+(x.l%2),t.h,fresh,3);
 I prev=up(x.h,4)+future(x.h/2,t.l,old,3);
 return now+lower>prev+upper;
}
I nn,dd,done;
void walk(V b,int sector,int dep=0){
 auto &[x,y,z,w,l,t]=b;
 R &H=sector<2?y:w,&h=sector<2?w:y;
 H.l=max(H.l,h.l);h.h=min(h.h,H.h);
 if(H.l>H.h||h.l>h.h)return;
 z.l=max(z.l,km(half(x),y,t).l);
 if(z.l>z.h)return;
 if(++nn>77000000||dep>65){
    printf("[FAIL] sector%d nodes%lld depth%d",sector,nn,dep);
    for(auto a:b)printf(" %g:%g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(improve(b,sector)){++done;dd=max<I>(dd,dep);return;}
 int wt[]={3,5,6,5,3,2},k=0;
 for(int i=1;i<6;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(b[k].l<mid);
 V r=b;b[k].l=r[k].h=mid;
 walk(b,sector,dep+1); walk(r,sector,dep+1);
}
}
#ifndef Q4Y_TEST
int main(int argc,char**argv){
 using namespace lone;
 int first=0,last=3;
 if(argc==2){
    char* end=nullptr;long j=strtol(argv[1],&end,10);
    if(end==argv[1]||*end||j<0||j>3)return 2;
    first=last=int(j);
 }else if(argc!=1)return 2;
 R u(0,S/2),s(S/2,S),h(8*S/13,S),t(0,S);
 for(int j=first;j<=last;j++){
   nn=dd=done=0;
   walk({u,j<2?h:s,u,j<2?s:h,u,t},j);
   printf("[PASS] sector%d nodes%lld leaves%lld depth%lld\n",j,nn,done,dd);
   fflush(stdout);
 }
}
#endif
