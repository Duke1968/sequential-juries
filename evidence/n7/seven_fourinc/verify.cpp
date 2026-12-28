#define OPENING_TESTS
#include "../seven_first/high.cpp"
#include <ctime>
namespace increasing {
using std::max;
using std::min;
struct Swap:Weighted{
 R slope(R B,R z){
   R Z=sq(z);
   if(B.l>=Z.h)return 1;
   R T=t*B,k=cut(t*plus(Z-B)/(1-T),0,S);
   auto f=[](R T,R k){R A=1-T,D=4-k*T;return 1-A*(1+k)/D+k*A*(k-T)/sq(D);};
   return R(f(left(T),right(k)).l,B.h>=Z.l?S:f(right(T),left(k)).h);
 }
 I diff(Cube b){
    auto [h,x,z,c,d,e,T]=b;
    t=T;Dlt=1-x;high=true;
    tail[0]=z;tail[1]=1;tail[2]=c;tail[3]=d;tail[4]=e;
    // The three-voter slope below uses this->t. The opening uses t=T*h^2.
    R m(S/2,S/2);R t=cut(T*sq(h),0,S);
    R V=bias(m,x,t,1),U=bias(x/2,1,t,1),f=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
    R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
    R L=(1+1/x)*(8-t*(1+sq(x)))/32;
    R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
    R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
    R s=slope(sq(h*V),z),g=slope(sq(h*f),z);
    R u=right(t),v=right(x);
    R F=(1+x)/16*(1-u*(1+(1-u)*sq(v))/4);
    R G=sq(h)/2*(s*F-plus(s-g)*(1-Q)*DD*(f+a));
    I A=go({h*V,h*U,h*DV},{Q,P,0-L},0,2,Q/(h*V),P/(h*U));
    I E=go({h*f,h*a,h*DD},{1-Q,1-P,L},0,0,sq(D(0-m,x,t))/(4*x*h),sq(D(0-x/2,1,t))/(4*h));
    return G.l+A+E;
 }
};
// Common z^2/16 cancellation for a small opening, in half magnitudes.
namespace small_opening {
using bounds::R;using bounds::B;using bounds::S;using bounds::I;using bounds::up;using bounds::future;
using bounds::mul;using bounds::mulup;using bounds::H;
I mix(R p,I x,I y){I a=x>=y?p.h:p.l;return up(a*x+(S-a)*y,S);}
I tailgain(R u,const I*seq,R t){
    R s=km(u,1,t);
    I A=future(s.l,t.l,seq,3);
    I W=max(seq[0],seq[1]);
    if(s.l>=W)return 0;
    I D=2*S-mul(t.l,mul(u.l,S+u.l)),n=max(s.l,(W+1)/2);
    I q=up(n*(W-n)+1,W-s.l);
    return mulup(min(S-prob(u,1,t).l,mulup(q,up(mulup(D,D),4))),A);
}
I three(R v,R z,const I*seq,R t){
    return mix(prob(v,z,t),tailgain(plusK(v,z,t),seq,t),tailgain(km(v,z,t),seq,t));
}
bool improve(B b){
 auto [x,y,z,c,d,e,t]=b;
 if(x.h>S/4||z.l<max({x.h,c.h,d.h})||max(c.h,d.h)>S/2)return false;
 B r=sorted7(b);
 I L=r[3].l,Hh=r[4].l,B2=H(mul(L,L)/4,Hh,t.h);
 I k=mulup(t.h,mulup(z.h,z.h));
 I newer=mul(B2,(3*S-k)/4+mul(k,k)/16);
 I X=up(9*mulup(x.h,x.h),16),Z=mul(z.l,z.l);
 I H0=3*S/4-mul(t.l,mul(std::max<I>(0,Z-X),4*S-mulup(t.l,3*X+mulup(z.h,z.h))))/16;
 I old=mulup(up(4*mulup(x.h,x.h)+3*mulup(y.h,y.h),16),H0);
 if(old>=newer)return false;
 I seq[]={c.h,d.h,e.h};
 auto m=half(x);
 I more=mix(prob(m,y,t),three(plusK(m,y,t),z,seq,t),three(km(m,y,t),z,seq,t));
 return newer-old>4*more;
}
}

namespace fast {
using bounds::R;using bounds::B;using bounds::S;using bounds::A;using bounds::up;using bounds::future;
bool helps(B b){
 auto [x,y,z,c,d,e,t]=b;
 R seq[]={y,z,1,c,d,e};
 I u[]={y.h,z.h,S,c.h,d.h,e.h};
 I v=up(x.h,4)+future(x.h/2,t.l,u,6)-loss(half(x),1,0,seq,t);
 B r=sorted7(b);
 A a={r[3],r[4],r[5],1,r[2],r[1]};
 return lower(a,t,4)>v||lower(a,t)>v||lower({r[3],r[4],1,r[5],r[2],r[1]},t)>v||lower({r[2],r[4],r[5],1,r[3],r[1]},t)>v;
}
}
bool beat(Cube a){
 bounds::B b;a[1]=a[0]*a[1];
 for(int i=0;i<7;i++)b[i]=bounds::R(4*a[i].l,4*a[i].h);
 return small_opening::improve(b)||fast::helps(b);
}
bool trim(Cube&b,int seq){
 auto &x=b[0],&z=b[2],&c=b[3],&d=b[4],&e=b[5];
 auto asc=[](R&l,R&h){l.h=min(l.h,h.h);h.l=max(l.l,h.l);};
 asc(e,d);
 if(seq==0){asc(d,c);asc(e,d);}
 if(seq==1){asc(e,c);asc(c,d);asc(e,c);}
 if(seq==2){asc(c,e);asc(e,d);asc(c,e);e.h=min(e.h,up(7*c.h+8*d.h,15));}
 z.l=max(z.l,(x*bias(R(S/2,S/2),b[1],b[6]*sq(x),-1)).l);
 if(x.h<=S/2)(seq==0?c:d).l=max((seq==0?c:d).l,(4*S-3*x.h)/16);
 int k=-1;
 for(int i:{0,2,3,4})if(13*b[i].h>=8*S){if(k>=0){k=-2;break;}k=i;}
 if(k==-1)return false;
 if(k>=0)b[k].l=max(b[k].l,8*S/13);
 for(auto v:b)if(v.l>v.h)return false;
 return true;
}
I calls,depth,swaps,done;
void visit(Cube b,int s,int dep=0){
 if(!trim(b,s))return;
 if(++calls>100000000||dep>65){
    printf("[FAIL] n%lld depth %d",calls,dep);for(auto u:b)printf(" %.7f:%.7f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 depth=max(depth,I(dep));
 if(beat(b)){done++;return;}
 if(b[0].l>=S/128&&Swap{}.diff(b)>0){swaps++;return;}
 const int W[]={5,5,5,3,3,2,2};
 int k=0;for(int j=1;j<7;j++)if(W[j]*(b[j].h-b[j].l)>W[k]*(b[k].h-b[k].l))k=j;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Cube a=b;a[k].h=b[k].l=mid;
 visit(a,s,dep+1);visit(b,s,dep+1);
}
}
#ifndef N7_FOURINC_HELPERS_ONLY
#ifdef FOURINC_TEST
#include <iostream>
int main(){
 using namespace increasing;
 int seq;I radius;
 while(std::cin>>seq>>radius){
    Cube b;
    for(auto&u:b){I n;std::cin>>n;u={max(0LL,n-radius),min(S,n+1+radius)};}
    b[1].l=max(b[1].l,S/2);
    for(int j:{3,4,5})b[j].h=min(b[j].h,S);
    check(trim(b,seq));
    I sec=Swap{}.diff(b);
    int direct=beat(b);
    std::cout<<sec<<" "<<direct;
    for(R v:b)std::cout<<" "<<v.l<<" "<<v.h;
    std::cout<<"\n";
 }
}
#else
int main(int argc,char**argv){
 using namespace increasing;
 if(argc>2||(argc==2&&(atoi(argv[1])<0||atoi(argv[1])>96)))return 2;
 R u(0,S);
 for(int k=0;k<=96;k++)if((argc==1&&k<96)||(argc==2&&atoi(argv[1])==k)){
    int i=k==96?7:k/12,j=k==96?3:(k/3)%4,s=k==96?1:k%3;
    R w(0,k==96?S:(i>=6?5*S/8:S/2));
    calls=depth=swaps=done=0;
    visit({R(i*S/8,(i+1)*S/8),R(S/2,S),R(j*S/4,(j+1)*S/4),w,w,w,u},s);
    printf("[PASS] %d/%d/%d visits %lld depth %lld swaps %lld direct %lld\n",i,j,s,calls,depth,swaps,done);fflush(stdout);
 }
}
#endif
#endif
