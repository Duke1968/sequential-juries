#define V3SIX_PROBE
#include "../v3six/verify.cpp"
namespace promoted {
// The derivative of the additional even convex residual contributes
// at least 2v * 9 t v^2/32. Reuse the unmodified fifth-gain tangent.
R qderiv(R v,R H,R t,R c){
 return deriv(v,H,t,c)+9*t*v*sq(v)/16;
}
R qslope(R v,R h,R t){
 R B=right(t*sq(h));
 return big(slope(v,h,t),(3-B+sq(B)/4)/4 + 9*t*sq(v)/32);
}
// Contributions per d(d-x) in 4(rho - 1/2)/M units.
bool promote(Box b){
 R X=b[0],y=b[1],c=b[2],d=b[3],t=b[4],H=b[5];
 R x=X*d,t6=t*sq(d),Y=d/2,V=x/2;
 I total=0;
 for(int i:{1,-1}){
    R v=bias(V,y,t,i),v1=bias(Y,y,t,i);
    R dv=signedval(ks(V,Y,y,t,i),i)/2;
    R p2=prob(V,y,t,i),p21=prob(Y,y,t,i);
    R dp2=signedval(ps(V,Y,y,t),i)/2;
    for(int j:{1,-1})for(int n:{1,-1}){
      int is=i*n;
      R u=bias(v,H,t,j),u1=bias(v1,H,t,j);
      R k=bias(u,1,t,-n);
      if(k.l>=c.h)continue;
      R kn=bias(u1,1,t,-n);
      R du=signedval(dv,j)*ks(v,v1,H,t,j);
      R dk=signedval(du,-n)*cut(ks(u,u1,1,t,-n),0,S);
      R p3=prob(v,H,t,j),p31=prob(v1,H,t,j);
      R p=p2*p3,p1=p21*p31;
      R dp=dp2*p3+p21*signedval(dv,j)*ps(v,v1,H,t);
      R W=prob(u,1,t,-n),W1=prob(u1,1,t,-n);
      R m4=p*W,m41=p1*W1;
      R neg=signedval(p1*du*ps(u,u1,1,t),n)-dp*W;
      if(i==1&&j==1&&n==-1){
        R B=plus(c-k),B1=plus(c-kn);
        R penalty=(0-neg)*sq(B1)/c-m4*(B+B1)*dk/c;
        penalty=cap(penalty,(0-neg)*sq(B)/c-m41*(B+B1)*dk/c);
        // Preserve a signed unanimous correction when both endpoints are active.
        if(kn.h<c.l || (penalty.h>0 && ((0-neg)*B1-2*m4*dk).h>0)){
            if(!d.l)return false;
            total+=(penalty/d).h;
        }
        continue;
      }
      if(kn.h>c.l && i*j*n<0)dk=R(min<I>(0,dk.l),max<I>(0,dk.h));
      R a=cap(k,c),an=cap(kn,c);
      for(int l:{1,-1}){
        if(is==1&&l!=(i<0?-1:j))continue;
        R r=bias(a,c,t,l);
        if(r.l>=d.h)continue;
        R s=bias(an,c,t,l);
        R J=prob(a,c,t,l);
        R gam=signedval(dk,l)*ks(a,an,c,t,l);
        R f=neg*J-m41*signedval(dk,l)*ps(a,an,c,t);
        R zz=fraction(r,d);
        I top=0;
        int loops=1+int((zz.h-zz.l)*(l==-1?12:5)/S);
        for(int jz=0;jz<loops;++jz){
        R z(zz.l+(zz.h-zz.l)*jz/loops,zz.l+(zz.h-zz.l)*(jz+1)/loops);
        R w=fraction(s,x),w1=fraction(plus(z+gam*(1-X)),X);
        if(w1.l>w.h||w1.h<w.l)continue;
        w=cut(w,w1.l,w1.h);
        // Work in strongest-voter units until the sixth threshold.
        R m=m4*J/d;
        if(l==-1){R m2=z*sq(D(0-a,c,t)/2)*m4/c; m=cut(m,m2.l,m2.h);}
        R val=m*(1-z*w+gam*(2-z-w))+f*X*sq(1-w);
        if(X.h<S)val=cap(val,m*sq(1-z)/(1-X));
        R Q=prob(w,1,t6*sq(X),is);
        R L=signedval((t6*w*(1+X+gam*(z+X*w))-(w+gam)*(2+t6*(1-sq(z))))/4,is);
        bool copy=is==1&&s.h>=x.l;
        if(copy)L=plus(L);
        R h6=bias(z,1,t6,is);
        R rate=2*(1-t6)/sq(2+t6/4)-rational(11,16)*big(gam,0-gam);
        R sv=X*w;
        R ss=signedval(sv,is);
        R exact=2*(1-t6*sq(sv))/(D(ss,1,t6)*D(ss,X,t6))
                    -signedval(gam,is)*ks(z,sv,1,t6,is);
        rate=big(rate,exact);
        if(copy)rate=cap(rate,0-gam);
        R m1=plus(m-(1-X)*f);R fresh=m41*prob(an,c,t,l)/d;m1=cut(m1,fresh.l,fresh.h);
        R end=plus(m*L+f*Q)*sq(1-h6);
        if(rate.l>=0){
            R reduce=m1*Q*rate*2*(1-h6);
            end=plus(end-reduce);
        }else end=end+2*m1*Q*(1-h6)*plus(0-rate);
        if(X.h<S)end=cap(end,m*prob(z,1,t6,is)*sq(1-h6)/(1-X));
        top=max(top,val.h+end.h);
        }
        total+=top;
      }
    }
 }
 
 R primary=(1+X)*qslope(V,y,t)*(qslope(0,H,t)-curv(c)/2)/4;

 if(total<primary.l)return true;
 R v=bias(V,y,t,1),p=prob(Y,y,t,1),K2=ks(V,Y,y,t,1);
 if(d.h==0)return false;
 R slope=qderiv(v,H,t,c);
 R bonus=cap((1+X)/(8*y),p*K2/(2*right(d)))*slope;
 if(total<(primary+bonus).l)return true;
 if(d.l<=0)return false;
 R tau=plus((1+X)/(8*y)-p*K2/(2*d));
 R extra=tau*qderiv(bias(V,y,t,-1),H,t,c);
 return total<(primary+bonus+extra).l;
}

void downVisit(Box b,int level=0) {
 auto &[X,y,c,d,t,H]=b;
 y.h=min(y.h,H.h);H.l=max(y.l,H.l);
 H.l=max(H.l,c.l);c.h=min(c.h,H.h);
 for(auto a:b)if(a.l>a.h)return;
 if(++count>20000000||level>=72){
    printf("[FAIL] %lld depth %d",count,level);
    for(auto a:b)printf(" %.7f..%.7f",double(a.l)/S,double(a.h)/S);
    puts("");exit(1);
 }
 height=max<I>(height,level);
 if(promote(b)){++exchanged;return;}
 auto conv=[](R a){return ::R(4*a.l,4*a.h);};
 if(level>7&&direct6::test({conv(X*d),conv(y),conv(H),conv(t),conv(c),conv(d),0})){
    ++direct;return;
 }
 int wt[]={2,4,8,5,3,4},k=0;
 for(int i=1;i<6;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].h+b[k].l)/2;check(mid>b[k].l);
 Box r=b;b[k].l=r[k].h=mid;
 downVisit(r,level+1);downVisit(b,level+1);
}
void upperSlab(int i){
 R hi(S/2,S),u(0,S);
 count=height=direct=exchanged=0;
 downVisit({u,hi,hi,R(i*S/16,(i+1)*S/16),u,R(8*S/13,S)});
 printf("[PASS] slab%d visits%lld exchange%lld direct%lld depth%lld\n",i,count,exchanged,direct,height);
 fflush(stdout);
}
}
#ifndef Q3DOWN_PROBE
int main(int argc,char**argv){
 check(argc<=2);
 int a=argc==2?std::atoi(argv[1]):4;
 check(a>=4&&a<8);
 for(int i=a;i<(argc==2?a+1:8);i++)promoted::upperSlab(i);
}
#endif
