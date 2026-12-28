#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main earlier_fifth
#include "../five_positions/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
using Box=std::array<R,4>;
R monotoneSquare(R a){return sq(plus(a))+sq(plus(0-a));}
R Beta(R a){return (12-4*a+sq(a))/16;}
// H = added squared moment
R increment(R v,R b,R t){
 if(v.l>=b.h)return 0;
 R a=t*sq(v);
 return plus(sq(b)-sq(v))*sq(1-a)/(sq(2-a)-a*t*sq(b));
}
I mixup(R p,I a,I b){return -mixlo(p,-a,-b);}
// Case 1/8 <= w <= 7/8. The terminal positive-part term is
// bounded from below on the new tree, from above on the old tree.
struct Input{
 R w,x,y,t;
 I upper(R v){
   R p=prob(v,1,t,1);
   auto cost=[&](int sign){
       R u=left(bias(v,1,t,sign));
       return (sq(plus(right(w)-u))+increment(u,right(w),left(t))).h;
   };
   return mixup(p,cost(1),cost(-1));
 }
 I old(){
   R v=x/2;
   return mixup(prob(v,y,t,1),upper(bias(v,y,t,1)),upper(bias(v,y,t,-1)));
 }
 I gain(R v){
   auto cost=[&](int sign){return sq(plus(left(w)-right(bias(v,1,t,sign)))).l;};
   return mixlo(prob(v,1,t,1),cost(1),cost(-1));
 }
 I inner(R v){
    return mixlo(prob(v,y,t,1),gain(bias(v,y,t,1)),gain(bias(v,y,t,-1)));
 }
 bool low(){
   R W=left(w),T=right(t),X=right(x),Y=right(y);
   R base=W*sq(W)*Beta(T*sq(X))*Beta(T*sq(Y))/4;
   I a=old();
   if(base.l>a)return true;
   R m=bias(w/2,x,t,1),n=bias(w/2,x,t,-1),p=prob(w/2,x,t,1);
   I b=mixlo(p,inner(m),inner(n));
   if(base.l+b>a)return true;
   R U=left(t)*sq(left(x))/4;
   R beta=Beta(T*sq(Y))+9*U/32;
   I vb=mixlo(p,monotoneSquare(sq(m)-sq(x/2)).l,monotoneSquare(sq(n)-sq(x/2)).l);
   R l=(W*((Beta(T*sq(X))+9*left(t)*sq(W)/256)*beta*sq(W)/4+9*left(t)*R(vb,vb)/64));
   return l.l+b>a;
 }
};

