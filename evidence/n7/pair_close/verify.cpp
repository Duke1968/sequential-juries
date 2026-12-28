#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<22;
void check(bool ok){if(!ok){std::puts("[FAIL] pair-close arithmetic");std::exit(1);}}
I down(I n,I d){check(d>0);return n/d-(n%d<0);}
I up(I n,I d){return -down(-n,d);}
struct R{
 I l,h;
 R(I v=0): l(v*S),h(v*S){}
 R(I a,I b):l(a),h(b){check(l<=h);}
};
R operator+(R a,R b){return R(a.l+b.l,a.h+b.h);}
R operator-(R a,R b){return R(a.l-b.h,a.h-b.l);}
R operator*(R a,R b){
 if(a.l>=0&&b.l>=0)return R(a.l*b.l/S,(a.h*b.h+S-1)/S);
 I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return R(down(min(min(x,y),min(z,w)),S),up(max(max(x,y),max(z,w)),S));
}
R operator/(R a,R b){check(b.l>0);
 return R(down(a.l*S,a.l<0?b.l:b.h),up(a.h*S,a.h<0?b.h:b.l));}
R plus(R a){return R(max<I>(0,a.l),max<I>(0,a.h));}
R sq(R a){return a*a;}
R big(R a,R b){return R(max(a.l,b.l),max(a.h,b.h));}
R rational(int n,int d){return R(n)/d;}

