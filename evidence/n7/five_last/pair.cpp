#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using std::min;
using std::max;
using I=long long;
using W=__int128;
constexpr I S=1LL<<26;
void check(bool b){if(!b){puts("[FAIL] arithmetic");std::exit(1);}}
I floorq(I x,I y){check(y>0);return x<0?-((-x+y-1)/y):x/y;}
I ceilq(I x,I y){return -floorq(-x,y);}
struct R{
    I l,h;
    R(int n=0):l(S*n),h(l){}
    R(I a,I b):l(a),h(b){check(l<=h);}
};
R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
R operator*(R a,R b){
    I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
    return {floorq(min(min(x,y),min(z,w)),S),ceilq(max(max(x,y),max(z,w)),S)};
}
R operator/(R a,R b){
    check(b.l>0);
    return {floorq(a.l*S,a.l>=0?b.h:b.l),ceilq(a.h*S,a.h>=0?b.l:b.h)};
}
R cut(R a,I l=0,I h=S){return {max(a.l,l),min(a.h,h)};}
R pt(I x){return {x,x};}
R half(R x){return {floorq(x.l,2),ceilq(x.h,2)};}
R den(R v,R w,R t){return 2+t*v*(w-v);}
R K(R v,R w,R t){return (w+v)/den(v,w,t);}
R P(R v,R w,R t){return (w+v)*den(v,w,t)/(4*w);}

R low(R a,R b){return {min(a.l,b.l),min(a.h,b.h)};}
R high(R a,R b){return {max(a.l,b.l),max(a.h,b.h)};}
R left(R a){return pt(a.l);}
R right(R a){return pt(a.h);}
R pos(R a){return high(0,a);}
R kpos(R u,R w,R t){
    return {K(left(u),left(w),right(t)).l,K(right(u),right(w),left(t)).h};
}
R kneg(R u,R w,R t){
    return {u.h>=w.l?0:K(0-right(u),left(w),left(t)).l,u.l>=w.h?0:K(0-left(u),right(w),right(t)).h};
}
R beta(R t){return (12-4*t+t*t)/16;}
R B(R v,R w,R t){return (w+v)*(2+t*((2*v-w)*w+v*v))/(4*den(v,w,t));}

R rat(R s,R e){
    if(s.l>=e.h)return 0;
    return {e.l<=s.h?0:max<I>(0,S-ceilq(s.h*S,e.l)),S-floorq(s.l*S,e.h)};
}
R edge(I y,R w,R e,R t){
    if(y>w.h)return w;
    R v=pt(y);
    R a={max(w.l,y),w.h};
    R r=kpos(v,a,t),s=kneg(v,a,t);
    R b=B(v,a,t),c=B(0-v,a,t);
    R p=(2+t*(a*a-3*v*v))/4;
    R a1=rat(r,e),a2=rat(s,e);
    R f=v-p*half(high(0,a2*pos(e-s)-a1*pos(e-r)))-b*a1+c*a2;
    R kap=beta(t*a*a);
    R g=v*low(1,kap*a/high(r,e));if(e.h<=r.l)g=high(g,v-3*e/8);
    R upper=low(low(a,3*v/2),v+e/8);
    R h={max(g.l,f.l),min(f.h,upper.h)};
    return {y>=w.l?min(w.l,h.l):h.l,y>=w.l?max(y,h.h):h.h};
}
R deriv(R u,R w,R e,R t){
    return {edge(u.l,w,e,t).l,edge(u.h,w,e,t).h};
}
using Box=std::array<R,5>;
bool test(Box V){
    auto [x,Y,w,e,t]=V;
    w.l=max(w.l,Y.l);Y.h=min(Y.h,w.h);e.h=min(e.h,Y.h);
    if(e.l>e.h||w.l>w.h||Y.l>Y.h)return true;
    R T=t*Y*Y;
    R d=2*(2*x-1)/(8-T*(2*x+1));
    R h=(2*x*x-1)/(2*x-1);
    R alpha=pos(((8-5*T)*h+T*(1-x)*(2*x*x*x+4*x*x-4*x-3)/(2*x-1))/(24-T*(2*x*x+7*x+2)));
    R X=right(x);
    alpha=low(alpha,pos((2*X*X-1)/(3*(2*X-1))));
    R xx=left(x);R a=2*R((xx+1/(1+xx)).l,(X+1/(1+X)).h)/(8-T*(1+x*x));
    // Control the jump at the copying threshold separately at small scale.
    if(Y.h<=S/32){
        R b=Y*d,c=Y*a;
        return (d-alpha*a).l>0 && (B(b,1,t)-alpha*(c+(1-c)/4)).l>=0 &&
            ((d-alpha*a)*R(46*S/100,46*S/100)-alpha*(c+(1-c)/4)*(2*(a-d)+R(1)/4)).l>0;
    }
    R j=d*Y,k=a*Y;
    R r=kpos(j,1,t),s=kneg(j,1,t),u=kpos(k,1,t),v=kneg(k,1,t);
    if(w.h<=v.l)return d.l>(alpha*a).h;
    if(u.h<=w.l&&kneg(u,w,t).l>=e.h)return (beta(t)*d).l>(alpha*a).h;
    // Use convexity of the continuation to keep the endpoint increments.
    R D=low(j,B(j,1,t)),C=low((1-k)/4,B(0-k,1,t));
    I p=deriv(s,w,e,t).l,q=deriv(r,w,e,t).l,g=deriv(v,w,e,t).l,l=deriv(u,w,e,t).h;
    R A=j*pt(p)+D*pos(pt(q-p))+pos(B(j,1,t)-j)*pos(pt(q-deriv(s,w,e,t).h));
    R H=k*pt(l)+C*pos(pt(l-g));
    return A.l>(alpha*H).h;
}
I n=0,depth=0,lim=3000000;
void go(Box b,int d=0){
    n++;
    if(b[1].l>b[2].h||b[3].l>b[1].h)return;
    b[1].h=min(b[1].h,b[2].h);b[2].l=max(b[2].l,b[1].l);b[3].h=min(b[3].h,b[1].h);if(b[3].h<b[3].l)return;
    if(test(b)){depth=max<I>(depth,d);return;}
    if(d>80||n>lim){
        printf("[FAIL] n%lld d%d",n,d);for(auto j:b)printf(" %.7g:%.7g",double(j.l)/S,double(j.h)/S);puts("");exit(1);
    }
    I w[5]={6,6,4,2,1};
    if(b[1].h<=S/32)w[2]=w[3]=w[4]=0;
    int j=0;
    for(int k=1;k<5;++k)if(w[k]*(b[k].h-b[k].l)>w[j]*(b[j].h-b[j].l))j=k;
    Box a=b;I mid=(b[j].l+b[j].h)/2;check(mid>b[j].l);
    a[j].h=b[j].l=mid;
    go(a,d+1);go(b,d+1);
}
int main(){
    go({R(707*S/1000,S),R(0,S),R(0,S),R(0,S),R(0,S)});
    printf("[PASS] %lld visits depth %lld\n",n,depth);
}