// Case 7/8 <= w <= 1. Exact secants for the four-observation moment.
// Affine coefficients describe changes from the old to the new order.
struct Path { R a,b; }; // old and new
struct Result {R old,now,A,B,C,E;}; // dF=A dv+B dh2+C dh3+E dh4
R mean(R u,R v){return (u+v)/2;}
R blend(R p,R a,R b){return R(mixlo(p,a.l,b.l),mixup(p,a.h,b.h));}
struct Solver {
 R w,x,y,t;
 R den(R q,R b){return 4*(1-q)-q*(t*b-q);}
 R mom(R v,R h,R T){return sq(v)+increment(v,h,T);}
 // Secant of M_1 across two squared priors.
 R slope(R q,R r){
    R z=t*q,g=t*r;
    return (12-4*t+sq(t)-(8+t)*(z+g)+(5+4*t)*z*g)/(den(z,1)*den(g,1));
 }
 R ability(R u){R q=t*u;return 4*sq(1-q)*(1-q)/(den(q,1)*den(q,sq(w)));}
 R terminal(R v,R h){return R(mom(left(v),left(h),right(t)).l,mom(right(v),right(h),left(t)).h);}
 Result last(Path v){
    R a=sq(v.a),b=sq(v.b);
    R l=slope(left(a),left(b)),u=slope(right(a),right(b));
    R A=R(max(9*S/16,l.l),min(S,u.h))*(v.a+v.b);
    R E=R(ability(right(a)).l,ability(left(a)).h)*(1+w);
    return {terminal(v.a,w),terminal(v.b,1),A,0,0,E};
 }
 Result step(Path v,int j){
    if(j==4)return last(v);
    Path h=j==2?Path{y,x}:Path{1,y};
    auto mag=[&](int s){
       Path z{bias(v.a,h.a,t,s),bias(v.b,h.b,t,s)};
       R V=s*mean(v.a,v.b),H=mean(h.a,h.b),k=mean(z.a,z.b);
       R den=mean(D(s*v.a,h.a,t),D(s*v.b,h.b,t));
       R a=s*(1-k*t*(H-2*V))/den;
       R b=(1-k*t*V)/den;
       Result l=step(z,j+1);
       if(j==2)l.B=l.A*b;else l.C=l.A*b;
       l.A=l.A*a;
       return l;
    };
    R p0=prob(v.a,h.a,t,1),p1=prob(v.b,h.b,t,1),p=mean(p0,p1);
    R V=mean(v.a,v.b),H=mean(h.a,h.b);
    R pv=(t*H+(2-t*(sq(v.a)+v.a*v.b+sq(v.b)))*H/(h.a*h.b))/4;
    R ph=(t*V-mean(v.a*(2-t*sq(v.a)),v.b*(2-t*sq(v.b)))/(h.a*h.b))/4;
    Result a=mag(1),b=mag(-1);
    R diff=mean(a.old-b.old,a.now-b.now);
    Result out{blend(p0,a.old,b.old),blend(p1,a.now,b.now),blend(p,a.A,b.A)+pv*diff,
       blend(p,a.B,b.B),blend(p,a.C,b.C),blend(p,a.E,b.E)};
    if(j==2)out.B=out.B+ph*diff;else out.C=out.C+ph*diff;
    return out;
 }
 bool yes(){
    if(t.h>3*S/4 && t.l<S/2)return false;
    check(w.l>=7*S/8);
    Result c=step({x/2,w/2},2);
    R a=c.A/2,b=c.B,d=c.C;
    I hi=max({a.h,b.h,d.h});
    R q=R(S/2,S/2);
    for(int j=0;j<3;j++)q=bias(q,1,t,1);
    R excess=plus(q-left(w));
    I loss=w.l==S?0:up(excess.h*excess.h,S-w.l);
    if(c.E.l>hi+loss)return true;
    R r=(c.E-R(loss,loss))*(1-w) - a*plus(x-w)-b*plus(y-x)-d*(1-y);
    return r.l>0;
 }
};

bool ok(Box b,bool high){
 for(int j=1;j<=2;++j){
    if(b[j-1].l>b[j].h)return true;
    b[j].l=max(b[j].l,b[j-1].l);
 }
 for(int j=1;j>=0;--j)b[j].h=min(b[j].h,b[j+1].h);
 if(high)return Solver{b[0],b[1],b[2],b[3]}.yes();
 return Input{b[0],b[1],b[2],b[3]}.low();
}
void visit(Box b,bool high,int dep=0){
 ++nodes;
 if(ok(b,high)){leaves++;deep=max<I>(deep,dep);return;}
 if(dep>60||nodes>1000000){
    printf("[FAIL] n%lld d%d ",nodes,dep);
    for(auto x:b)printf("%.6f..%.6f ",double(x.l)/S,double(x.h)/S);
    puts("");exit(1);
 }
 int k=0;
 const int small[]={6,2,3,1},large[]={5,5,5,2};
 const int *w=high?large:small;
 for(int j=1;j<=3;j++)if((b[j].h-b[j].l)*w[j]>(b[k].h-b[k].l)*w[k])k=j;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 auto a=b;a[k].h=b[k].l=m;
 visit(a,high,dep+1);visit(b,high,dep+1);
}
int main(){
 for(int i=2;i<14;i++)
    visit({R(i*S/16,(i+1)*S/16),R(i*S/16,S),R(i*S/16,S),R(0,S)},false);
 printf("[PASS] low rotation %lld leaves depth %lld\n",leaves,deep);
 nodes=leaves=deep=0;
 visit({R(7*S/8,S),R(7*S/8,S),R(7*S/8,S),R(0,S)},true);
 printf("[PASS] high rotation %lld leaves depth %lld\n",leaves,deep);
 return 0;
}
