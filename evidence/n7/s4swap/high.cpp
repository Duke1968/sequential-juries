#define N7_TWOHIGH_PROBE
#include "../seven_twohigh/verify.cpp"
// Swap voters two and four. All tail terms use units 2(rho-1/2)/M.
struct Rotate:Exchange{
 I value(Cube Z){
  auto [x,y,w,b,c,a,T]=Z;
  Dlt=plus(y-w);t=T;high=false;tail[2]=b;tail[3]=c;tail[4]=a;
  R z=x/2,Y=sq(y),W=sq(w),K=sq(z),L=1-t*K;
  R v=bias(z,y,t,1),m=bias(z,y,t,-1);
  R p=prob(z,y,t,1),pn=prob(z,w,t,1);
  R dp=z*(2-t*(K+y*w))/(4*y*w);
  R vmax=sq(right(v));
  R uph=(12+t*(7*vmax-3))/16;
  R lowh=(12-t*(4-t))/16;
  R B=4*sq(L)*L/((4*L-sq(t)*K*(Y-K))*(4*L-sq(t)*K*(W-K)));
  // Through vote four: cancel y/w + w/y = 2 + (y-w)^2/(yw).
  R U=1-(16+9*sq(x)+12*sq(Dlt))/(64*y*w)-R(9)/16;
  U=U+(R(3)/16-uph*B)*(1+w/y)-plus(uph-lowh)*dp*(sq(v)-sq(m))/y;
  auto remainder=[&](R r){
     R s=sq(r);
     return t*s*(1-s)*(4-t*(1+3*s))/(4*(sq(2-t*s)-sq(t)*s));
  };
  U=U+(p*remainder(v)+(1-p)*remainder(m))/(y*w);
  I total=(U/2).l;
  for(int i:{1,-1}){
   R r=i==1?v:m, rn=bias(z,w,t,i);
   R dr=-2*L/(D(i*z,y,t)*D(i*z,w,t));
   R P=i==1?p:1-p, N=i==1?pn:1-pn;
   for(int j:{1,-1}){
     int margin=-j*(i+1);
     R u=bias(r,1,t,j),un=bias(rn,1,t,j);
     R q=prob(r,1,t,j),qn=prob(rn,1,t,j);
     R du=j*dr*(1-t*mean(u,un)*(1-j*(r+rn)))/mean(D(j*r,1,t),D(j*rn,1,t));
     R dq=j*dr*(2+t*(1-sq(r)-r*rn-sq(rn)))/4;
     R dQ=meet(q*i*dp+N*dq,qn*i*dp+P*dq);
     R M=P*q,Mn=N*qn;
     R k=bias(u,w,t,-1),kn=bias(un,y,t,-1);
     if(min(k.l,kn.l)>=max(b.h,c.h))continue;
     // Only a dissent at vote four can leave positive future gain.
     R f=prob(u,w,t,-1),fn=prob(un,y,t,-1);
     R df=(mean(u*(2-t*sq(u)),un*(2-t*sq(un)))/(w*y)-t*mean(u,un)
          -(t*mean(w,y)+(2-t*(sq(u)+u*un+sq(un)))*mean(w,y)/(w*y))*du)/4;
     R dM=meet(M*df+dQ*fn,Mn*df+dQ*f);
     R dk=(1+t*mean(k,kn)*mean(u,un)-(1-t*mean(k,kn)*(mean(w,y)+(u+un)))*du)/mean(D(0-u,w,t),D(0-un,y,t));
     if(Dlt.l>0){dk=meet(dk,(kn-k)/Dlt);dM=meet(dM,(Mn*fn-M*f)/Dlt);}
     R ja=M*sq(D(0-u,w,t))/(4*w),jb=Mn*sq(D(0-un,y,t))/(4*y);
     I term=go({k,kn,dk},{M*f,Mn*fn,dM},2,margin,ja,jb);
     if(b.l>=S/128&&c.l>=S/128){
        Val g=suffix(hull(k,kn),margin,2);
        term=max(term,(dM*g.y+mean(M*f,Mn*fn)*dk*g.s).l);
     }
     total+=term;
   }
  }
  return total;
 }
};
void next7(Cube b,int seq,int dep=0){
 auto &[x,y,w,e,f,a,t]=b;
 R &c=seq?f:e,&d=seq?e:f;
 y.l=max(y.l,w.l);w.h=min(w.h,y.h);
 a.h=min(a.h,min(c.h,d.h));d.l=max(d.l,a.l);
 c.l=max(c.l,d.l);d.h=min(d.h,c.h);x.l=max(x.l,d.l);d.h=min(x.h,d.h);
 for(auto z:b)if(z.l>z.h)return;
 if(++visits>12000000||dep>=63){
   printf("[FAIL] visits%lld depth%d",visits,dep);for(auto z:b)printf(" %.6g:%.6g",double(z.l)/S,double(z.h)/S);puts("");exit(1);
 }
 if(Rotate{}.value(b)>0){maxdepth=max<I>(maxdepth,dep);return;}
 int weights[]={3,6,8,4,3,2,1};int best=0;
 for(int i=1;i<7;i++) if(weights[i]*(b[i].h-b[i].l)>weights[best]*(b[best].h-b[best].l))best=i;
 I mid=(b[best].h+b[best].l)/2;check(mid>b[best].l);
 Cube g=b;
 b[best].h=g[best].l=mid;
 next7(b,seq,dep+1);next7(g,seq,dep+1);
}

#ifndef YW_PROBE
int main(){
 for(int j=27;j<32;j++)for(int seq:{0,1}){
   visits=maxdepth=0;
   R x(0,S/2),w(j*S/32,(j+1)*S/32),y(j*S/32,S),t(0,S);
   next7({x,y,w,x,x,x,t},seq);
   printf("[PASS] second-fourth panel%d suffix%d visits%lld depth%lld\n",j,seq,visits,maxdepth);
   fflush(stdout);
 }
}
#endif
