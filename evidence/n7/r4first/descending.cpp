#define N7_FIRST_D_BELOW_HELPERS_ONLY
#include "../first_d_below/verify.cpp"

// Convexity in v after averaging over both signs at H.
bool convex(Box b){
 R v=b[0],t=b[1],C=1,H=b[2],c=b[3],lower=0;
 for(int j:{1,-1}){
    const int n=1;
    R x=signedval(v,j),uu=bias(v,H,t,j),u=signedval(uu,n);
    R k=bias(uu,C,t,-n);
    if(k.l>=c.h)continue;
    bool may=k.h>=c.l;
    k.h=min(k.h,c.h);R w=c;w.l=max(w.l,k.l);
    R a=kv(x,H,t,1),pp=0-3*t*x/(2*H),p=P(x,H,t);
    R E=plus(2*w-C+u-w*t*u*(C+u)),Ep=1-w*t*(C+2*u);
    R kp=0-cut(kv(u,C,t,-1),0,S);
    R J=k*sq(E)/(4*w),J1=kp*sq(E)/(4*w)+k*E*Ep/(2*w);
    R J2=k*sq(Ep+E*kp/k)/(2*w)+(kp+t*sq(k))*sq(E)/(2*w*k*D(0-u,C,t))-t*k*E;
    R cur=pp*J+signedval(1/(2*H)-pp*uu,n)*J1+p*sq(a)*J2;
    lower=lower+(may?cap(cur,0):cur);
 }
 return (lower+rational(1,4)).l>=0;
}

// Gain through five versus the maximum loss on the final pair, per d*(d-x).
bool exchange(Box b){
 R X=b[0],y=b[1],c=b[2],beta=b[3],t=b[4],C=1,H=b[5];
 R d=beta*c,x=X*d,T=t*sq(c),t6=t*sq(d),Y=d/2,V=x/2;
 I total=0;
 for(int i:{1,-1}){
    R v=bias(V,y,t,i),v1=bias(Y,y,t,i);
    R dv=signedval(ks(V,Y,y,t,i),i)/2;
    R p2=prob(V,y,t,i),p21=prob(Y,y,t,i);
    R dp2=signedval(ps(V,Y,y,t),i)/2;
    for(int j:{1,-1}){
      const int n4=1,is=i;
      R u=bias(v,H,t,j),u1=bias(v1,H,t,j);
      R k=bias(u,C,t,-n4);
      if(k.l>=c.h)continue;
      R kn=bias(u1,C,t,-n4);
      R du=signedval(dv,j*n4)*ks(v,v1,H,t,j);
      R dk=(0-du)*cut(ks(u,u1,C,t,-n4),0,S);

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
 R primary=(1+X)*(3-ty+sq(ty)/4)*(3-th+sq(th)/4-rational(1,2))/64;
 if(total<primary.l)return true;
 R v=bias(V,y,t,1),p=prob(Y,y,t,1),K2=ks(V,Y,y,t,1);
 if(d.h==0)return false;
 auto derivative=[&](R v){
 R slope=v*rational(1,4);
 for(int j:{1,-1}){
   const int n=1;
   R u=bias(v,H,t,j),k=bias(u,C,t,-n);
   if(k.l>=c.h)continue;
   R a=signedval(u,n);
   R ep=plus(2*c-C+a-c*t*a*(C+a)),ek=1-c*t*(C+2*a);
   R kp=0-cut(kv(a,C,t,-1),0,S);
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


void visit(Box b,bool curv,int dep=0){
 if(curv){
    b[0].h=min(b[0].h,bias(rational(1,4),b[2],b[1],1).h);
    b[2].l=max(b[2].l,2*b[0].l-S/4);
 }else{
    b[1].h=min(b[1].h,b[5].h);
    b[5].l=max(b[5].l,b[1].l);
 }
 for(auto v:b)if(v.l>v.h)return;
 if(++nodes>8000000||dep>68){
   printf("[FAIL] %lld depth %d",nodes,dep);
   for(auto v:b)printf(" %.8f..%.8f",double(v.l)/S,double(v.h)/S);
   puts("");exit(1);
 }
 if(curv?convex(b):exchange(b)){
   ++leaves;deep=max<I>(deep,dep);return;
 }
 int wt[]={3,6,8,5,2,4},j=0;
 for(int i=1;i<6;i++)if((curv?1:wt[i])*(b[i].h-b[i].l)>(curv?1:wt[j])*(b[j].h-b[j].l))j=i;
 I mid=(b[j].h+b[j].l)/2;
 check(mid>b[j].l);
 Box r=b;b[j].h=mid;r[j].l=mid;
 visit(r,curv,dep+1);visit(b,curv,dep+1);
}
int main(){
 R u(0,S),c(3*S/32,S/2),H(8*S/13,S);
 I count=0,accepted=0,height=0;
 for(int i=2;i<16;i++){
   nodes=leaves=deep=0;
   if(i==2)visit({R(0,5*S/8),u,H,c,0,0},true);
   else visit({u,R(S/2,S),R(i*S/32,(i+1)*S/32),u,u,H},false);
   if(i==2)printf("[PASS] curvature visits %lld leaves %lld depth %lld\n",nodes,leaves,deep);
   else{count+=nodes;accepted+=leaves;height=max(height,deep);}
 }
 printf("[PASS] descending visits %lld leaves %lld depth %lld\n",count,accepted,height);
}
