#include "common.hpp"
R allow(R c){return c.h<=3*S/8?rational(1,4):rational(3,10);}
#include "curvature.hpp"

// Gain through five versus the maximum loss on the final pair, per d*(d-x).
bool exchange(Box b){
 R X=b[0],y=b[1],c=b[2],beta=b[3],t=b[4],C=b[5],H=1;
 R d=beta*c,x=X*d,T=t*sq(c),t6=t*sq(d),Y=d/2,V=x/2;
 I total=0;
 for(int i:{1,-1}){
    R v=bias(V,y,t,i),v1=bias(Y,y,t,i);
    R dv=signedval(cut(ks(V,Y,y,t,i),0,S/2),i)/2;
    R p2=prob(V,y,t,i),p21=prob(Y,y,t,i);
    R dp2=signedval(ps(V,Y,y,t),i)/2;
    for(int j:{1,-1}){
      const int n4=1,is=i;
      R u=bias(v,H,t,j),u1=bias(v1,H,t,j);
      R k=bias(u,C,t,-n4);
      if(k.l>=c.h)continue;
      R kn=bias(u1,C,t,-n4);
      R du=signedval(dv,j*n4)*cut(ks(v,v1,H,t,j),0,9*S/16);
      R dk=(0-du)*cut(ks(u,u1,C,t,-n4),0,2*S);

      // For i*j positive the new bias is smaller, hence active whenever the old one is.
      if(kn.h>c.l && i*j*n4<0)dk=R(min<I>(0,dk.l),max<I>(0,dk.h));
      k.h=min(k.h,c.h);
      R a=unit(k/c),an=unit(cap(kn,c)/c);
      R p3=prob(v,H,t,j),p31=prob(v1,H,t,j);
      R p=p2*p3,p1=p21*p31;
      R dp=dp2*p3+p21*signedval(dv,j)*ps(v,v1,H,t);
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
            R rate=2*(1-t6)/sq(2+t6/4)-rational(11,16)*big(gam,0-gam);
            R sv=X*w;
            R ss=signedval(sv,is);
            R exact=2*(1-t6*sq(sv))/(D(ss,1,t6)*D(ss,X,t6))
                    -signedval(gam,is)*ks(z,sv,1,t6,is);
            rate=big(rate,exact);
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
 R ty=t*sq(y),th=t*sq(H);
 R primary=(1+X)*(3-ty+sq(ty)/4)*(3-th+sq(th)/4-2*allow(c))/64;
 if(total<primary.l)return true;
 R v=bias(V,y,t,1),p=prob(Y,y,t,1),K2=ks(V,Y,y,t,1);
 if(d.h==0)return false;
 auto derivative=[&](R v){
 R slope=v*allow(c);
 for(int j:{1,-1}){
   const int n=1;
   R u=bias(v,H,t,j),k=bias(u,C,t,-n);
   if(k.l>=c.h)continue;
   R a=signedval(u,n);
   R ep=plus(2*c-C+a-c*t*a*(C+a)),ek=1-c*t*(C+2*a);
   R kp=0-cut(kv(a,C,t,-1),0,2*S);
   R val=k*sq(ep)/(4*c),der=(kp*sq(ep)+2*k*ep*ek)/(4*c);
   slope=slope+signedval(pv(v,H,t)*val,j)+signedval(prob(v,H,t,j)*der*kv(v,H,t,j),j*n);
 }
 return plus(slope);};
 R slope=derivative(v);
 R bonus=cap((1+X)/(8*y),p*K2/(2*right(d)))*plus(slope);
 if(total<(primary+bonus).l)return true;
 if(d.l<=0)return false;
 R tau=plus((1+X)/(8*y)-p*K2/(2*d));
 R extra=tau*derivative(bias(V,y,t,-1));
 return total<(primary+bonus+extra).l;

}



// For descending tails the largest opening is the sixth ability d <= c.
void curve(Box b,int depth){
 b[0].h=min(b[0].h,bias(b[3]/2,1,b[1],1).h);
 if(b[0].l>b[0].h)return;
 guard(b,depth);
 if(convex(b)){accept(depth);return;}
 constexpr int wt[]={1,1,1,1,1,1};
 divide(b,depth,wt,curve);
}
void descending(Box b,int depth){
 guard(b,depth);
 auto [X,y,c,beta,t,w]=b;
 R d=c*beta,x=X*d;
 if(exchange(b)||fourth(x,y,w,c,d,t,true)){accept(depth);return;}
 constexpr int wt[]={3,6,8,5,2,4};
 divide(b,depth,wt,descending);
}
int main(){
 R unit(0,S),w(13*S/16,S),y(2*S/3,S);
 curve({R(0,5*S/8),unit,w,R(S/64,3*S/8),0,0},0);
 curve({R(0,5*S/8),unit,w,R(3*S/8,S/2),0,0},0);
 printf("[PASS] descending curvature visits %lld leaves %lld depth %lld\n",nodes,leaves,deep);
 I count=0,accepted=0,height=0;
 for(int i=1;i<32;i++){
   nodes=leaves=deep=0;
   descending({unit,y,R(i*S/64,(i+1)*S/64),unit,unit,w},0);
   count+=nodes;accepted+=leaves;height=max(height,deep);
 }
 printf("[PASS] descending visits %lld leaves %lld depth %lld\n",count,accepted,height);
}
