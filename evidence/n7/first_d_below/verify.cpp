// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] first-sixth arithmetic");std::exit(1);}}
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
R sq(R a){return a*a;}
R big(R a,R b){return R(max(a.l,b.l),max(a.h,b.h));}
R rational(int n,int d){return R(n)/d;}

R cap(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
R cut(R a,I l,I h){return R(max(a.l,l),min(a.h,h));}
R D(R v,R w,R t){ return 2+t*v*(w-v); }
R K(R v,R w,R t){return (w+v)/D(v,w,t);}
R P(R v,R w,R t){return (w+v)*D(v,w,t)/(4*w);}
R left(R a){return R(a.l,a.l);}
R right(R a){return R(a.h,a.h);}
R lower(R x,I m){return R(max(x.l,m),x.h);}
R upper(R x,I m){return R(x.l,min(x.h,m));}
R signedval(R x,int s){return s>0?x:0-x;}
// Assume 0 <= x <= b, after intersecting the marginal ranges.
R bias(R x,R b,R t,int s){
 if(s>0)return R(max(x.l,K(left(x),left(b),right(t)).l),min(b.h,K(right(x),right(b),left(t)).h));
 I l=x.h>=b.l?0:K(0-right(x),left(b),left(t)).l;
 return R(l,min(up(b.h,2),K(0-left(x),right(b),right(t)).h));
}
R prob(R x,R b,R t,int s){
 R q(max<I>(0,P(0-right(x),left(b),right(t)).l),min(S/2,P(0-left(x),right(b),left(t)).h));
 return s>0?1-q:q;
}
R pv(R x,R b,R t){return (2+t*(sq(b)-3*sq(x)))/(4*b);}
R kv(R x,R b,R t,int s){
 R v=signedval(x,s),D0=D(v,b,t);
 return rational(1,2)+(t*(3*sq(x)-sq(b))-sq(t)*sq(x)*sq(b-v)/2)/sq(D0);
}
// Secants in the signed prior
R ks(R x,R y,R b,R t,int e){
 R v=signedval(x,e),w=signedval(y,e);
 return (2-t*(b*b-b*(v+w)-v*w))/(D(v,b,t)*D(w,b,t));
}
R ps(R x,R y,R b,R t){return (2+t*(sq(b)-sq(x)-x*y-sq(y)))/(4*b);}
R unit(R a){return cut(a,0,S);}
R fraction(R a,R b){
 return R(b.h?min(S,down(a.l*S,b.h)):0,b.l?min(S,up(a.h*S,b.l)):S);
}
using Box=std::array<R,6>;
I nodes=0,leaves=0,deep=0;


#ifndef N7_FIRST_D_BELOW_HELPERS_ONLY
bool curvature(Box b){
 R v=b[0],t=b[1],C=b[2],c=b[3],lower=0;
 for(int j:{1,-1})for(int n:{1,-1}){
    if(n<0&&j>0)continue;
    R x=signedval(v,j),uu=bias(v,1,t,j),u=signedval(uu,n);
    R k=bias(uu,C,t,-n);
    if(k.l>=c.h)continue;
    bool may=k.h>=c.l;
    k.h=min(k.h,c.h);R w=c;w.l=max(w.l,k.l);
    R a=kv(x,1,t,1),pp=0-3*t*x/2,p=P(x,1,t);
    R E=plus(2*w-C+u-w*t*u*(C+u)),Ep=1-w*t*(C+2*u);
    R kp=0-cut(kv(u,C,t,-1),0,S/2);
    R J=k*sq(E)/(4*w),J1=kp*sq(E)/(4*w)+k*E*Ep/(2*w);
    R J2=k*sq(Ep+E*kp/k)/(2*w)+(kp+t*sq(k))*sq(E)/(2*w*k*D(0-u,C,t))-t*k*E;
    R cur=pp*J+signedval(rational(1,2)-pp*uu,n)*J1+p*sq(a)*J2;
    lower=lower+(may?cap(cur,0):cur);
 }
 return (lower+t/5).l>=0;
}

// x=X*d, d=beta*c
bool prove(Box b){
 R X=b[0],y=b[1],c=b[2],beta=b[3],t=b[4],C=b[5];
 R d=beta*c,x=X*d,T=t*sq(c),t6=t*sq(d),Y=d/2,V=x/2;
 I total=0;
 for(int i:{1,-1}){
    R v=bias(V,y,t,i),v1=bias(Y,y,t,i);
    R dv=signedval(ks(V,Y,y,t,i),i)/2;
    R p2=prob(V,y,t,i),p21=prob(Y,y,t,i);
    R dp2=signedval(ps(V,Y,y,t),i)/2;
    for(int j:{1,-1}){


      for(int n4:{1,-1}){
      if(n4<0&&j>0)continue;
      int is=i*n4;
      R u=bias(v,1,t,j),u1=bias(v1,1,t,j);
      R k=bias(u,C,t,-n4);
      if(k.l>=c.h)continue;
      R kn=bias(u1,C,t,-n4);
      R du=signedval(dv,j*n4)*ks(v,v1,1,t,j);
      R dk=(0-du)*cut(ks(u,u1,C,t,-n4),0,S/2);

      if(kn.h>c.l)dk=R(min<I>(0,dk.l),max<I>(0,dk.h));
      k.h=min(k.h,c.h);
      R a=unit(k/c),an=unit(cap(kn,c)/c);
      R p3=prob(v,1,t,j),p31=prob(v1,1,t,j);
      R p=p2*p3,p1=p21*p31;
      R dp=dp2*p3+p21*signedval(dv,j)*ps(v,v1,1,t);
      R B=2+t*(sq(C)-sq(u)-u*u1-sq(u1));
      R h=sq(D(signedval(u,-n4),C,t)/2),W=k*h;
      R W1=(C+signedval(u1,-n4))*D(signedval(u1,-n4),C,t)/4;
      R neg=(p1*du*B/4-dp*W);
      for(int l:{1,-1}){
        if(is==1&&l!=j)continue;
        R r=bias(a,1,T,l);
        if(r.l>=beta.h)continue;
        R s=bias(an,1,T,l);
        R J=prob(a,1,T,l);
        R gam=signedval(dk,l)*ks(a,an,1,T,l);
        R f=neg*J-p1*W1*signedval(dk,l)*ps(a,an,1,T)/c;
        R zz=fraction(r,beta);
        I top=0;
        int n=1+int((zz.h-zz.l)*(l==-1?16:6)/S);
        for(int jz=0;jz<n;++jz){
        R z(zz.l+(zz.h-zz.l)*jz/n,zz.l+(zz.h-zz.l)*(jz+1)/n);
        R w=fraction(s,beta*X),w1=fraction(plus(z+gam*(1-X)),X);
        if(w1.l>w.h||w1.h<w.l)continue;
        w=cut(w,w1.l,w1.h);
        R div=l==1?J/lower(beta,r.l):z*sq(D(0-a,1,T)/2);
        R m=p*a*h*div;
        R val=m*(1-z*w+gam*(2-z-w))+f*X*sq(1-w);
        if(X.h<S)val=cap(val,m*sq(1-z)/(1-X));
        R Q=prob(w,1,t6*sq(X),is);
        R L=signedval((t6*w*(1+X+gam*(z+X*w))-(w+gam)*(2+t6*(1-sq(z))))/4,is);
        if(is==1 && s.h>=(X*beta).l)L=plus(L);
        R h6=bias(z,1,t6,is);
        R end=plus(m*L+f*Q)*sq(1-h6);
        if(is==-1||s.h<(beta*X).l){
            R rate=2*(1-t6)/sq(2+t6/4)-rational(3,4)*big(gam,0-gam);
            R lower=plus(m-(1-X)*f)*Q*plus(rate)*2*(1-h6);
            end=plus(end-lower);
        }
        if(X.h<S)end=cap(end,m*prob(z,1,t6,is)*sq(1-h6)/(1-X));
        top=max(top,val.h+end.h);
        }
        total+=top;
      }


      }
    }
 }
 R primary=(1+X)*(3-t)*(3-t-2*t/5)/64;
 if(total<primary.l)return true;
 R v=bias(V,y,t,1),p=prob(Y,y,t,1),K2=ks(V,Y,y,t,1);
 if(v.l<S/4)return false;
 R slope=t*v/5;
 for(int j:{1,-1})for(int n:{1,-1}){
   if(j>0&&n<0)continue;
   R u=bias(v,1,t,j),k=bias(u,C,t,-n);
   if(k.l>=c.h)continue;
   R a=signedval(u,n);
   R ep=plus(2*c-C+a-c*t*a*(C+a)),ek=1-c*t*(C+2*a);
   R kp=0-cut(kv(a,C,t,-1),0,S/2);
   R val=k*sq(ep)/(4*c),der=(kp*sq(ep)+2*k*ep*ek)/(4*c);
   slope=slope+signedval(pv(v,1,t)*val,j)+signedval(prob(v,1,t,j)*der*kv(v,1,t,j),j*n);
 }
 R bonus=cap((1+X)/(8*y),p*K2/(2*right(d)))*plus(slope);
 return total<(primary+bonus).l;

}

void visit(Box b,bool curv,int depth=0){
 ++nodes;
 if(curv){b[1].h=min(b[1].h,(1/sq(b[2])).h);if(b[1].h<b[1].l)return;}else{
    b[4].h=min(b[4].h,(1/sq(b[5])).h);
    if(b[4].h<b[4].l)return;
    b[1].l=max(b[1].l,(b[0]*b[3]*b[2]).l);
    if(b[1].l>b[1].h)return;
 }
 if(curv?curvature(b):prove(b)){
   ++leaves;deep=max<I>(deep,depth);return;
 }
 if(depth>=115||nodes>14000000){
  std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
  for(auto a:b)std::printf(" %.5g..%.5g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={4,3,5,6,9,3};int j=0;I span=0;
 for(int i=0;i<6;i++){
  I w=(curv?1:wt[i])*(b[i].h-b[i].l);
  if(w>span){span=w;j=i;}
 }
 I mid=(b[j].h+b[j].l)/2;
 check(mid>b[j].l);Box r=b;
 b[j].h=mid;r[j].l=mid;
 if(j>=4){visit(b,curv,depth+1);visit(r,curv,depth+1);}else{visit(r,curv,depth+1);visit(b,curv,depth+1);}
}
int main(){


 visit({R(0,3*S/4),R(0,up(16*S,49)),R(7*S/4,2*S),R(7*S/16,S),0,0},true);
 std::printf("[PASS] fifth contribution curvature %lld boxes depth %lld\n",leaves,deep);std::fflush(stdout);
 nodes=leaves=deep=0;
 visit({R(0,S),R(S/2,S),R(7*S/16,S),R(0,S),R(0,up(16*S,49)),R(7*S/4,2*S)},false);
 std::printf("[PASS] first-sixth %lld boxes depth %lld\n",leaves,deep);
}
#endif

