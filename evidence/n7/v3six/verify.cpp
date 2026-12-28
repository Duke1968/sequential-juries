

#define U7XY_PROBE
#include "../u7xy/verify.cpp"
namespace direct6{
using namespace ex;

bool test(Arr p){
 auto[x,y,z,t,H,w,e]=p;
 A a{x,y,z,1,H,w};
 Ind id=y.h<=H.h?Ind{1,4,2,3,5,0}:Ind{4,1,2,3,5,0};
 if((w.l>=S/64||w.h<=S/32) && centeredTest(a,t,id))return true;
 return false;
}
}
namespace promoted{
#define N7_FIRST_D_BELOW_HELPERS_ONLY
#include "../first_d_below/verify.cpp"

R curv(R c){return c/2-rational(1,16);}


R deriv(R v,R H,R t,R c){
 R slope=v*curv(c);
 for(int j:{1,-1})for(int n:{1,-1}){
    R u=bias(v,H,t,j),k=bias(u,1,t,-n);
    if(k.l>=c.h)continue;
    R a=signedval(u,n);
    R ep=plus(2*c-1+a-c*t*a*(1+a)),ek=1-c*t*(1+2*a);
    R kp=0-cut(kv(u,1,t,-n),0,S);
    R val=k*sq(ep)/(4*c),der=(kp*sq(ep)+2*k*ep*ek)/(4*c);
    slope=slope+signedval(pv(v,H,t)*val,j)+signedval(prob(v,H,t,j)*der*kv(v,H,t,j),j*n);
 }
 return plus(slope);
}
R slope(R v,R h,R t){
 R V=sq(v),T=t*V,h2=t*sq(h),r=cap((h2-T)/(1-T),1),D=4-r*T;
 return 1+(1-T)*(r*(r-T)/sq(D)-(1+r)/D);
}
bool test(Box b){
 R X=b[0],y=b[1],c=b[2],d=b[3],t=b[4],H=b[5],beta=d/c;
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
        if(penalty.h>0 && ((0-neg)*B1-2*m4*dk).h>0){
            if(!d.l)return false;
            total+=(penalty/d).h;
        }
        continue;
      }
      if(kn.h>c.l && i*j*n<0)dk=R(min<I>(0,dk.l),max<I>(0,dk.h));
      R a=cap(k,c),an=cap(kn,c);
      for(int l:{1,-1}){
        if(is==1&&l!=(i<0?-1:j))continue;
        R r=unit(bias(a,c,t,l)/c);
        if(r.l>=beta.h)continue;
        R s=unit(bias(an,c,t,l)/c);
        R J=prob(a,c,t,l);
        R gam=signedval(dk,l)*ks(a,an,c,t,l);
        R f=neg*J-m41*signedval(dk,l)*ps(a,an,c,t);
        R zz=fraction(r,beta);
        I top=0;
        int loops=1+int((zz.h-zz.l)*(l==-1?8:4)/S);
        for(int jz=0;jz<loops;++jz){
        R z(zz.l+(zz.h-zz.l)*jz/loops,zz.l+(zz.h-zz.l)*(jz+1)/loops);
        R w=fraction(s,beta*X),w1=fraction(plus(z+gam*(1-X)),X);
        if(w1.l>w.h||w1.h<w.l)continue;
        w=cut(w,w1.l,w1.h);
        R div=l==1?J/lower(beta,r.l):z*sq(D(0-a,c,t)/2);
        R m=m4*div/c;
        R val=m*(1-z*w+gam*(2-z-w))+f*X*sq(1-w);
        if(X.h<S)val=cap(val,m*sq(1-z)/(1-X));
        R Q=prob(w,1,t6*sq(X),is);
        R L=signedval((t6*w*(1+X+gam*(z+X*w))-(w+gam)*(2+t6*(1-sq(z))))/4,is);
        bool copy=is==1&&s.h>=(X*beta).l;
        if(copy)L=plus(L);
        R h6=bias(z,1,t6,is);
        R rate=2*(1-t6)/sq(2+t6/4)-rational(11,16)*big(gam,0-gam);
        R sv=X*w;
        R ss=signedval(sv,is);
        R exact=2*(1-t6*sq(sv))/(D(ss,1,t6)*D(ss,X,t6))
                    -signedval(gam,is)*ks(z,sv,1,t6,is);
        rate=big(rate,exact);
        if(copy)rate=cap(rate,0-gam);
        R m1=plus(m-(1-X)*f);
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
 
 R primary=(1+X)*slope(V,y,t)*(slope(0,H,t)-curv(c)/2)/4;
 if(total<primary.l)return true;
 R v=bias(V,y,t,1),p=prob(Y,y,t,1),K2=ks(V,Y,y,t,1);
 if(d.h==0)return false;
 R slope=deriv(v,H,t,c);
 R bonus=cap((1+X)/(8*y),p*K2/(2*right(d)))*slope;
 if(total<(primary+bonus).l)return true;
 if(d.l<=0)return false;
 R tau=plus((1+X)/(8*y)-p*K2/(2*d));
 R extra=tau*deriv(bias(V,y,t,-1),H,t,c);
 return total<(primary+bonus+extra).l;
}
I count=0,height=0,direct=0,exchanged=0;
void visit(Box b,int level=0) {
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
 if(test(b)){++exchanged;return;}
 auto conv=[](R a){return ::R(4*a.l,4*a.h);};
 if(level>7&&direct6::test({conv(X*d),conv(y),conv(H),conv(t),conv(c),conv(d),0})){
    ++direct;return;
 }
 int wt[]={2,6,6,4,2,6},k=0;
 for(int i=1;i<6;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].h+b[k].l)/2;check(mid>b[k].l);
 Box r=b;b[k].l=r[k].h=mid;
 visit(r,level+1);visit(b,level+1);
}
void slab(int i){
 R hi(S/2,S),u(0,S);
 count=height=direct=exchanged=0;
 visit({u,hi,hi,R(i*S/16,(i+1)*S/16),u,R(8*S/13,S)});
 printf("[PASS] slab%d visits%lld exchange%lld direct%lld depth%lld\n",i,count,exchanged,direct,height);
 fflush(stdout);
}
}
#ifndef V3SIX_PROBE
int main(){for(int i=0;i<4;i++)promoted::slab(i);}
#endif