R cap(R a,R b){return R(min(a.l,b.l),min(a.h,b.h));}
R cut(R a,I l,I h){return R(max(a.l,l),min(a.h,h));}
R D(R v,R w,R t){ return 2+t*v*(w-v); }
R K(R v,R w,R t){return (w+v)/D(v,w,t);}
R P(R v,R w,R t){return (w+v)*D(v,w,t)/(4*w);}
R left(R a){return R(a.l,a.l);}
R right(R a){return R(a.h,a.h);}
R lower(R x,I m){return R(max(x.l,m),x.h);}
R upper(R x,I m){return R(x.l,min(x.h,m));}
R signedval(R x,int s){return s>0?x:0-x;}
// Assume 0 <= x <= b, after intersecting the marginal ranges.
R nn(R x){return R(max<I>(0,x.l),max<I>(0,x.h));}
R mag(R x,R b,R t,int s){
  if(s==1)return R(x.l>=b.l?x.l:K(left(x),left(b),right(t)).l,
       x.h>=b.h?x.h:min(b.h,K(right(x),right(b),left(t)).h));
  return R(x.h>=b.l?0:K(0-right(x),left(b),left(t)).l,
       x.l>=b.h?0:min(up(b.h,2),K(0-left(x),right(b),right(t)).h));
}
R prob(R x,R b,R t,int s){
   R q(x.h>=b.l?0:P(0-right(x),left(b),right(t)).l,
       x.l>=b.h?0:min(S/2,P(0-left(x),right(b),left(t)).h));
   return s<0?q:1-q;
}
R gain(R w,R v){
   return R(v.h>=w.l?0:down((w.l-v.h)*(w.l-v.h),4*w.l),
            v.l>=w.h?0:up((w.h-v.l)*(w.h-v.l),4*w.h));
}
using J=__int128_t;
struct Event {I v,w;bool operator<(const Event& b)const{return v<b.v;}};
struct Value {
 R net=0;
 Event pts[18];int size=0;
 void add(R w,R v,int s){pts[size++]={s>0?v.h:v.l,s>0?-w.l:w.h};}
 bool ok(I bound) {
   if(net.l<=0)return false;
   pts[size++]={bound,0};
   std::sort(pts,pts+size);
   I a=0,old=0;
   J g=0,h=-J(4)*S*net.l;
   for(int j=0;j<size;j++){
      I delta=pts[j].v-old;
      if(delta){
        J h1=h+2*J(delta)*a;
        if(h>0&&h1<0&&h*h>=4*J(a)*g)return false;
        g+=delta*(h+J(delta)*a);
        if(g>=0)return false;
        h=h1;
      }
      old=pts[j].v;
      if(old>=bound)break;
      a+=pts[j].w;
   }
   return true;
 }
};
using Box=std::array<R,6>;
bool unit;
bool test(Box p){
 R X=p[0],Y=unit?p[1]:R(1),z=unit?R(1):p[1],t=p[2],C=p[3],c=p[4],d=p[5];
 R T=t*sq(Y);
 auto A=[](R x,R t){return 2*(1+x+sq(x))/((1+x)*(8-t*(1+sq(x))));};
 auto B=[](R x,R t){return 2*(2-x)/(8-t*x*(2+x));};
 auto Vv=[](R x,R t){return 2*(1+2*x)/(8+t*(2*x-1));};
 auto Uu=[](R x,R t){return 2*(2+x)/(8+t*x*(2-x));};
 R l=left(X),h=right(X),T0=left(T),T1=right(T);
 R a(A(l,T0).l,A(h,T1).h),b(B(h,T0).l,B(l,T1).h);
 R V=Vv(l,T1),U=Uu(l,T1);
 if((Y*V).l>z.h)return true;
 z.l=max(z.l,(Y*V).l);
 R f=2*(2*X-1)/(8-T*(2*X+1));
 if(c.h<d.l&&c.h<=mag(mag(f*Y,z,t,1),C,t,-1).l)return true;
 R split=2*nn(2*X-1)*(24-T*(2+7*X+2*sq(X)))*(b+f)/((1+X)*(8-T*(1+sq(X)))*(8-T*X*(2+X)));
 R diff=(a-b)*(a+b);
 R drift=right(diff)*(diff.h<=0?(3-right(t))/4:rational(77,100));
 Value val;
 val.net=sq(Y)*(rational(215,1000)*nn(V-a)*nn(U-a)+rational(37,100)*split-drift);
 for(int sg:{-1,1}){
   R v=(sg==1?b:a)*Y;
   for(int j:{-1,1}){
     R u=mag(v,z,t,j),wz=prob(v,z,t,j);
     for(int e:{-1,1}){
        if(sg<0&&j>0&&e>0)continue;
        R k=mag(u,C,t,e),w=wz*(C+signedval(u,e))*D(signedval(u,e),C,t);
        val.net=val.net+signedval(w*gain(c,k),sg);
        int mode=sg>0?(e>0?-1:0):(e>0?0:j);
        for(int h5:{-1,1}){
            if(mode&&mode!=h5)continue;
            R w5=w*prob(k,c,t,h5),x5=mag(k,c,t,h5);
            val.net=val.net+signedval(w5*gain(d,x5),sg);
            int sign=mode?1:-1;
            R w6=w5*prob(x5,d,t,sign),x6=mag(x5,d,t,sign);
            val.add(w6,x6,sg);
        }
     }
   }
 }
 return val.ok(d.h);
}
I count=0,leaves=0,deep=0;
void visit(Box p,int depth=0){
 p[2].h=min(p[2].h,(1/sq(p[3])).h);
 if(p[2].l>p[2].h)return;
 ++count;
 if(test(p)){leaves++;deep=max<I>(deep,depth);return;}
 I weights[]={4,3,3,4,4,2};I length=0;int j=0;
 for(int i=0;i<6;i++){I s=weights[i]*(p[i].h-p[i].l);if(s>length){j=i;length=s;}}
 if(depth>96||length<5||count>120000000){
   printf("[FAIL] domain %d nodes %lld depth %d",unit,count,depth);
   for(auto x:p)printf(" %.4g..%.4g",double(x.l)/S,double(x.h)/S);
   puts("");exit(1);
 }
 I mid=(p[j].l+p[j].h)/2;
 check(mid>p[j].l);Box q=p;p[j].h=mid;q[j].l=mid;
 visit(p,depth+1);visit(q,depth+1);
}
int main(){
 for(bool u:{false,true}){
 unit=u;count=leaves=deep=0;
 visit({R(S/2,S),R(u?7*S/16:S/2,S),R(0,up(64*S,169)),R(13*S/8,7*S/4),R(3*S/8,S),R(0,S)});
 printf("[PASS] unit=%d leaves %lld depth %lld\n",unit,leaves,deep);fflush(stdout);
 }
}
