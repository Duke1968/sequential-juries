// Exchange c with the first voter x, using normalized order x,y,H,1,b,c,a.
#define N7_BCA_HELPERS_ONLY
#include "../first_b_close/bca.cpp"
#undef N7_BCA_HELPERS_ONLY

I margin(Box Bx,bool low){
 R X=Bx[0],y=Bx[1],beta=Bx[2],c=Bx[3],t=Bx[4],H=Bx[5],C=1;
 R b=R(max(3*S/16,(beta*c).l),(beta*c).h);
 R x=low?R((X*c).l,min((X*c).h,b.h)):R(max(b.l,(X*c).l),(X*c).h);
 R t6=t*sq(c),Y=c/2,V=x/2;
 I total=0,cost5=0;
 for(int ii:{1,-1}){
    R v=bias(V,y,t,ii),v1=bias(Y,y,t,ii);
    R dv=signedval(ks(V,Y,y,t,ii),ii)/2;
    R p2=prob(V,y,t,ii),p21=prob(Y,y,t,ii);
    R dp2=signedval(ps(V,Y,y,t),ii)/2;
    for(int j:{1,-1}){
      R u=bias(v,H,t,j),u1=bias(v1,H,t,j);
      constexpr int e=-1; // After fourth confirmation the weak suffix copies.
      {
      int i=-e*ii;
      R k=bias(u,C,t,e);
      if(k.l>=c.h)continue;
      R kn=bias(u1,C,t,e);
      R du=signedval(dv,j)*ks(v,v1,H,t,j);
      R dk=signedval(du,e)*cut(ks(u,u1,C,t,e),0,S);
      bool skip=k.h>=c.l;  // k>=c makes old votes five through seven worthless.
      k.h=min(k.h,c.h);
      R a=cap(k,b),an=cap(kn,b);
      // Secant slope of min(k,b). At equality either endpoint suffices.
      R theta(0,S);
      if(k.h<=b.l&&kn.h<=b.l)theta=1;
      else if(k.l>=b.h&&kn.l>=b.h)theta=0;
      else theta=fraction(plus(b-cap(k,kn)),big(dk,0-dk)*(1-X)*c);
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
 return ((1+X)*(3-A+sq(A)/4)*(3-B+sq(B)/4)/64).l-total-cost5;
}

void visit(Box b,bool low,int depth=0){
 R &X=b[0],&y=b[1],&beta=b[2],&c=b[3],&t=b[4],&H=b[5];
 y.l=max(y.l,c.l); c.h=min(y.h,c.h);
 if(low){X.h=min(X.h,beta.h);beta.l=max(beta.l,X.l);}
 else{X.l=max(X.l,beta.l);beta.h=min(beta.h,X.h);}
 for(auto a:b)if(a.l>a.h)return;
 R r=bias(bias(bias(X*c/2,y,t,-1),H,t,1),1,t,-1);
 if(r.l>=(beta*c).h)return;
 beta.l=max(beta.l,(left(r)/right(c)).l);
 c.l=max(c.l,(left(r)/right(beta)).l);
 if(depth>60||++nodes>100000000){
    printf("[FAIL] first-sixth visits %lld depth %d\n",nodes,depth);
    std::exit(1);
 }
 if(margin(b,low)>0){
    ++leaves;deep=max<I>(deep,depth);return;
 }
 constexpr int weights[]={5,4,5,8,1,4};
 I span=0;int j=0;
 for(int i=0;i<6;i++)if(weights[i]*(b[i].h-b[i].l)>span){
    span=weights[i]*(b[i].h-b[i].l);j=i;
 }
 I mid=(b[j].l+b[j].h)/2;check(mid>b[j].l);
 Box v=b;b[j].h=v[j].l=mid;
 visit(b,low,depth+1);visit(v,low,depth+1);
}

int main(int argc,char **argv){
 int lo=0,hi=2;
 if(argc==2){
   char *end;long x=std::strtol(argv[1],&end,10);
   if(end==argv[1]||*end||x<0||x>hi)return 2;
   lo=hi=x;
 }else if(argc!=1)return 2;
 const R bands[]={R(3*S/8,S),R(17*S/20,S),R(4*S/5,up(17*S,20))};
 for(int i=lo;i<=hi;i++){
    nodes=leaves=deep=0;
    visit({R(0,S),R(3*S/16,S/2),bands[i],R(3*S/16,S/2),R(0,S),R(8*S/13,S)},i==0);
    printf("[PASS] first-sixth panel %d visits %lld leaves %lld depth %lld\n",i,nodes,leaves,deep);
    fflush(stdout);
 }
}
