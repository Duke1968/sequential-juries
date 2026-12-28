#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using std::min;
using std::max;
#define N7_EARLY_TWO_HELPERS_ONLY
#include "../early_two/verify.cpp"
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

R kp(R v,R h,R t){
    return {kplus(v.l,h.l,t.h,false),kplus(v.h,h.h,t.l,true)};
}
R km(R v,R h,R t){
    return {kminus(v.h,h.l,t.l,false),kminus(v.l,h.h,t.h,true)};
}
R prob(R v,R h,R t){
    return {p(v.l,h.h,t.l,false),p(v.h,h.l,t.h,true)};
}
using A=std::array<R,5>;
// Endpoints of unstopped score, with a separate unanimous penalty.
I score(R x,R y,R z,R e,R t,bool high){
    R a[]={x,y,z,1,e};
    I b[5]; for(int i=0;i<5;i++)b[i]=high?a[i].h:a[i].l;
    I u=high?up(b[0],4)+future(b[0]/2,t.l,b+1,4)
            :b[0]/4+missing(up(b[0],2),t.h,b+1,4);
    if(e.h<=S/2)return u;
    R v=half(x); I q=S;
    for(int i=1;i<=3;++i){
        R h=a[i];
        q=high?mul(q,p(v.l,h.h,t.l,false)):mulup(q,p(v.h,h.l,t.h,true));
        v=kp(v,h,t);
    }
    if(high)return u-mul(q,g(e.l,v.h));
    return u-(e.h>v.l?mulup(q,up((e.h-v.l)*(e.h-v.l),4*e.h)):0);
}
// Divided difference of (e-h)_+^2/e along the segment.
R dg(R p0,R z,R h,R hh,R slope){
    R a=pos(1-h/p0),b=pos(1-hh/z);
    R k=pt(S+slope.h),l=pt(min(a.l,b.l)),u=pt(max(a.h,b.h));
    R q=high(l,low(k,u));
    return q*(q-2*k);
}
// Expected squared posterior after three votes, then the fifth gain.
R cond(R u,R z,R a,R t,bool agree){
    R l=1-t*u*u,D=4*l-t*t*u*u*(a*a-u*u),F=4*l-t*t*u*u*(z*z-u*u);
    R ans=4*l*l*l*(a+z)/(D*F);
    for(int i:{1,-1}){
        R v=i*u,r=i>0?kp(u,z,t):km(u,z,t),rp=i>0?kp(u,a,t):km(u,a,t);
        R Ap=i>0?prob(u,a,t):1-prob(u,a,t);
        R dA=(0-v)*(2-t*(v*v+z*a))/(4*z*a);
        R dr=2*l/(den(v,z,t)*den(v,a,t));
        for(int j:{1,-1}){
            if(agree&&i==1&&j==1)continue;
            R h=j>0?kp(r,1,t):km(r,1,t),hp=j>0?kp(rp,1,t):km(rp,1,t);
            if(a.h<=h.l&&z.h<=hp.l)continue;
            R b=j>0?prob(r,1,t):1-prob(r,1,t),bp=j>0?prob(rp,1,t):1-prob(rp,1,t);
            R V=j*r,U=j*rp;
            R db=(2+t*(1-V*V-V*U-U*U))*j*dr/4;
            R dh=(1-h*t*(1-V-U))*j*dr/den(U,1,t);
            R gain=pos(a-h)*pos(1-h/a);
            ans=ans+(dA*b+Ap*db)*gain+Ap*bp*dg(a,z,h,hp,dh);
        }
    }
    return ans;
}
bool positive(R x,R y,R z,R a,R t){
    // Small z is covered by the direct comparisons.
    if(z.l<S/4)return false;
    R v=half(x),P=prob(v,y,t);
    // Here v<=y/2, even when interval endpoints do not show it.
    if(y.l<=v.h)P.h=min(P.h,27*S/32);
    R u=kp(v,y,t),s=km(v,y,t);
    R L=cond(u,z,a,t,true),H=cond(s,z,a,t,false);
    I b=L.l>H.l?P.l:P.h;
    return b*L.l+(S-b)*H.l>0;
}
I n=0,dmax=0,ok=0,lim=110000000;
void visit(A b,int dep=0){
    for(int i=1;i<=3;i++)b[i].l=max(b[i].l,b[i-1].l);
    for(int i=2;i>=0;i--)b[i].h=min(b[i].h,b[i+1].h);
    for(int i=0;i<4;i++)if(b[i].h<b[i].l)return;
    auto [x,y,z,a,t]=b;
    ++n;dmax=max<I>(dmax,dep);
    I upper=score(x,y,z,a,t,true);
    if(score(y,z,a,x,t,false)>upper || score(x,y,a,z,t,false)>upper || score(x,z,a,y,t,false)>upper)return;
    if(positive(x,y,z,a,t)){++ok;return;}
    if(n>=lim||dep>=75){
        printf("[FAIL] %lld d%lld ok%lld",n,dmax,ok);
        for(R v:b)printf(" %.6f:%.6f",double(v.l)/S,double(v.h)/S);
        puts("");exit(1);
    }
    I w[5]={2,3,5,6,1};
    int j=0;
    for(int i=1;i<=4;i++)if(w[i]*(b[i].h-b[i].l)>w[j]*(b[j].h-b[j].l))j=i;
    A c=b; I mid=(b[j].l+b[j].h)/2;check(mid>b[j].l);
    b[j].h=c[j].l=mid;
    visit(b,dep+1);visit(c,dep+1);
}
int main(){
    R v(0,S);
    visit({v,v,v,R(8*S/13,S),v});
    printf("[PASS] fifth rank exclusion, %lld visits depth %lld secant %lld\n",n,dmax,ok);
}
