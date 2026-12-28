#include "common.hpp"
R allow(R){return rational(3,10);}
#include "curvature.hpp"

bool margin(Box Bx,R eta){
 R X=Bx[0],y=Bx[1],beta=Bx[2],c=Bx[3],t=Bx[4],H=1,C=Bx[5];
 R b=R(max(S/32,(beta*c).l),(beta*c).h);
 R x=R((X*c).l,min((X*c).h,b.h));
 R t6=t*sq(c),Y=c/2,V=x/2;
 I total=0,cost5=0;
 for(int ii:{1,-1}){
    R v=bias(V,y,t,ii),v1=bias(Y,y,t,ii);
    R dv=signedval(cut(ks(V,Y,y,t,ii),0,S/2),ii)/2;
    R p2=prob(V,y,t,ii),p21=prob(Y,y,t,ii);
    R dp2=signedval(ps(V,Y,y,t),ii)/2;
    for(int j:{1,-1}){
      R u=bias(v,H,t,j),u1=bias(v1,H,t,j);
      constexpr int e=-1; // After fourth confirmation the weak suffix copies.
      {
      int i=-e*ii;
      R k=bias(u,C,t,e);
      R ko=k/c;
      if(j==1){
        ko=eta;
        if(i==1){
          R m0=bias(V,y,t,-1),s0=bias(m0,H,t,1);
          R slopeV=cut(ks(V,0-V,y,t,1),0,S/2);
          R slopeU=cut(ks(v,m0,H,t,1),0,9*S/16);
          R slopeK=cut(ks(u,s0,C,t,-1),0,3*S/2);
          ko=plus(eta-X*slopeV*slopeU*slopeK);
        }
        if((c*ko).l>k.h||(c*ko).h<k.l)return 1;
        k=cut(k,(c*ko).l,(c*ko).h);
      }
      if(k.l>=c.h)continue;
      if(j==1){if(k.l>b.h)return 1;k.h=min(k.h,b.h);}
      R kn=bias(u1,C,t,e);
      R du=signedval(dv,j)*cut(ks(v,v1,H,t,j),0,9*S/16);
      R dk=signedval(du,e)*cut(ks(u,u1,C,t,e),0,3*S/2);
      bool skip=k.h>=c.l;  // k>=c makes old votes five through seven worthless.
      k.h=min(k.h,c.h);
      if(i==1&&j==1){if(kn.l>k.h)return 1;kn.h=min(kn.h,k.h);}
      R a=cap(k,b),an=cap(kn,b);
      // Secant slope of min(k,b). At equality either endpoint suffices.
      R theta(0,S);
      if((i==1&&j==1)||(k.h<=b.l&&kn.h<=b.l))theta=1;
      else if(k.l>=b.h&&kn.l>=b.h)theta=0;
      else theta=fraction(plus(b-cap(k,kn)),plus(big(dk,0-dk))*(1-X)*c);
      R p3=prob(v,H,t,j),p31=prob(v1,H,t,j);
      R p=p2*p3,p1=p21*p31;
      R dp=dp2*p3+p21*signedval(dv,j)*ps(v,v1,H,t);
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
        R q=cut(ks(a,an,b,t,l),0,up(2*S,3));
        R gam=dk*signedval(theta*q,l);
        // On confirmation add back any excess beyond b.
        if(l>0){
         r=big(r,k);s=big(s,kn);
         gam=dk*(1-theta*(1-q));
        }
        if(r.l>=c.h)continue;
        R J=prob(a,b,t,l);
        R f=neg*J-p1*W1*signedval(dk,l)*theta*ps(a,an,b,t);
        R m=p*h*ko*J;
        R az=cap(ko,beta);
        R zz=bias(az,beta,t6,l);
        if(l>0)zz=big(zz,ko);
        R z=cut(unit(r/c),zz.l,zz.h);
        if(l<0)m=cap(m,cap(p*h*beta/8,p*h*z*(a/b)*sq(D(0-a,b,t)/2)));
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
        R end=plus(m*L+f*Q)*sq(gap)/beta;
        if(i==-1||s.h<(c*X).l){
            R rate=2*(1-t6)/sq(2+t6/4)-rational(2,3)*big(gam,0-gam);
            // Exact active secant of the sixth output. For a negative-sign
            // copy the new probability Q is zero and this term vanishes.
            R u6=X*w;
            R rate1=(2*(1-signedval(gam,i))+t6*(signedval(gam*(X-z*u6),i)-(z+gam)*(z+u6)))/(D(signedval(z,i),1,t6)*D(signedval(w,i),1,t6*sq(X)));
            rate=big(rate,rate1);
            R lower=plus(m-(1-X)*f)*Q*plus(rate)*(2*gap+(1-X)*plus(rate))/beta;
            end=plus(end-lower);
        }
        if(X.h<S)end=cap(end,m*prob(z,1,t6,i)*sq(gap)/beta/(1-X));
        total+=max<I>(0,val.h+end.h);
      }
    }
 }
 }
 R A=t*sq(y),B=t*sq(H);
 if(((1+X)*(3-A+sq(A)/4)*(3-B+sq(B)/4)/64).l>total+cost5)return 1;
 R ty=t*sq(y),th=t*sq(H);
 R d=c; c=b;
 R primary=(1+X)*(3-ty+sq(ty)/4)*(3-th+sq(th)/4-rational(3,5))/64;
 if(total<primary.l)return 1;
 R v=bias(V,y,t,1),p=prob(Y,y,t,1),K2=ks(V,Y,y,t,1);
 if(d.h==0)return false;
 auto derivative=[&](R v){
 R slope=v*rational(3,10);
 for(int j:{1,-1}){
   const int n=1;
   R u=bias(v,H,t,j),k=bias(u,C,t,-n);
   if(k.l>=c.h)continue;
   R a=signedval(u,n);
   R ep=plus(2*c-C+a-c*t*a*(C+a)),ek=1-c*t*(C+2*a);
   R kp=0-cut(ks(a,a,C,t,-1),0,3*S/2);
   R val=k*sq(ep)/(4*c),der=(kp*sq(ep)+2*k*ep*ek)/(4*c);
   slope=slope+signedval(ps(v,v,H,t)*val,j)+signedval(prob(v,H,t,j)*der*ks(v,v,H,t,j),j*n);
 }
 return plus(slope);};
 R slope=derivative(v);
 R bonus=cap((1+X)/(8*y),p*K2/(2*right(d)))*plus(slope);
 if(total<(primary+bonus).l)return 1;
 if(d.l<=0)return false;
 R tau=plus((1+X)/(8*y)-p*K2/(2*d));
 R extra=tau*derivative(bias(V,y,t,-1));
 return total<(primary+bonus+extra).l;

}

