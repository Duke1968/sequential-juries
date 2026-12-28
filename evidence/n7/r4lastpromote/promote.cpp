// Exchange c with the first voter x, using normalized order x,y,H,1,b,c,a.
#define N7_BCA_HELPERS_ONLY
#include "../first_b_close/bca.cpp"
#undef N7_BCA_HELPERS_ONLY

I margin(Box Bx){
 R X=Bx[0],y=Bx[1],beta=Bx[2],c=Bx[3],t=Bx[4],H=Bx[5],C=1;
 R b=R(max(S/8,(beta*c).l),(beta*c).h);
 R x=R(max(b.l,(X*c).l),(X*c).h);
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
      if(k.l>=c.h)continue;
      if(j==1){if(k.l>b.h)return 1;k.h=min(k.h,b.h);}
      R kn=bias(u1,C,t,e);
      R du=signedval(dv,j)*cut(ks(v,v1,H,t,j),0,S);
      R dk=signedval(du,e)*cut(ks(u,u1,C,t,e),0,S);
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
      R h=sq(D(signedval(u,e),C,t)/2),W=prob(u,C,t,-1);
      R W1=prob(u1,C,t,-1);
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
        R m=p*W*J/c;
        R ko=cap(k/c,beta);
        R zz=bias(ko,beta,t6,l);
        if(l>0)zz=big(zz,k/c);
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
 // The moment factors decrease on [0,1] in t times ability squared.
 R A=right(t*sq(y)),B=right(t*sq(H));
 if(((1+X)*(3-A+sq(A)/4)*(3-B+sq(B)/4)/64).l>total+cost5)return 1;
 R ty=t*sq(y),th=t*sq(H);
 R d=c; c=b;
 R primary=(1+X)*(3-ty+sq(ty)/4)*(3-th+sq(th)/4-rational(1,2))/64;
 if(total<primary.l)return 1;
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
   R kp=0-cut(ks(a,a,C,t,-1),0,S);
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

void visit(Box b,int depth=0){
 R &X=b[0],&y=b[1],&beta=b[2],&c=b[3],&t=b[4],&H=b[5];
 y.h=min(y.h,H.h);H.l=max(H.l,y.l);
 X.l=max(X.l,beta.l);beta.h=min(beta.h,X.h);
 for(auto a:b)if(a.l>a.h)return;
 R r=bias(bias(bias(X*c/2,y,t,-1),H,t,1),1,t,-1);
 if(r.l>=(beta*c).h)return;
 beta.l=max(beta.l,(left(r)/right(c)).l);
 c.l=max(c.l,(left(r)/right(beta)).l);
 if(depth>60||++nodes>50000000){
    printf("[FAIL] first-sixth visits %lld depth %d\n",nodes,depth);
    for(auto a:b)printf(" %.7g..%.7g",double(a.l)/S,double(a.h)/S);puts("");std::exit(1);
 }
 if(margin(b)>0){
    ++leaves;deep=max<I>(deep,depth);return;
 }
 int weights[]={2,3,3,7,1,3};
 if(c.l<S/4){weights[0]=2;weights[1]=4;weights[2]=3;weights[3]=10;weights[4]=2;weights[5]=6;}
 I span=0;int j=0;
 for(int i=0;i<6;i++)if(weights[i]*(b[i].h-b[i].l)>span){
    span=weights[i]*(b[i].h-b[i].l);j=i;
 }
 I mid=(b[j].l+b[j].h)/2;check(mid>b[j].l);
 Box v=b;b[j].h=v[j].l=mid;
 visit(b,depth+1);visit(v,depth+1);
}

int main(int argc,char**argv){
 int first=4,last=15;
 if(argc==2){
   char* end;
   long s=strtol(argv[1],&end,10);
   if(end==argv[1]||*end||s<4||s>15)return 2;
   first=last=s;
 }else if(argc!=1)return 2;
 for(int j=first;j<=last;j++){
    R c(j*S/32,(j+1)*S/32),y(S/2,S),H(8*S/13,S),t(0,S);
    nodes=leaves=deep=0;
    // The low-t, low-H panel is split into id 0 and id 5 at beta=.90.
    for(int id=0;id<6;id++){
     int bl=id==0?90:id>=3?83:85;
     R Y=y,h=H,T=t,B(S*bl/100,S);
     switch(id){
     case 5: B=R(88*S/100,up(90*S,100)); h.h=3*S/4; T.h=S/4;break;
     case 0: h.h=3*S/4; T.h=S/4;break;
     case 1: h.l=3*S/4; T.h=S/4; break;
     case 2: T=R(S/4,S/2);break;
     case 3: T.l=S/2;break;
     case 4: T.h=S/2; h.l=S*9/10; Y.l=S*4/5; B.h=up(85*S,100);break;
     }
     visit({R(B.l,S),Y,B,c,T,h});
    }
    printf("[PASS] last promotion slab %d visits %lld leaves %lld depth %lld\n",j,nodes,leaves,deep);
    fflush(stdout);
 }
 return 0;
}
