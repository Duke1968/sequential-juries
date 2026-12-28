#define BCA1_PROBE
#include "../v3b1/verify.cpp"
#include "../q3top/secant.hpp"
namespace guide{
I visits=0,depth=0;
constexpr int C=9;
void tree(R z,R b,R t,int d,int key){
 ++visits;depth=max<I>(depth,d);
 R r=z*b;
 R E=pt(S>>C);
 R l=key==0 ? vs::T(r,b,t,b) - (z*z-4)/16+E
          : vs::F(r,b,t,1) - (6-4*z-2*z*z)/16+t*z/3+E;
 if(l.l>=0)return;
 if(d>50||visits>6000000){
  printf("[FAIL] case %d %lld d%u",key,visits,d);
  for(R v:{z,b,t,l})printf(" %.6f-%.6f",v.l/double(S),v.h/double(S));
  puts("");exit(1);
 }
 auto w=[](R a){return a.h-a.l;};
 R* p=&z;
 if(2*w(b)>w(z))p=&b;
 if(w(t)>2*w(z)&&w(t)>4*w(b))p=&t;
 I m=(p->l+p->h)/2,h=p->h;p->h=m;
 tree(z,b,t,d+1,key);
 p->l=m;p->h=h;
 tree(z,b,t,d+1,key);
}
void go(int k){
 visits=depth=0;
 tree(R(0,S),R(S/8,S),R(0,3*S/32),0,k);
 printf("[PASS] %d %lld nodes %lld depth\n",k,visits,depth);fflush(stdout);
}
}

namespace nine{
using midfour::trim;
using midfour::dim;
using midfour::visits;
using midfour::dep;
using midfour::dom;
using midfour::cent;
using trial::switch24;
I quadratic,exchange;
// Uniform bound for reversing b,c. Requires w>=27/32, b>=1/16, t<=3/8.
bool sufficient(B b){
 auto [x,y,w,a,c,e,t]=b;
 R q=half(x);
 R v=plusK(q,y,t),m=km(q,y,t);
 R u=plusK(v,1,t),s=plusK(m,1,t),d=km(m,1,t),l=km(v,1,t);
 if(u.h>=w.l||s.h>=w.l)return false;
 R h=km(u,w,t),r=km(s,w,t),r2=km(d,w,t),r3=plusK(l,w,t);
 if(r.l<=0||h.h>=r.l)return false;
 R P=prob(q,y,t),V=prob(v,1,t),M=prob(m,1,t);
 R A=P*V*(1-prob(u,w,t));
 R B0=(1-P)*M*(1-prob(s,w,t));
 R B2=(1-P)*(1-M)*(1-prob(d,w,t));
 R B3=P*(1-V)*prob(l,w,t);
 R f=pt(S/512),theta=pt((t*c*c).h);
 R spend=0;
 for(auto term:{std::pair<R,R>{r2,B2},{r3,B3}}){
  if(term.first.l>=a.h)continue;
  R z=pt((term.first/a).l);
  spend=spend+term.second*((4-z*z)/16+f);
 }
 R k=pt((h/r).h);
 R L=pt(A.l),N=pt(B0.h);
 R C=L*(6-16*f)-N*(4+16*f)-16*pt(spend.h);
 R D=L*k*(4+16*theta/3),Q=N-2*L*k*k;
 R rL=pt((r/a).l),rH=pt(min(S,(r/a).h));
 if(rL.l>S)return false;
 R j=pt((rL.l+rH.h)/2);
 if(Q.l>0)j=lo(rH,hi(rL,half(D/Q)));
 R out=C-j*D+j*j*Q;
 if(Q.l>=0)out=out+(2*j*Q-D)*(R(rL.l,rH.h)-j);
 else out=C-rH*D+rH*rH*Q;
 return out.l>0;
}

void visit(B b,int depth=0){
 if(!trim(b))return;
 if(++visits>40000000||depth>56){
    printf("[FAIL] subdivision exceeded bounds at %lld visits, depth %d\n",visits,depth);
    exit(1);
 }
 dep=max<I>(dep,depth);
 if(sufficient(b)){++quadratic;return;}
 if(switch24(b)){++exchange;return;}
 if(midfour::test(b))return;
 const int wt[]={4,4,5,6,5,3,2};int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(dim>=0)k=dim;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visit(a,depth+1);visit(b,depth+1);
}
void panel(int j,int cut,int end){
 check(27<=j&&j<=29);
 visits=cent=dom=dep=quadratic=exchange=0;
 R hi(S/2,S),lo(0,S/2),b(S/16,S/2);
 visit({hi,hi,R(j*S/32,(j+1)*S/32),b,R(cut*S/32,end*S/32),lo,R(0,j==27?S/4:3*S/8)});
 printf("[PASS] 3564120 w%d c%d-%d visits %lld depth %lld quadratic %lld swap %lld center %lld sort %lld\n",
        j,cut,end,visits,dep,quadratic,exchange,cent,dom);
 fflush(stdout);
}
}
#ifndef Q3MID_PROBE
int main(int argc,char**argv){
 check(argc<=2);
 int h=argc==2?atoi(argv[1]):-1;
 check(-1<=h&&h<=9);
 if(h<=0){guide::go(1);guide::go(0);}
 for(int i=1;i<=9;i++)if(h<0||h==i){
   int c[]={2,5,8,16};
   nine::panel(27+(i-1)/3,c[(i-1)%3],c[(i-1)%3+1]);
 }
}
#endif
