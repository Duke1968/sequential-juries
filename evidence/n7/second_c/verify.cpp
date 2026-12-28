// Directed rational arithmetic, unit 2^-24. Build with signed overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void check(bool ok){if(!ok){std::puts("[FAIL] second-fifth derivative arithmetic");std::exit(1);}}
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
R roof(R a,I h){return R(a.l,min(a.h,h));}
R sq(R a){return a*a;}
using Box=std::array<R,6>;
R pt(I v){return R(v,v);}
R pm(int e,R v){return e>0?v:0-v;}
R D(R v,R w,R t){return 2+t*v*(w-v);}
R K(R v,R w,R t){return (w+v)/D(v,w,t);}
R PP(R v,R w,R t){return (w+v)*D(v,w,t)/(4*w);}
R kval(R q,R w,R t,int e){
 if(e>0)return R(K(pt(q.l),pt(w.l),pt(t.h)).l,K(pt(q.h),pt(w.h),pt(t.l)).h);
 return R(K(0-pt(q.h),pt(w.l),pt(t.l)).l,K(0-pt(q.l),pt(w.h),pt(t.h)).h);
}
R pp(R q,R w,R t,int e){
 R a(PP(pt(q.l),pt(w.h),pt(t.l)).l,PP(pt(q.h),pt(w.l),pt(t.h)).h);
 return e>0?a:1-a;
}
R kv(R v,R w,R t){
 return R(1)/2+(t*(3*sq(v)-sq(w))-sq(t*v*(w-v))/2)/sq(D(v,w,t));
}
R pv(R v,R w,R t){return (2+t*(sq(w)-3*sq(v)))/(4*w);}
R weighted(R p,R x,R y){
 return R((pt(x.l>=y.l?p.l:p.h)*pt(x.l)+(1-pt(x.l>=y.l?p.l:p.h))*pt(y.l)).l,
          (pt(x.h>=y.h?p.h:p.l)*pt(x.h)+(1-pt(x.h>=y.h?p.h:p.l))*pt(y.h)).h);
}
R union0(R x){return R(min<I>(x.l,0),max<I>(x.h,0));}
R cut(R a,I l,I h){return R(max(a.l,l),min(a.h,h));}
R roof1(R a){return cut(a,0,S);}
R ratio(R x,R b){ // min(1,x/b)
 if(x.l>=b.h) return R(1);
 return R(down(x.l*S,b.h),x.h>=b.l?S:up(x.h*S,b.l));
}
R probability(R x,R b,R t,int sign){
 R p=b.l?roof1(pp(x,b,t,1)):R(S/2,S);
 return sign>0?p:1-p;
}
R posterior(R x,R b,R t,int sign){
 R u=kval(x,b,t,sign);
 return sign>0?cut(u,x.l,b.h):cut(u,0,up(b.h,2));
}
// Cost on the retained sixth and seventh observations. W is the weight, A its negative derivative.
R endcost(R w,R d,R W,R A,R r,R t,int i){
 if(d.h<=w.l)return 0;
 R gs=plus(d-w);
 bool clipped=d.l<=w.h;
 w.h=min(w.h,d.h);d.l=max(d.l,w.l);
 R m=(1-ratio(w,d))/2;
 R first=m*(A*gs/2-W*r);
 R u=posterior(w,d,t,i);
 R P=probability(w,d,t,i);
 R v=(1-ratio(u,d))/2;
 R dA=A*P*d+W*pm(i,r*(2+t*(sq(d)-3*sq(w)))/4);
 R paid=pm(i,W*P*r*kv(pm(i,w),d,t));
 R last=v*plus(v*plus(dA)-paid);
 R cost=first+last;
 // M is nonincreasing, M<=9d/32
 cost.h=min(cost.h,(plus(A)*d*9/32).h);
 cost.l=min(cost.l,cost.h); // only upper endpoints propagate
 return clipped?union0(cost):cost;
}
I leaves=0,nodes=0,deep=0;
R lam=R(201)/500;
bool test(Box p){
 R x=p[0],y=p[1],c=p[2],d=p[3],t=p[4],C=p[5];
 if(!y.l&&y.h>S/4)return false;
 R X=x/2;
 R prob2=y.l>0?roof1(pp(X,y,t,1)):D(X,y,t)*R(S,3*S/2)/4;
 R total=0,obj[2];
 for(int i:{1,-1}){
  R ext=0;
  if(y.h>S/4){
   R ratio2=roof(X/y,S/2);
   ext=pm(i,ratio2*(2-t*(sq(y)+sq(X)))/(y*(1+pm(i,ratio2))*D(pm(i,X),y,t)));
  }
  R score[2];
  R v=posterior(X,y,t,i);v.h=min(v.h,(i>0?3*S/4:S/2));
  R dv=2*(1-t*sq(X))/sq(D(pm(i,X),y,t));
  R p3=probability(v,1,t,1);
  R a3=pv(v,1,t)*dv;
  for(int j:{1,-1}){
    R q=j>0?p3:1-p3;
    R u=posterior(v,1,t,j);
    R k=posterior(u,C,t,-1);
    if(k.l>=c.h)continue;
    bool cross=k.h>=c.l;
    R b=c;
    k.h=min(k.h,b.h);b.l=max(b.l,k.l);
    R du=pm(j,dv*kv(pm(j,v),1,t));
    R W=(C-u)*D(0-u,C,t);
    R B=W;
    // Logarithmic weight derivatives from votes two and three.
    R ext3=pm(j,a3/q);
    R A=du*(2+t*(sq(C)-3*sq(u)))+(ext-ext3)*W;
    R J=du*cut(kv(0-u,C,t),0,S/2);
    R r=ratio(k,b);
    R dy=(1-r)/2,gap=plus(b-k);
    R g5=dy*(A*gap/2-B*J);
    R w5=B*(1-sq(r))/4;
    R dl=D(0-u,C,t);
    // k(1-(k/b)^2) decreases once k/b >= .578.
    R low=pt(k.l),top=pt(b.h);
    if(low.l*1000>=top.h*578)
     w5.h=min(w5.h,(low*sq(dl)*(1-sq(low/top))/4).h);
    R cost=g5+w5;
    for(int h:{1,-1}){
      if(i==1&&j!=h)continue;
      R w=posterior(k,b,t,h);
      if(w.l>=d.h)continue;
      R P=probability(k,b,t,h);
      R dw=2*(1-t*sq(k))/sq(D(pm(h,k),b,t))+pm(h,J*kv(pm(h,k),b,t));
      R dP=pm(h,J*pv(k,b,t)-r*(2-t*(sq(b)+sq(k)))/(4*b));
      R A6=A*P+B*dP;
      // For h=-1 use also W=k*D^2 to bound the positive part of the weight derivative.
      R factor=pm(-h,B*r*(2-t*(sq(b)+sq(k)))/(4*b));
      if(h<0)
        factor.h=min(factor.h,(sq(r)*sq(dl)*(2-t*(sq(b)+sq(k)))/4).h);
      A6.h=min(A6.h,(A*P+B*pm(h,J*pv(k,b,t))+factor).h);
      cost=cost+endcost(w,d,B*P,A6,dw,t,i);
    }
    score[j>0?0:1]=cross?union0(cost):cost;
  }
  obj[i>0?0:1]=weighted(p3,score[0],score[1]);
 }
 total=weighted(prob2,obj[0],obj[1]);
 if(y.h<=S/4) total=total+y/40+R(27)/2048;
 R l=lam;
 R tar=l*c+((3-t)*(1-t*sq(X))/8-l)*y;
 return total.h<tar.l;
}
void visit(Box p,int depth=0){
 ++nodes;
 p[0].l=max(p[0].l,p[3].l);
 p[0].h=min(p[0].h,min(p[1].h,p[2].h));
 p[3].h=min(p[3].h,p[0].h);
 p[1].l=max(p[1].l,p[0].l);p[2].l=max(p[2].l,p[0].l);
 p[4].h=min(p[4].h,(R(1)/sq(p[5])).h);
 for(auto a:p) if(a.l>a.h)return;
 if(test(p)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=110 ||nodes>240000000){
    std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
    for(auto a:p)std::printf(" %lld..%lld",a.l,a.h);
    std::puts("");std::exit(1);
 }
 I weights[]={6,7,21,8,20,7};int j=0;I span=0;
 for(int i=0;i<6;i++){
    I v=(p[i].h-p[i].l)*weights[i];
    if(v>span){span=v;j=i;}
 }
 auto b=p;check(span>0);
 b[j].l=p[j].h=(p[j].l+p[j].h)/2;
 visit(p,depth+1);visit(b,depth+1);
}
int main(){
 // Large initial y. Cover y,c >= 12/17 first, then both complementary rectangles.
 visit({R(0,S),R(12*S/17,S),R(12*S/17,S),R(0,S),R(0,S/4),R(2*S,23*S/8)});
 visit({R(0,S),R(S/4,up(12*S,17)),R(9*S/16,S),R(0,S),R(0,S/4),R(2*S,23*S/8)});
 visit({R(0,S),R(12*S/17,S),R(9*S/16,up(12*S,17)),R(0,S),R(0,S/4),R(2*S,23*S/8)});
 I count=leaves;
 // If initial y < 1/4, then x<1/4 along the whole exchange.
 lam=R(11)/32;
 visit({R(0,S/4),R(0,S),R(9*S/16,S),R(0,S),R(0,S/4),R(2*S,23*S/8)});
 std::printf("[PASS] second-fifth seven-vote exchange, %lld + %lld leaves, depth %lld\n",count,leaves-count,deep);
}
