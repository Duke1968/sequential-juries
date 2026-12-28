// x y 1 w e -> x w y 1 e, with 0<x<w<y<1 and x<e<1.
#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main earlier_fifth_check
#include "../five_positions/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

R beta(R t){return (12-4*t+sq(t))/16;}
R increment(R v,R b,R t){
 R z=sq(v),u=t*z;
 return (sq(b)-z)*sq(1-u)/(sq(2-u)-t*u*sq(b));
}
I mixhi(R p,I x,I y){return -mixlo(p,-x,-y);}

// Jensen lower bound for insertion before y. Subtract old insertion after 1.
struct Insertion{
 I cap0,H;
 I cost(I e)const{return e>0?min(cap0,up(H*S,e)):cap0;}
};
Insertion upper_cost(R u,R w,R t){
 if(u.l>=w.h)return {0,0};
 R a=left(u),b=right(w);
 R h=increment(a,b,t),g=sq(b-a)/b;
 R s=bias(a,b,t,-1),p=prob(a,b,t,1);
 if(s.l<a.h)g=g+2*(1-p)*sq(plus(a-s))/((1+p)*a-(1-p)*left(s));
 if(a.l>0)g=cap(g,R(0,up(h.h*S,a.l)));
 return {g.h,h.h};
}
bool quick(R v,R w,R y,R t){
 R p=prob(v,y,t,1),P[2];
 Insertion old[2][2];
 for(int i=0;i<2;i++){
   R a=bias(v,y,t,1-2*i);
   P[i]=prob(a,1,t,1);
   for(int j=0;j<2;j++)old[i][j]=upper_cost(bias(a,1,t,1-2*j),w,t);
 }
 R V=bias(bias(v,w,t,1),y,t,1);
 R s=bias(V,1,t,-1),r=bias(V,1,t,1);
 R J=increment(v,w,t)*beta(right(sq(y)*t)),B=beta(right(t));
 if(J.l<=0)return false;
 for(int k=16;k>0;k--){
   I hi=k*S/16,lo=max(2*v.l,(k-1)*S/16);
   if(hi<lo)break;
   R alpha=1;
   if(hi>s.l){
     R E=cap(R(hi,hi),right(r));
     alpha=cap(1,(1+left(s)/E)/2);
     if(2*hi>S)alpha=cap(alpha,B/R(hi,hi));
   }
   I g[2];
   for(int i=0;i<2;i++)g[i]=mixhi(P[i],old[i][0].cost(lo),old[i][1].cost(lo));
   if((J*alpha).l<=mixhi(p,g[0],g[1]))return false;
 }
 return true;
}

I old_gain(R v,R w,R y,R t){
 I g[2];
 for(int i=0;i<2;i++){
   R u=bias(v,y,t,1-2*i);
   auto bump=[&](int j){
      I d=max<I>(0,w.h-bias(u,1,t,j).l);
      return up(d*d,w.h);
   };
   g[i]=mixhi(prob(u,1,t,1),bump(1),bump(-1));
 }
 return mixhi(prob(v,y,t,1),g[0],g[1]);
}

struct Pair{R a,b,d;};
Pair times(Pair x,Pair y){return {x.a*y.a,x.b*y.b,x.d*y.a+x.b*y.d};}
struct Ev{Pair x,q;};
Ev vote(Pair x,Pair w,R t,int sig){
 R a=bias(x.a,w.a,t,sig),b=bias(x.b,w.b,t,sig),p=prob(x.a,w.a,t,sig),q=prob(x.b,w.b,t,sig);
 Pair v=sig==1?x:Pair{0-x.a,0-x.b,0-x.d};
 R d=((1-a*t*v.b)*w.d+(1-a*t*(w.a-v.a-v.b))*v.d)/D(v.b,w.b,t);
 R k=((2+t*(sq(w.a)-sq(v.a)-v.a*v.b-sq(v.b)))*v.d+v.b*(t*w.a-(2-t*sq(v.b))/w.b)*w.d)/(4*w.a);
 return {{a,b,d},{p,q,k}};
}


R hull(R x,R y){return {min(x.l,y.l),max(x.h,y.h)};}
Pair tighten(Pair p,R d){
 if(d.l){
    R direct=(p.b-p.a)/d;
    p.d=cut(p.d,direct.l,direct.h);
 }
 return p;
}
Ev fourth(Pair b,R w,R t,int k){
 Ev out{};
 if(b.a.l<w.h){
   Pair b0=b;b0.a.h=min(w.h,b.a.h);
   out=vote(b0,{lower(w,b.a.l),1,1},t,k);
 }
 if(b.a.h<w.l)return out;
 R u=bias(b.b,1,t,k),p=prob(b.b,1,t,k);
 R v=k>0?lower(b.a,w.l):R(0),a=k>0?R(1):R(0);
 R d=1-upper(w,b.a.h);
 Ev cop{{v,u,(u-v)/d},{a,p,(p-a)/d}};
 if(b.a.l>=w.h)return cop;
 auto both=[](Pair x,Pair y){return Pair{hull(x.a,y.a),x.b,hull(x.d,y.d)};};
 return {both(out.x,cop.x),both(out.q,cop.q)};
}

