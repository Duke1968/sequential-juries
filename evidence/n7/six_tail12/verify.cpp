#define ASCENDING_FRONT
#include "../six_front/verify.cpp"
// Direct rivals use the shared 2^26 half-magnitude grid.
namespace direct{
#include "../six_positions/bounds.cpp"
bool ado(A b) {
 auto [x,y,w,c,d,t]=b;
 I arr[]={y.h,S,w.h,c.h,d.h};
 I old=up(x.h,4)+future(x.h/2,t.l,arr,5);
 R a(min(x.l,w.l),min(x.h,w.h)),z(max(x.l,w.l),max(x.h,w.h));
 A ADO{a,z,y,1,d,c},DADO{d,z,y,1,a,c},src{x,y,1,w,c,d};
 I f=lower(ADO,t,4);
 if(f>old)return true;
 old-=correction(half(x),1,0,&src[1],t,false);
 return f>old||lower(ADO,t)>old||lower(DADO,t)>old||lower({d,a,y,1,z,c},t)>old;
}
}
bool fast(Box b){
 direct::A v;
 for(int i=0;i<6;i++)v[i]=direct::R(4*b[i].l,4*b[i].h);
 return direct::ado(v);
}
// Lower bound H(sign * b d), in units of d. See reversal.md.
// Near singular endpoints zero is always safe for H.
R harm(R b,R a,R t,int sign){
 if(a.l<=S/256||b.h>=S-S/256||(b.h>=a.l&&sign>0))return 0;
 R v=sign*b,k=bias(b,1,t,sign),m=1-t*sq(v);
 R Z=(1+sq(a))*(1+m)+2*a*m-(1+a)*v*(1+m-t*a)-2*sq(v);
 R H=m*m*Z/(4*a*D(v,1,t)*D(v,a,t));
 if(k.h<=a.l)return plus(H);
 if(k.h>=S)return 0;
 bool clipped=k.l>=a.h;
 a=cap(a,right(k));
 R z=(a-v)*(a+v);
 R U=4*(1-a)*(1+v)-z-2*t*v*(sq(a-v)+2*v*(1-a*v))-sq(t*v)*z;
 R A=(a-v)*U/(4*a*D(v,a,t)*(1-a));
 return plus(clipped?A:hull(A,H));
}
// Only the lower endpoint is used. m is the vote margin of the favorite.
R corr(R b,R a,R t,int m){
 if(b.l>=S)return 0;
 b.h=min(b.h,S);
 if(m<0)return harm(b,a,t,1);
 if(m==0){
   if(b.l>=a.h)return 0;
   if(a.l==0)return -1;
   b=cap(b,right(a));a=big(a,left(b));
   R pos=harm(b,a,t,1),neg=harm(b,a,t,-1);
   R T=pos+neg-1+sq(b)/a;
   return b.h>=a.l?cap(T,0):T;
 }
 if(a.l<=S/256||b.h>=S-S/256)return 0;
 R g=harm(cap(b,right(a)),big(a,left(b)),t,-1);
 if(b.h<a.l)return g;
 R k=bias(b,1,t,-1);
 R h=(sq(1-b)+prob(b,1,t,-1)*sq(plus(a-k))/a)/(1-left(a));
 return b.l>=a.h?h:cap(h,g);
}
R slopeK(R v,R h,R t){
 return (1-t*K(v,h,t)*(h-2*v))/D(v,h,t);
}
R slopeP(R v,R h,R t){return (2+t*(sq(h)-3*sq(v)))/(4*h);}
// Four-ballot unanimity loss. 10 disables this comparison (lift < 1).
R cost(R x,R y,R w,R d,R t){
 R v=d/2,a=bias(v,x,t,1),b=bias(a,y,t,1),q=bias(b,1,t,1);
 if(w.h<=q.l)return 0;
 if(!d.l||w.h-q.l>=d.l)return 10;
 R p=prob(v,x,t,1)*prob(a,y,t,1)*prob(b,1,t,1);
 return 4*p*sq(plus(w-q)/d);
}
R F(R b,R a){
 if(b.l>=S)return 0;
 b.h=min(b.h,S);
 return cap(1,b*(4*sq(1-b)+plus(sq(a)-sq(b))));
}
R scale(R r,R d){
 if(d.l==0)return {0,S};
 return cap(r/d,1);
}
// Independent bounds from T as a moment difference.
R tfast(R b,R a,R t){
 if(b.l>=a.h)return 0;
 b.h=min(b.h,a.h);a.l=max(a.l,b.l);
 R x=1;
 if(a.h<S)x=cap(x,plus(sq(a)-sq(b))/(4*(1-a)));
 R base=0-x;
 if(a.l>S/256&&a.l<S-S/256){
   R v=left(b),m=1-right(t)*sq(v);
   R H=sq(v)+(1-sq(v))*m/4;
   R G=H/right(a)+(1+left(a))*(1-right(t)*sq(right(b)))/4-1;
   for(int i:{1,-1}){
      R k=bias(b,1,t,i),P=prob(b,1,t,i);
      if(k.h<=a.l)continue;
      R cap1=P*(1-left(a))/(4*left(a));
      if(i<0&&a.l<S/2){
         cap1=P*sq(plus(k-left(a)))/(left(a)*(1-left(a)));
      }else if(a.l<S)cap1=cap(cap1,P*sq(plus(k-left(a)))/(left(a)*(1-left(a))));
      G=G-cap1;
   }
   base=big(base,G);
 }
 return b.h>=a.l?cap(0,base):base;
}
R ms(R t){return (12-4*t+sq(t))/16;}
// Lower bound from the tangent at x/2.
R coef(R x,R y,R w,R t){
 R v=x/2,U=bias(v,y,t,1),q=bias(U,1,t,1);
 R h=plus(q-w),p=prob(U,1,t,1);
 R g=p*sq(h),gp=slopeP(U,1,t)*sq(h)+2*p*h*slopeK(U,1,t);
 R Y=sq(right(y))*right(t),a=ms(right(t))*ms(Y)/2;
 R u=slopeP(v,y,t)*g+prob(v,y,t,1)*slopeK(v,y,t)*gp;
 return a-u/(2*x);
}
// Loss against the hypothetical active w. 10 again disables this test.
R loss(R x,R y,R w,R d,R t){
 if(!d.l)return 10;
 R v=d/2,k=0;
 for(int i:{1,-1}){
   R f=bias(v,x,t,i);
   for(int j:{1,-1}){
      R U=bias(f,y,t,j),q=bias(U,1,t,1);
      R m=prob(v,x,t,i)*prob(f,y,t,j)*prob(U,1,t,1);
      R z=i+j==2?q-w:plus(q-w);
      if(z.h>=d.l||z.l<=-d.l)return 10;
      k=k+m*sq(z/d);
   }
 }
 return 4*k;
}