void curve(Box b,int depth){
 guard(b,depth);
 if(convex(b)){accept(depth);return;}
 constexpr int wt[]={1,1,1,1,1,1};
 divide(b,depth,wt,curve);
}

// eta = r0/c, where r0 follows the initial split, third confirmation
// and fourth dissent. Reconstruct w before each attempted comparison.
void other(Box b,int depth){
 auto &[X,y,beta,c,t,eta]=b;
 X.h=min(X.h,beta.h);
 beta.l=max({beta.l,X.l,eta.l});
 eta.h=min(eta.h,beta.h);
 for(auto a:b)if(a.l>a.h)return;
 R s=bias(bias(X*c/2,y,t,-1),1,t,1);
 R range(13*S/16,S),r=bias(s,range,t,-1);
 if(r.l>=(beta*c).h||(eta*c).h<r.l||(eta*c).l>r.h)return;
 beta.l=max(beta.l,(left(r)/right(c)).l);
 c.l=max(c.l,(left(r)/right(eta)).l);
 eta=cut(eta,(r/c).l,(r/c).h);
 R C=s+2*eta*c*(1-t*sq(s))/(1+t*s*eta*c);
 if(C.h<range.l||C.l>S)return;
 C=cut(C,range.l,S);
 Box pair=b;pair[5]=C;
 guard(b,depth);
 if(margin(pair,eta)||fourth(X*c,y,C,c,beta*c,t,false)){accept(depth);return;}
 constexpr int wt[]={3,4,5,5,1,5};
 divide(b,depth,wt,other);
}
int main(){
 R unit(0,S),w(13*S/16,S),y(2*S/3,S);
 curve({R(0,5*S/8),unit,w,R(S/32,3*S/8),0,0},0);
 curve({R(0,5*S/8),unit,w,R(3*S/8,S/2),0,0},0);
 printf("[PASS] bca curvature visits %lld leaves %lld depth %lld\n",nodes,leaves,deep);
 I count=0,accepted=0,height=0;
 for(int i=2;i<32;i++){
   nodes=leaves=deep=0;
   other({unit,y,unit,R(i*S/64,(i+1)*S/64),unit,unit},0);
   count+=nodes;accepted+=leaves;height=max(height,deep);
 }
 printf("[PASS] bca visits %lld leaves %lld depth %lld\n",count,accepted,height);
}