// Each term is a multiple of g_e(a), its negative secant m_e(a,b), or 2-m_e(a,b).
enum Kind{GAIN,SLOPE,SECANT};
struct Envelope{
 struct Term{I d,a,b;Kind kind;};
 Term f[16];int n=0;I base=0;
 void add(R d,R x,R y,Kind kind){
   if(!d.l)return;
   bool upper_arg=(d.l>0)!=(kind==SECANT);
   I a=upper_arg?x.h:x.l,b=upper_arg?y.h:y.l;
   if(a>b)std::swap(a,b);
   check(n<16);
   f[n++]={d.l,a,b,kind};
 }
 I at(I e,I lo=-1)const{
   I value=base;
   for(int i=0;i<n;i++){
     auto [d,a,b,kind]=f[i];
     if(kind==SECANT){value+=2*d;d=-d;}
     I v=d>=0&&lo>=0?lo:e;
     if(a>=v)continue;
     if(kind==GAIN)value+=down(down(d*(v-a),v)*(v-a),S);
     else if(v>=b)value+=down(d*(2*v-a-b),v);
     else value+=down(down(d*(v-a),v)*(v-a),b-a);
   }
   return value;
 }
 bool test(I a,I b,I x,I y,int k)const{
   if(x<=0||y<=0)return false;
   I err=0;
   for(int i=0;i<n;i++){
      auto [r,l,h,kind]=f[i];
      if(kind==SECANT)r=-r;
      if(r<=0||l>=b)continue;
      if(kind==GAIN)err+=up(up(r*(b-a),S)*(b-a),4*S);
      else if(h>a){
         I g=up(r*(b-a),2*S);
         if(h>l)g=min(g,up(up(r*(b-a),S)*(b-a),4*(h-l)));
         err+=g;
      }
   }
   if(min(a*x,b*y)>err*S)return true;
   if(k<6&&at(b,a)>0)return true;
   if(!k)return false;
   I c=(a+b)/2,z=at(c);
   return test(a,c,x,z,k-1)&&test(c,b,z,y,k-1);
 }
};

bool run(R X,R w,R q,R t){
 R y=1-(1-q)*(1-w),v=X*w/2,delta=1-w,cc=R(S/2,S/2);
 if(bias(bias(v,y,t,1),1,t,-1).l>=w.h||quick(v,w,y,t))return true;
 Envelope direct,terminal;
 for(int i:{1,-1}){
   auto [a,p]=vote({v,v,0},{y,w,0-q},t,i);
   for(int j:{1,-1}){
     auto [b,s]=vote(a,{1,y,q-1},t,j);
     s=times(p,s);
     for(int k:{1,-1}){
       auto [c,r]=fourth(b,w,t,k);
       c=tighten(c,delta);r=tighten(times(s,r),delta);
       terminal.add(r.d,c.a,c.a,GAIN);
       terminal.add(0-r.b*c.d,c.a,c.b,SLOPE);
       direct.add(r.d*(c.a-cc),c.a,cc,SECANT);
       direct.add(r.b*c.d,c.a,c.b,SECANT);
     }
   }
 }
 I a=2*v.l,h=direct.at(S);
 if(w.h<S){
   I g=old_gain(v,w,y,t);
   terminal.base=((beta(sq(y)*t)*increment(v,w,t)-R(g,g))/delta).l;
   I x=terminal.at(a);
   if(x<=0&&direct.at(a)<=0)return false;
   if(h<=0&&terminal.at(S)<=0)return false;
   for(int k:{4,5,6,3,7,2,8}){
     I c=S*k/8;
     if(c<a)continue;
     if(terminal.test(a,c,x,terminal.at(c),10)&&(c==S||direct.test(c,S,direct.at(c),h,10)))return true;
   }
 }
 return direct.test(a,S,direct.at(a),h,16);
}
using Box=std::array<R,4>;
void rec(Box b,int depth=0){
 if(++nodes>25000000||depth>80){
    printf("[FAIL] unresolved at %lld depth %d",nodes,depth);for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(run(b[0],b[1],b[2],b[3])){deep=max(deep,I(depth));return;}
 int k=0;
 const int W[]={2,4,2,1};
 for(int i=1;i<4;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;rec(b,depth+1);
 b[k]={m,h};rec(b,depth+1);
}
int main(){
 R u(0,S);rec({u,R(2*S/9,S),u,u});
 printf("[PASS] five inner %lld nodes, depth %lld\n",nodes,deep);
}
