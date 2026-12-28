#define main use_fifth
#include "../five_positions/fifth.cpp"
#undef main
I gain(I x,I e){return x>=e?0:down((e-x)*(e-x),e);}
I gainup(I x,I e){return x>=e?0:up((e-x)*(e-x),e);}
R g(R x,R e){return R(gain(x.h,e.l),gainup(x.l,e.h));}
I slop(I x,I y,I e,bool high){
 if(x>y)std::swap(x,y);
 if(x>=e)return 0;
 I a=e>=y?2*e-x-y:e-x;
 I b=e>=y?S:(high?up((e-x)*S,y-x):down((e-x)*S,y-x));
 I p=e;
 return high?up(a*b,p):down(a*b,p);
}
struct Term{R d,x,y,r;};
struct Score{
 Term f[8]; int n=0; R b;
 I endpoint(I e){
  I h=b.l;
  for(int i=0;i<n;i++){
    auto [d,x,y,r]=f[i];
    if(d.l>=0)h+=down(d.l*gain(x.h,e),S);
    else h+=down(d.l*gainup(x.l,e),S);
    if(r.l>=0)h+=down(r.l*slop(x.h,y.h,e,false),S);
    else h+=down(r.l*slop(x.l,y.l,e,true),S);
  }
  return h;
 }
 bool positive(I a,I z,I val,I end,int k){
  if(val<=0||end<=0)return false;
  if(!a)return false;
  I mass=0,kink=0;
  for(int i=0;i<n;i++){
    auto [d,x,y,r]=f[i];
    if(d.l>0&&z>x.h)mass+=d.l;
    if(r.l>0&&z>min(x.h,y.h)&&a<max(x.h,y.h))kink+=r.l;
  }
  I len=z-a;
  I loss=up(up(mass*len,S)*len,4)+up(kink*len,2);
  if(min(val*a,end*z)>loss)return true;
  if(!k)return false;
  I m=(a+z)/2,fm=endpoint(m);
  return positive(a,m,val,fm,k-1)&&positive(m,z,fm,end,k-1);
 }
 R diff(R e){
  R h=b;
  for(int i=0;i<n;i++){
   auto [d,x,y,r]=f[i];
   h=h+d*g(x,e);
   if(r.l||r.h)h=h+r*R(slop(x.h,y.h,e.l,false),slop(x.l,y.l,e.h,true));
  }
  return h;
 }
};
struct Pair{R a,b,d;};
Pair neg(Pair x){return {0-x.a,0-x.b,0-x.d};}
Pair scale(Pair x,int i){return i>0?x:neg(x);}
Pair times(Pair x,Pair y){return {x.a*y.a,x.b*y.b,x.d*y.a+x.b*y.d};}
struct Ev{Pair x,q;};
Ev vote(Pair x,Pair w,R t,int sig){
 R a=bias(x.a,w.a,t,sig),b=bias(x.b,w.b,t,sig),p=prob(x.a,w.a,t,sig),q=prob(x.b,w.b,t,sig);
 Pair v=scale(x,sig);
 R d=((1-a*t*v.b)*w.d+(1-a*t*(w.a-v.a-v.b))*v.d)/D(v.b,w.b,t);
 R k=((2+t*(sq(w.a)-sq(v.a)-v.a*v.b-sq(v.b)))*v.d+v.b*(t*w.a-(2-t*sq(v.b))/w.b)*w.d)/(4*w.a);
 return {{a,b,d},{p,q,k}};
}
Score sweep(R v,R w,R t){
 Score c;
 R z=sq(v),Dw=D(v,w,t)*D(0-v,w,t),H=(sq(w)-z)*sq(1-t*z)/Dw;
 R r=bias(v,1,t,1),s=bias(v,1,t,-1),P=prob(v,1,t,1);
 R b;
 if(r.h>w.l) {
    R O=P*g(r,w)+(1-P)*g(s,w);
    b=(H-O)/(1-w);
 }else{
    R a=sq(1-t*z)/(D(v,1,t)*D(0-v,1,t));
    b=(w-z-a*(1+w+sq(w)-z+w*(sq(w)-z)*sq(t)*z*(1+w)/Dw))/w;
 }
 c.b=b;
 for(int i:{1,-1}){
    Ev first=vote({v,v,0},{1,w,-1},t,i);
    for(int j:{1,-1}){
      if(first.x.a.h>w.l){
       R y=bias(first.x.b,1,t,j); c.f[c.n++]={first.q.b*prob(first.x.b,1,t,j)/(1-w),y,0,0};
       R a=first.x.a; bool cop=a.l>=w.h; if(j<0&&cop)continue;
       R q=cop?R(1):prob(a,w,t,j);
       R xo=cop?a:bias(upper(a,w.h),lower(w,a.l),t,j);
       if(j>0)xo=big(xo,a); c.f[c.n++]={0-first.q.a*q/(1-w),xo,0,0}; continue;
      }
      Ev h=vote(first.x,{w,1,1},t,j);
      Pair q=times(first.q,h.q);
      c.f[c.n++]={q.d,h.x.a,h.x.b,0-q.b*h.x.d};
    }
 }
 return c;
}
using Box=std::array<R,4>;
I count=0;
bool quick(R v,R w,R t,R e){
 if(e.l<S/4)return false;
 R z=sq(v),H=(sq(w)-z)*sq(1-t*z)/(D(v,w,t)*D(0-v,w,t));
 R m=(12-4*t+sq(t))/16;
 R q=H*m;
 for(int i:{1,-1}){
   R r=bias(v,1,t,i),s=bias(v,w,t,i);
   R cutbias=bias(s,1,t,1);
   R loss=prob(s,1,t,1)*sq(plus(cutbias-e));
   if(2*e.l<S)loss=loss+prob(s,1,t,-1)*sq(plus(bias(s,1,t,-1)-e));
   q=q-prob(v,w,t,i)*loss-prob(v,1,t,i)*plus(sq(w)-sq(r))/4;
 }
 return q.l>0;
}
void cover(Box b,int depth){
 if(++count>24000000) {printf("[FAIL] count %lld %.3g %.3g %.3g %.3g\n",count,double(b[0].l)/S,double(b[1].l)/S,double(b[2].l)/S,double(b[3].l)/S);exit(1);}
 R u=b[0],w=b[1],t=b[2],e=b[3];
 if(4*u.l>2*S+up(e.h*S,w.l))return;
 e.l=max(e.l,((4*u-2)*w).l);
 R v=u*w;
 if(w.h<=bias(v,1,t,-1).l)return;
 if(depth>=0&&v.h<=w.l&&quick(v,w,t,e))return;
 if(v.h<=w.l&& (w.h<S||bias(v,1,t,1).h<=w.l)){
   Score c=sweep(v,w,t);
   if(depth<0)c.b=c.b-36*sq(w)/1000;
   if(40*u.l>=21*S&&w.l*8>=7*S&&t.h*6<=S&&e.h*8<=3*S)c.b=c.b+19*sq(w)/1000;
   if(c.diff(e).l>0||c.positive(e.l,e.h,c.endpoint(e.l),c.endpoint(e.h),4))return;
 }
 if(depth>=70||depth==-30){printf("[FAIL] %.6g %.6g %.6g %.6g n=%lld\n",double(u.l)/S,double(w.l)/S,double(t.l)/S,double(e.l)/S,count);exit(1);}
 I weight[]={4,4,2,1};int k=0;
 for(int i=1;i<4;i++)if((b[i].h-b[i].l)*weight[i]>(b[k].h-b[k].l)*weight[k])k=i;
 Box a=b;I m=(b[k].l+b[k].h)/2;a[k].h=m;b[k].l=m;cover(a,depth+1);cover(b,depth+1);
}
// Negative depth denotes the separate split-vote bound.
int main(){
 cover({R(0,up(476*S,1000)),R(7*S/8,S),R(0,up(S,6)),R(0,3*S/8)},-100);
 I splits=count;
 cover({R(0,3*S/4),R(4*S/11,S),R(0,S),R(0,S)},0);
 printf("[PASS] third-fourth swap: %lld split and %lld general nodes\n",splits,count-splits);
}
