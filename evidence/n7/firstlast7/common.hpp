#define Q1FOUR_PROBE
#include "../q1four/verify.cpp"
namespace firstlast{
using q1::eval;using q1::base;using q1::value;using q1::Id;
using uw::Arr;
bool trim(Arr&b,int m){
 auto &[x,y,z,t,c,d,e]=b;
 for(int j=0;j<2;j++){
   if(m){e.h=min(e.h,x.h);x.l=max(x.l,e.l);}
   else{x.h=min(x.h,e.h);e.l=max(e.l,x.l);}
   R &r=m?x:e;
   y.l=max(y.l,x.l);c.l=max(c.l,r.l);d.l=max(d.l,r.l);
   z.l=max({z.l,y.l,c.l,d.l});
   y.h=min(y.h,z.h);c.h=min(c.h,z.h);d.h=min(d.h,z.h);
   r.h=min({r.h,c.h,d.h});x.h=min(x.h,y.h);
   for(R a:b)if(a.l>a.h)return false;
 }
 return true;
}
int dim;
I rate(Arr b,int m){
 int k=m?5:6;
 R v(b[0].l,b[k].h);b[k]=b[0]=v;
 auto g=eval(b,base);
 return g.d[0].l-(m?g.d[5]:g.de).h;
}
bool test(Arr b,int m){
 Arr p=b;
 for(auto &r:p)r=pt((r.l+r.h)/2);
 int a=m?6:0;
 int ord[]={m?0:6,1,4,5};
 std::sort(ord,ord+4,[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
 int w=ord[0],x=ord[1],y=ord[2],z=ord[3];
 Id ids[]={{y,z,2,3,x,w,a},{x,z,2,3,y,w,a},{x,y,2,3,z,w,a},{y,z,2,3,w,x,a}};
 R o=value(p,base);I best=0;Id id=base;
 for(auto seq:ids){I g=value(p,seq).l-o.h;if(g>best)best=g,id=seq;}
 if(!best)return false;
 auto O=eval(b,base),N=eval(b,id);
 I loss=0;
 for(int j=0;j<7;j++){
  R grad=j==6?N.de-O.de:N.d[j]-O.d[j];
  I v=-(grad*(b[j]-p[j])).l;best-=v;
  if(v>loss&&b[j].h-b[j].l>1)loss=v,dim=j;
 }
 return best>0;
}
}
