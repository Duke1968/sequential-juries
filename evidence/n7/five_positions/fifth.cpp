#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=1LL<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] fifth arithmetic");std::exit(1);}}
I down(I n,I d){if(d<=0){printf("[FAIL] d=%lld n=%lld\n",d,n);std::exit(1);}return n/d-(n%d<0);}
I up(I n,I d){return -down(-n,d);}
struct R{
 I l,h;
 R(I v=0): l(v*S),h(v*S){}
 R(I a,I b):l(a),h(b){check(l<=h);}
};
R operator+(R a,R b){return R(a.l+b.l,a.h+b.h);}
R operator-(R a,R b){return R(a.l-b.h,a.h-b.l);}
R operator*(R a,R b){
 I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return R(down(min(min(x,y),min(z,w)),S),up(max(max(x,y),max(z,w)),S));
}
R operator/(R a,R b){
 if(b.l<=0){printf("[FAIL] division %.5g %.5g\n",double(b.l)/S,double(b.h)/S);std::exit(1);}
 return R(down(a.l*S,a.l<0?b.l:b.h),up(a.h*S,a.h<0?b.h:b.l));}
R plus(R a){return R(max<I>(0,a.l),max<I>(0,a.h));}
R sq(R a){return a*a;}
R big(R a,R b){return R(max(a.l,b.l),max(a.h,b.h));}
R cap(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
R cut(R a,I l,I h){return R(max(a.l,l),min(a.h,h));}
R D(R v,R w,R t){return 2+t*v*(w-v);}
R K(R v,R w,R t){return (w+v)/D(v,w,t);}
R P(R v,R w,R t){return (w+v)*D(v,w,t)/(4*w);}
R left(R a){return R(a.l,a.l);}
R right(R a){return R(a.h,a.h);}
R lower(R x,I m){return R(max(x.l,m),x.h);}
R upper(R x,I m){return R(x.l,min(x.h,m));}
R bias(R x,R b,R t,int s){
 if(s>0)return R(max(x.l,K(left(x),left(b),right(t)).l),min(b.h,K(right(x),right(b),left(t)).h));
 I l=x.h>=b.l?0:K(0-right(x),left(b),left(t)).l;
 return R(l,min(up(b.h,2),K(0-left(x),right(b),right(t)).h));
}
R prob(R x,R b,R t,int s){
 I l=x.h>=b.l?0:max<I>(0,P(0-right(x),left(b),right(t)).l);
 R q(l,min(S/2,P(0-left(x),right(b),left(t)).h));
 return s>0?1-q:q;
}
I nodes=0,leaves=0,deep=0;
using Bx=std::array<R,5>;
I mixlo(R p,I a,I b){
 I q=a>=b?p.l:p.h;
 return down(q*a+(S-q)*b,S);
}
I bound(R u,R w,R t,bool A){
 // Gain in normalized units divided by 1-w. A means unanimity.
 I out=S;
 if(u.h>=w.l){
   out=A?(sq(1-u)/(4*(1-left(w)))).l:0;
 }
 if(u.l>=w.h)return out;
 u.h=min(u.h,w.h);w.l=max(w.l,u.l);
 R a=bias(u,1,t,1),b=bias(u,1,t,-1);
 if(A){
   if(w.l<=b.h){
     R v=bias(u,w,t,-1);
     R Q=(sq(1-u)-prob(u,w,t,-1)*sq(1+v))/(4*(1-upper(w,b.h)));
     out=min(out,max<I>(0,Q.l));
   }
   if(w.h>=b.l){
     w.l=max(w.l,b.l);
     R B=(1+sq(w))*(2-t*sq(u))+2*w*(1-t*sq(u))
        +(1+w)*u*(2-t*(sq(u)+w))-2*sq(u);
     R Q=sq(1-t*sq(u))*B/(16*w*D(0-u,1,t)*D(0-u,w,t));
     out=min(out,max<I>(0,Q.l));
   }
   return out;
 }
 // In the clipped regime use only the dissent gain.
 if(w.l<=a.h){
   R W=upper(w,a.h);
   R loss=plus(sq(W)-sq(u))/4;
   R bottom=(prob(u,1,t,-1)*sq(plus(W-b))/W-loss)/(4*(1-W));
   out=min(out,min<I>(0,bottom.l));
 }
 // Both active. Use the canceled difference and its uniform lower bound.
 if(w.h>=a.l){
   R W=lower(w,a.l);
   R z=sq(u);
   R D1=D(0-u,1,t)*D(u,1,t),Dw=D(0-u,W,t)*D(u,W,t);
   R alpha=sq(1-t*z)/D1;
   R base=alpha*(1+W+sq(W)-z+W*plus(sq(W)-z)*sq(t)*z*(1+W)/Dw);
   R alt=(base-W+z)/(4*W);
   R crude=(z-1)/(4*(4-z));
   out=min(out,min<I>(0,big(alt,crude).l));
 }
 return out;
}
bool test(Bx b){
 R X=b[0],y=b[1],z=b[2],w=b[3],t=b[4];
 R v=upper(X*y,S/2);
 R r=bias(v,y,t,1),s=bias(v,y,t,-1);
 R p=cut((1+X)*(2+t*sq(y)*X*(1-X))/4,S/2,S);
 // Move the opener to the end when either deletion estimate suffices.
 R U0=big(right(r),(right(r)+right(z))/2);
 R M=big(U0,(U0+right(w))/2);
 if(2*v.h<(p*sq(1-M)/4).l)return true;
 if(25*v.h<=S && r.h<=S/4 && z.l>=r.h && w.l>=bias(r,z,t,1).h)return true;
 // Otherwise ask for a strict gain from swapping the final two.
 auto prior=[&](R u,bool A){
   if(u.l>=z.h)return bound(u,w,t,A);
   R c=u.h<z.l?prob(u,z,t,1):R(prob(u,z,t,1).l,S);
   R U=u.h<z.l?bias(u,z,t,1):R(max(u.l,K(left(u),R(max(u.l,z.l),max(u.l,z.l)),right(t)).l),max(u.h,K(cap(right(u),right(z)),right(z),left(t)).h));
   R V=u.h<z.l?bias(u,z,t,-1):R(0,(z.h+1)/2);
   return mixlo(c,bound(U,w,t,A),bound(V,w,t,false));
 };
 return mixlo(p,prior(r,true),prior(s,false))>0;
}
void run(Bx b,int depth=0){
 if(b[0].l>0)b[1].h=min(b[1].h,up(S*S,2*b[0].l));
 b[0].h=min(b[0].h,b[1].l?up(S*S,2*b[1].l):S);
 if(b[1].l>b[1].h||b[0].l>b[0].h)return;
 if(test(b)){++leaves;deep=max<I>(deep,depth);return;}
 if(++nodes>2000000||depth>91){
   printf("[FAIL] fifth near depth%d count%lld",depth,nodes);
   for(auto r:b)printf(" %.6g..%.6g",double(r.l)/S,double(r.h)/S);
   puts("");std::exit(1);
 }
 int W[]={3,4,4,5,2},j=0;
 for(int i=1;i<5;i++)if((b[i].h-b[i].l)*W[i]>(b[j].h-b[j].l)*W[j])j=i;
 I m=(b[j].h+b[j].l)/2;check(m>b[j].l);
 Bx c=b;b[j].h=m;c[j].l=m;
 run(b,depth+1);run(c,depth+1);
}
int main(){
 run({R(0,S),R(0,S),R(0,S),R(S/8,S),R(0,S)});
 printf("[PASS] fifth %lld depth%lld\n",leaves,deep);
}

