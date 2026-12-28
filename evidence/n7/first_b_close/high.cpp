// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] close high arithmetic");std::exit(1);}}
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
bool prove(Box Bx){
 R X=Bx[0],y=Bx[1],beta=Bx[2],Z=Bx[3],c=1,t=Bx[4],C=Bx[5];
 R b=R(max(7*S/16,(beta*c).l),(beta*c).h),x=R(max((X*c).l,b.l),(X*c).h),t6=t*sq(c),Y=c/2,V=x/2;
 I total=0,upper=0,cost5=0; R alpha=beta*4/5;
 for(int ii:{1,-1}){
    R v=bias(V,y,t,ii),v1=bias(Y,y,t,ii);
    R dv=signedval(ks(V,Y,y,t,ii),ii)/2;
    R p2=prob(V,y,t,ii),p21=prob(Y,y,t,ii);
    R dp2=signedval(ps(V,Y,y,t),ii)/2;
    for(int j:{1,-1}){
      R u=bias(v,Z,t,j),u1=bias(v1,Z,t,j);
      for(int e:{-1,1}){
      if(e==1&&ii==1&&j==1)continue;
      int i=-e*ii;
      R k=bias(u,C,t,e);
      if(k.l>=c.h)continue;
      R kn=bias(u1,C,t,e);
      R du=signedval(dv,j)*ks(v,v1,Z,t,j);
      R dk=signedval(du,e)*cut(ks(u,u1,C,t,e),0,S/2);
      bool skip=k.h>=c.l;  // k>=c makes old votes five through seven worthless.
      k.h=min(k.h,c.h);
      R a=cap(k,b),an=cap(kn,b);
      // Secant slope of min(k,b). At equality either endpoint suffices.
      R theta(0,S);
      if(k.h<=b.l&&kn.h<=b.l)theta=1;
      else if(k.l>=b.h&&kn.l>=b.h)theta=0;
      else theta=fraction(plus(b-cap(k,kn)),big(dk,0-dk)*(1-X)*c);
      R p3=prob(v,Z,t,j),p31=prob(v1,Z,t,j);
      R p=p2*p3,p1=p21*p31;
      R dp=dp2*p3+p21*signedval(dv,j)*ps(v,v1,Z,t);
      R B=2+t*(sq(C)-sq(u)-u*u1-sq(u1));
      R h=sq(D(signedval(u,e),C,t)/2),W=k*h;
      R W1=(C+signedval(u1,e))*D(signedval(u1,e),C,t)/4;
      R neg=(signedval(p1*du,-e)*B/4-dp*W);
      R g=plus(b-k),gn=plus(b-kn);
      I loss5=((neg*sq(g)+p1*W1*dk*theta*(g+gn))/(b*c)).h;
      cost5+=skip?max<I>(0,loss5):loss5;
      for(int l:{1,-1}){
        if(i==1&&l!=(e<0?j:-1))continue;
        if(l<0&&k.l>=b.h)continue;
        R r=bias(a,b,t,l),s=bias(an,b,t,l);
        R q=ks(a,an,b,t,l);
        R gam=dk*signedval(theta*q,l);
        // On confirmation add back any excess beyond b.
        if(l>0){
         r=big(r,k);s=big(s,kn);
         gam=dk*(1-theta*(1-q));
        }
        if(r.l>=c.h)continue;
        R J=prob(a,b,t,l);
        R f=neg*J-p1*W1*signedval(dk,l)*theta*ps(a,an,b,t);
        R m=p*W*J/c;
        R ko=cap(k/c,beta);
        R zz=bias(ko,beta,t6,l);
        if(l>0)zz=big(zz,k/c);
        R z=cut(unit(r/c),zz.l,zz.h);
        R w=fraction(s,c*X),w1=fraction(plus(z+gam*(1-X)),X);
        if(w1.l>w.h||w1.h<w.l)continue;
        w=cut(w,w1.l,w1.h);
        R val=m*(1-z*w+gam*(2-z-w))+f*X*sq(1-w);
        if(X.h<S)val=cap(val,m*sq(1-z)/(1-X));
        R Q=prob(w,1,t6*sq(X),i);
        R L=signedval((t6*w*(1+X+gam*(z+X*w))-(w+gam)*(2+t6*(1-sq(z))))/4,i);
        if(i==1 && s.h>=(X*c).l)L=plus(L);
        R h6=bias(z,1,t6,i);
        // Raise the seventh ability to b in the positive loss.
        R gap=plus(beta-h6);
        R gain=m*L+f*Q,rel=0,floor=0;
        R tiny=plus(alpha-h6);
        R end=plus(gain)*sq(gap)/beta;
        R small=plus(gain)*sq(tiny)/alpha;
        if(i==-1||s.h<(c*X).l){
            R rate=2*(1-t6)/sq(2+t6/4)-rational(13,16)*big(gam,0-gam);
            // Exact active secant of the sixth output. For a negative-sign
            // copy the new probability Q is zero and this term vanishes.
            R u6=X*w;
            R rate1=(2*(1-signedval(gam,i))+t6*(signedval(gam*(X-z*u6),i)-(z+gam)*(z+u6)))/(D(signedval(z,i),1,t6)*D(signedval(w,i),1,t6*sq(X)));
            rate=big(rate,rate1);
            R lower=plus(m-(1-X)*f)*Q*plus(rate)*(2*gap+(1-X)*plus(rate))/beta;
            end=plus(end-lower);
            rel=plus(m-(1-X)*f)*Q*plus(rate);
            floor=(1-X)*plus(rate);
            small=plus(small-rel*(2*tiny+floor)/alpha);
        }
        if(X.h<S)end=cap(end,m*prob(z,1,t6,i)*sq(gap)/beta/(1-X));
        if(X.h<S)small=cap(small,m*prob(z,1,t6,i)*sq(tiny)/alpha/(1-X));
        if(tiny.l>0){
          R H=big(gain*sq(gap)-rel*(2*gap+floor),gain*sq(tiny)-rel*(2*tiny+floor));
          if(H.h<0)end=cap(end,H/beta);
        }
        total+=max<I>(0,val.h+small.h);
        I joint=val.h+end.h;
        upper+= (skip||r.h>=c.l||(l<0&&k.h>=b.l))?max<I>(0,joint):joint;
      }
    }
 }
 }
 return max(total,upper)+cost5<((1+X)*(3-t*sq(y))*(3-t*sq(Z))/64).l;
}
void visit(Box b,bool curv,int depth=0){
 ++nodes;
 if(!curv){
    b[4].h=min(b[4].h,(1/sq(b[5])).h);
    if(b[4].h<b[4].l)return;
    b[3].l=max({b[3].l,b[1].l,(b[5]*4/7).l});
    b[3].h=min(b[3].h,(b[5]*8/13).h);
    b[1].h=min(b[1].h,b[3].h);
    b[2].h=min(b[2].h,b[0].h);
    b[0].l=max(b[0].l,b[2].l);
    if(b[1].l>b[1].h||b[2].l>b[2].h||b[3].l>b[3].h||b[0].l>b[0].h)return;
    R v=bias(b[0]/2,b[1],b[4],-1);
    R k=bias(bias(v,b[3],b[4],1),b[5],b[4],-1);
    if(k.l>=b[2].h)return;
    b[2].l=max(b[2].l,k.l);

    if(b[2].l>b[2].h||b[3].l>b[3].h)return;
 }
 if(prove(b)){
   ++leaves;deep=max<I>(deep,depth);return;
 }
 if(depth>=115||nodes>650000000){
  std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
  for(auto a:b)std::printf(" %.5g..%.5g",double(a.l)/S,double(a.h)/S);
  std::puts("");std::exit(1);
 }
 I wt[]={7,3,4,3,5,4};int j=0;I span=0;
 for(int i=0;i<6;i++){
  I w=(curv?1:wt[i])*(b[i].h-b[i].l);
  if(w>span){span=w;j=i;}
 }
 I mid=(b[j].h+b[j].l)/2;
 check(mid>b[j].l);Box r=b;
 b[j].h=mid;r[j].l=mid;
 if(j==4||j==5){visit(b,curv,depth+1);visit(r,curv,depth+1);}else{visit(r,curv,depth+1);visit(b,curv,depth+1);}
}
int main(){
 I edges[]={13*S/8,15*S/8,17*S/8,5*S/2,25*S/8,4*S};
 I cuts[]={17*S/20,9*S/10,S};
 for(int i=1;i>=0;i--)for(int j=4;j>=0;j--){
   visit({R(cuts[i],S),R(S,up(16*S,7)),R(cuts[i],cuts[i+1]),R(S,up(16*S,7)),R(0,up(64*S,169)),R(edges[j],edges[j+1])},false);
   std::printf("[PASS] close high %d,%d cumulative %lld boxes depth %lld\n",i,j,leaves,deep);
   std::fflush(stdout);
 }
}
