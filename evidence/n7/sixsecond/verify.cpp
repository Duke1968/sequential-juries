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
R scale(R v){return R(max<I>(0,v.l),min(S,v.h));}
I leaves=0,nodes=0,deep=0;
bool test(Box p){
 R x=p[0],y=p[1],c=p[2],d=p[3],t=p[4],C=p[5];
 R X=x/2;
 if(!y.l&&y.h>S/2)return false;
 R obj[2],G2[2];
 R prob2=y.l>0?pp(X,y,t,1):R(S/2,4*S/5);
 R ratio=y.l>0?roof(X/y,S/2):R(0,S/2);
 if(!y.l)prob2=(1+ratio)*D(X,y,t)/4;
 for(int i=0;i<2;i++){
  int e=1-2*i;
  R v=kval(X,y,t,e);
  if(e<0)v=plus(v);
  R vy=2*(1-t*sq(X))/sq(D(pm(e,X),y,t));
  R P3=pp(v,1,t,1);
  R G[2],dir[2];
  for(int j=0;j<2;j++){
    int a=1-2*j;
    R u=kval(v,1,t,a),uy=pm(a,vy*kv(pm(a,v),1,t));
    R k=kval(u,C,t,-1);
    if(k.l>=c.h)continue;
    bool clip=k.h>=c.l;
    k.h=min(k.h,c.h);
    R m=t*(C+2*u);
    R M=D(0-u,C,t),W=k*sq(M);
    W=R(max(W.l,((C-u)*M).l),min(W.h,((C-u)*M).h));
    R B=plus(1-m*k)/M;
    R delta=plus(c-k),r=scale(k/c),s=delta/c;
    s.h=min(s.h,S-r.l);
    R G0=W*delta*s/4;
    R G0c=W*s*(1+r)/4;
    R G0u=plus(s*(M*(3*k-c)-m*(C-u)*(c+k))/4);
    R G6=0,h6=0;
    R L=uy*B;
    for(int b:{1,-1}){
      if(i==0&&a!=b)continue;
      R K1=pm(b,k),F=D(K1,c,t),w=K(K1,c,t);
      if(b<0)w=delta/F;
      if(d.h<=w.l)continue;
      R y0(d.l>w.h?(d.l-w.h)*S/(2*d.l):0,up((d.h-w.l)*S,2*d.h));
      R g=d*sq(y0),P=(1+pm(b,r))*F/4;
      R wc=2*(1-t*sq(k))/sq(F);
      R wk=pm(b,kv(K1,c,t));
      R pc=pm(-b,r*(2-t*(sq(c)+sq(k)))/(4*c));
      R pk=pm(b,pv(k,c,t));
      R R6=(uy*(M+(C-u)*m)*P+W*(pc+L*pk))*g-W*P*y0*(wc+L*wk);
      G6=G6+W*P*g;
      h6=h6+R6;
    }
    G[j]=G0+G6;
    dir[j]=G0c-uy*G0u+(clip?union0(h6):h6);
  }
  G2[i]=weighted(P3,G[0],G[1]);
  obj[i]=weighted(P3,dir[0],dir[1])-vy*pv(v,1,t)*(G[0]-G[1]);
 }
 R cost=weighted(prob2,obj[0],obj[1]);
 R mass=0;
 if(y.l>0)mass=ratio*(2-t*(sq(y)+sq(X)))/(4*y)*(G2[0]-G2[1]);
 if(y.h<=S/2){
    R bound=y/40+R(3)/256;
    if(!y.l||bound.h<mass.h)mass=bound;
 }
 R lam=R(11)/32;
 R margin=lam*c+((3-t)*(1-t*sq(X))/8-lam)*y;
 return (cost+mass).h<margin.l;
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
 if(depth>=110 ||nodes>20000000){
    std::printf("[FAIL] unresolved at depth %d after %lld visits",depth,nodes);
    for(auto a:p)std::printf(" %lld..%lld",a.l,a.h);
    std::puts("");std::exit(1);
 }
 I weights[]={8,8,17,7,24,9};int j=0;I span=0;
 for(int i=0;i<6;i++){
    I v=(p[i].h-p[i].l)*weights[i];
    if(v>span){span=v;j=i;}
 }
 auto b=p;check(span>0);
 b[j].l=p[j].h=(p[j].l+p[j].h)/2;
 visit(p,depth+1);visit(b,depth+1);
}
int main(){
 visit({R(0,S),R(0,S),R(9*S/16,S),R(0,S),R(0,S/4),R(2*S,23*S/8)});
 std::printf("[PASS] second-fifth exchange, %lld leaves, depth %lld\n",leaves,deep);
}