I reasons[5]={};
bool reduce(Box&b){
 auto [x,y,w,c,d,t]=b;
 b[4].l=max(c.l,d.l);
 for(int i:{0,2})b[i].l=max(b[i].l,b[4].l);
 b[1].l=max(b[1].l,max(x.l,w.l));
 for(int i:{0,2})b[i].h=min(y.h,b[i].h);
 b[4].h=min(d.h,min(b[0].h,b[2].h));
 b[3].h=min(c.h,b[4].h);
 for(R v:b)if(v.l>v.h)return false;
 return true;
}
bool test(Box b){
 auto [x,y,w,c,d,t]=b;
 R U=bias(x/2,y,t,1),V=bias(x/2,y,t,-1),P=prob(x/2,y,t,1);
 R l=bias(V,1,t,1),h=bias(V,1,t,-1);
 // Minimum live tied magnitude after four, rounded down.
 R knot=w.h<=l.l?bias(h,w,t,-1):bias(l,w,t,-1);
 if(c.h<=knot.l){reasons[0]++;return true;}
 c.l=max(c.l,knot.l);d.l=max(d.l,c.l);
 R a=scale(c,d),T=t*sq(d),reversal=0,extra=0;
 for(int i:{1,-1}){
    R v=i>0?U:V;
    for(int j:{1,-1}){
       R u=bias(v,1,t,j);
       R mass=(i>0?P:1-P)*prob(v,1,t,j);
       if(u.l>=w.h)continue;
       for(int k:{1,-1}){
          int m=1+k*(1+j*(1+i));if(m==4)continue;
          if(k>0&&d.h<=w.l/2)continue;
          R r=bias(cap(u,w),w,t,k);
          if(r.l>=d.h)continue;
          // Scale the last two abilities by d, clipping inputs at d.
          R q=prob(u,w,t,k),b=scale(r,d);
          R D0=corr(b,a,T,m);
          if(m==0)D0=big(D0,tfast(b,a,T));
          reversal=reversal+mass*q*D0;
          R E=sq(D(k*cap(u,w),w,t))/4;
          extra=extra+mass*E*F(b,a);
       }
    }
 }
 if(reversal.l>0){reasons[1]++;return true;}
 if(x.l>=S/4){
    R L=coef(x,y,w,t);
    if(L.l>extra.h&&L.l>(extra+cost(x,y,w,d,t)).h){reasons[2]++;return true;}
 }
 R full=ms(right(t))*ms(right(t)*sq(right(y)))*ms(right(t)*sq(right(x)));
 if(full.l>extra.h&&full.l>(extra+loss(x,y,w,d,t)).h){reasons[4]++;return true;}
 if(fast(b)){reasons[3]++;return true;}
 return false;
}
I total=0,maxdepth=0;
#ifndef TAIL12_INCREASING_FOURTH
void visit(Box b,int dep=0){
 if(!reduce(b))return;
 if(++total>90000000||dep>74){printf("[FAIL] calls%lld D%d",total,dep);for(auto v:b)printf(" %.7f:%.7f",double(v.l)/S,double(v.h)/S);puts("");exit(1);}
 maxdepth=max<I>(maxdepth,dep);
 if(test(b))return;
 int W[]={3,4,6,3,4,1},k=0;
 for(int i=1;i<6;i++)if(W[i]*(b[i].h-b[i].l)>W[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 Box c=b;c[k].h=b[k].l=mid;
 visit(c,dep+1);visit(b,dep+1);
}
int main(){
 R u(0,S),y(2*S/3,S),w(S/2,S);
 for(int j=0;j<4;j++){
    visit({u,y,w,u,R(j*S/4,(j+1)*S/4),u});
    printf("[PASS] chart%d cumulative%lld depth%lld stats",j,total,maxdepth);
    for(auto v:reasons)printf(" %lld",v);puts("");fflush(stdout);
 }
}
#endif
