// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] third-fifth derivative arithmetic");std::exit(1);}}
I down(I n,I d){check(d>0);return n/d-(n%d<0);}
I up(I n,I d){return -down(-n,d);}
struct R{
 I l,h;
 R(I v=0): l(v*S),h(v*S){}
 R(I a,I b):l(a),h(b){check(l<=h);}
};
R operator+(R a,R b){return R(a.l+b.l,a.h+b.h);}
R operator-(R a,R b){return R(a.l-b.h,a.h-b.l);}
R operator*(R a,R b){
 if(a.l>=0&&b.l>=0)return R(a.l*b.l/S,(a.h*b.h+S-1)/S);
 I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return R(down(min(min(x,y),min(z,w)),S),up(max(max(x,y),max(z,w)),S));
}
R operator/(R a,R b){check(b.l>0);
 return R(down(a.l*S,a.l<0?b.l:b.h),up(a.h*S,a.h<0?b.h:b.l));}
R plus(R a){return R(max<I>(0,a.l),max<I>(0,a.h));}
R roof(R a,I h){return R(a.l,min(a.h,h));}
R sq(R a){return a*a;}
using Box=std::array<R,5>;
I leaves=0,nodes=0,deep=0;
bool test(Box p,int kind){
 R u=p[0],w=p[1],h=p[2],t=p[3],d=p[4];
 if(h.l>w.h)return true;
 w.l=max(w.l,h.l);h.h=min(h.h,w.h);
 R k=1-u*w,delta=u*h,c=1-u*(w-h);
 c=R(max(k.l,c.l),min(S,c.h));if(d.l>c.h)return true;
 d.h=min(d.h,c.h);c.l=max(c.l,d.l);
 R cap=(1-2*w)/(k*(2+u));if(t.l>cap.h)return true;
 t.h=min(t.h,cap.h);
 R M=(2-2*t*sq(u))/(1+t*k*u),C=u+k*M;
 C.l=max(C.l,2*S); if(C.l>C.h||t.l>(R(1)/sq(C)).h)return true;
 t.h=min(t.h,(R(1)/sq(C)).h);
 R W=k*sq(M),m=t*(C+2*u);
 R E=2-t*k*(c+k),F=2+t*k*delta,L=delta/E,H=(c+k)/F;
 R Q=delta*E/(4*c),P=1-Q;
 // y = (d-R)_+ / (2d), g(d,R)=dy^2
 auto slope=[&](R a){
    if(d.h<=a.l)return R(0);
    return R(d.l>a.h?(d.l-a.h)*S/(2*d.l):0,up((d.h-a.l)*S,2*d.h));
 };
 R yh=kind==-1?R(0):slope(H),yl=kind==1?R(0):slope(L);
 R gh=d*sq(yh),gl=d*sq(yl);
 R g0=delta*delta/(4*c);
 R G=g0+P*gh+Q*gl;
 // (d-H)_+ / u <= (c-H) / u = h(1+tck)/F.
 R ghOverU=yh*h*(1+t*c*k)/(2*F);
 ghOverU.l=0;if(u.l>0)ghOverU=roof(ghOverU,(gh/u).h);
 R loss=(kind<0?R(0):(kind==0?R(1)/4:R(3)/8))*W*
    (h*delta/(4*c)+P*ghOverU+h*E/(4*c)*gl);
 R lam=kind==0?R(463)/1000:R(42)/100;
 R eps=kind==0?R(5)/1000:R(9)/1000;
 R pk=(2+t*(sq(c)-3*sq(k)))/(4*c);
 R qc=k*(2-t*(sq(c)+sq(k)))/(4*sq(c));
 R hc=2*(1-t*sq(k))/sq(F),lc=2*(1-t*sq(k))/sq(E);
 R hk=(2-t*(sq(c)-2*c*k-sq(k)))/sq(F);
 R neg_lk=(2-t*(sq(c)+2*c*k-sq(k)))/sq(E);
 R d0=delta/(2*c);
 R Gk=0-d0+pk*(gh-gl)-P*yh*hk+Q*yl*neg_lk;
 R Gc=d0*(1+k/c)/2+qc*(gl-gh)-P*yh*hc-Q*yl*lc;
 R DonH=P*yh*(1-yh),DonL=Q*yl*(1-yl);
 // s(1-s^2)<= 0.385, 0<=s<=1, with s=L/d.
 R beta=E*E*R(385)/(16000*c);
 DonL=roof(DonL,(beta*d).h);
 R T=(M+(C-u)*m)*G + W*plus(1-m*k)/M*Gk;
 R cost=loss+T*(kind==0?R(44)/100:R(4)/10);
 if(T.h>0)cost=loss+T*(R(72)/100);
 if((cost+W*Gc-lam*c-eps*u).h>=0)return false;
 R rest=cost+W*DonH-eps*u;
 if((rest+W*DonL-lam*d).h<0 || (rest+(W*beta-lam)*d).h<0)return true;
 if(yh.h>0)return false;
 R coef=kind==-1?R(0):kind==0?R(1)/4:R(3)/8;
 R A=R(kind==0?44:40)/100, alpha(A.l,(R(72)/100).h);
 R B=alpha*plus(1-m*k)/M;
 R qOverU=h*E/(4*c);
 R gOverU=h*delta/(4*c)+qOverU*gl;
 R U=coef*W*h*h/(4*c)+alpha*(M+(C-u)*m)*gOverU+
     B*W*(qOverU*yl*neg_lk-h/(2*c));
 R D=W*beta-lam+W*plus(coef*qOverU-B*pk)*sq(yl);
 return U.h<eps.l && D.h<0;
}
void visit(Box p,int kind,I depth=0){
 ++nodes;
 if(test(p,kind)){++leaves;deep=max(deep,depth);return;}
 if(depth>=90||nodes>80000000){
    std::printf("[FAIL] unresolved branch %d at depth %lld after %lld visits",kind,depth,nodes);
    for(auto a:p)std::printf(" %lld..%lld",a.l,a.h);
    std::puts("");std::exit(1);
 }
 I weights[]={8,6,9,22,8};int j=0;I span=0;
 for(int i=0;i<5;i++){
   I v=(p[i].h-p[i].l)*weights[i];
   if(v>span){span=v;j=i;}
 }
 auto b=p;check(span>0);
 b[j].l=p[j].h=(p[j].l+p[j].h)/2;
 visit(p,kind,depth+1);visit(b,kind,depth+1);
}
int main(){
 for(int kind:{-1,1,0}){
  leaves=nodes=deep=0;
  visit({R(0,kind==0?3*S/4:kind==1?7*S/8:S/2),R(0,S/2),R(0,S/2),R(0,S/4),R(0,S)},kind);
  std::printf("[PASS] third-fifth branch %d, %lld leaves, depth %lld\n",kind,leaves,deep);std::fflush(stdout);
 }
}
