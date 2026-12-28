#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main former_main
#include "../first_d_below/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
bool convex(Box b){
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
 return (lower+rational(5,64)).l>=0;
}

bool exchange(Box b){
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
      const bool extra=(n4<0&&j>0);
      if(extra&&i>0)continue;
      int is=i*n4;
      R u=bias(v,1,t,j),u1=bias(v1,1,t,j);
      R k=bias(u,C,t,-n4);
      if(k.l>=c.h)continue;
      R kn=bias(u1,C,t,-n4);
      R du=signedval(dv,j*n4)*ks(v,v1,1,t,j);
      R dk=(0-du)*cut(ks(u,u1,C,t,-n4),0,S/2);

      // For i*j*n4 positive the new bias is smaller, hence active whenever the old one is.
      if(kn.h>c.l && i*j*n4<0)dk=R(min<I>(0,dk.l),max<I>(0,dk.h));
      k.h=min(k.h,c.h);
      R a=unit(k/c),an=unit(cap(kn,c)/c);
      R p3=prob(v,1,t,j),p31=prob(v1,1,t,j);
      R p=p2*p3,p1=p21*p31;
      R dp=dp2*p3+p21*signedval(dv,j)*ps(v,v1,1,t);
      R B=2+t*(sq(C)-sq(u)-u*u1-sq(u1));
      R h=sq(D(signedval(u,-n4),C,t)/2),W=k*h;
      R W1=(C+signedval(u1,-n4))*D(signedval(u1,-n4),C,t)/4;
      R neg=(p1*du*B/4-dp*W);
      if(extra){
         R gap=1-a;
         R scaled=cap(rational(1,5),beta.l?gap/beta:1);
         total+=plus(neg*gap*scaled).h;
      }
      for(int l:{1,-1}){
        if(is==1&&l!=(extra?-1:j))continue;
        R r=bias(a,1,T,l);
        if(r.l>=beta.h)continue;
        R s=bias(an,1,T,l);
        R J=prob(a,1,T,l);
        R gam=signedval(dk,l)*ks(a,an,1,T,l);
        R f=neg*J-p1*W1*signedval(dk,l)*ps(a,an,1,T)/c;
        R zz=fraction(r,beta);
        if(extra){
          I lim=(rational(1,5)/D(0-a,1,T)).h;
          if(zz.l>lim)continue;
          zz.h=min(zz.h,lim);
        }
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
            R rate=2*(1-t6)/sq(2+t6/4)-rational(13,16)*big(gam,0-gam);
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
 }
 R primary=(1+X)*(3-t*sq(y))*(3-t-2*rational(5,64))/64;
 if(total<primary.l)return true;
 R v=bias(V,y,t,1),p=prob(Y,y,t,1),K2=ks(V,Y,y,t,1);
 if(v.l<15*S/64)return false;
 auto derivative=[&](R v){
 R slope=v*rational(5,64);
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
 return plus(slope);};
 R slope=derivative(v);
 R bonus=cap((1+X)/(8*y),p*K2/(2*right(d)))*plus(slope);
 if(total<(primary+bonus).l)return true;
 if(d.l<=0)return false;
 R tau=plus((1+X)/(8*y)-p*K2/(2*d));
 R extra=tau*derivative(bias(V,y,t,-1));
 return total<(primary+bonus+extra).l;

}
void cert(Box b,bool curv,int depth=0){
 ++nodes;
 if(curv){b[1].h=min(b[1].h,(1/sq(b[2])).h);if(b[1].h<b[1].l)return;}else{
    b[4].h=min(b[4].h,(1/sq(b[5])).h);
    if(b[4].h<b[4].l)return;
    b[1].l=max(b[1].l,max((b[0]*b[3]*b[2]).l,(b[3]*b[2]/2).l));
    if(b[1].l>b[1].h)return;
 }
 if(curv?convex(b):exchange(b)){
   ++leaves;deep=max<I>(deep,depth);return;
 }
 if(depth>=104||nodes>25000000){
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
 if(j>=4){cert(b,curv,depth+1);cert(r,curv,depth+1);}else{cert(r,curv,depth+1);cert(b,curv,depth+1);}
}
int main(int argc,char** argv){
 int only=-1,sub=-1;
 if(argc!=1){
    if(argc!=2||argv[1][0]<'0'||argv[1][0]>'6')return 2;
    only=argv[1][0]-'0';
    if(argv[1][1]){
       if(only!=4||argv[1][1]<'a'||argv[1][1]>'d'||argv[1][2])return 2;
       sub=argv[1][1]-'a';
    }
 }
 int cuts[]={12,24,28,29,30,31,32};
 for(int part=0;part<=6;part++){
    if(only!=-1&&only!=part)continue;
   for(int row=0;row<(part==4?4:1);row++){
    if(sub!=-1&&row!=sub)continue;
    nodes=leaves=deep=0;
    if(part==0){
        cert({R(0,3*S/4),R(0,up(64*S,169)),R(13*S/8,7*S/4),R(3*S/8,S),0,0},true);
    }else{
        R c(cuts[part-1]*S/32,cuts[part]*S/32);
        if(part==4)c=R((116+row)*S/128,(117+row)*S/128);
        cert({R(0,S),R(15*S/32,S),c,R(0,S),R(0,up(64*S,169)),R(13*S/8,7*S/4)},false);
    }
    std::printf("[PASS] first-sixth part %d%c, %lld boxes depth %lld\n",part,part==4?'a'+row:' ',leaves,deep);std::fflush(stdout);
   }
 }
 return 0;
}
