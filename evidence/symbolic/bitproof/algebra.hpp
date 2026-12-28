#pragma once
// Positive polynomial certificates using homogeneous weights on products of simplices.
// Scalars are exact integers, with common denominator S. Products use the
// variance identity in the accompanying proof. All builds require -ftrapv.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <limits>
#include <string>
using std::min;
using std::max;
using Z=int64_t;
using W=__int128;
inline int n=0; constexpr int bits=35;
constexpr Z S=Z(1)<<bits;
using Vec=std::array<Z,32>;
struct Large{};
inline Z fit(W a){
    if(a>W(1)<<55 || a<-(W(1)<<55))throw Large{};
    return Z(a);
}
inline Z down(W a){return fit(a>>bits);}
inline Z up(W a){return -down(-a);}
inline Z smallest(const Vec&a){Z v=a[0];for(int i=1;i<n;i++)v=min(v,a[i]);return v;}
inline Z largest(const Vec&a){Z v=a[0];for(int i=1;i<n;i++)v=max(v,a[i]);return v;}
struct F{
    Vec l,h;
    F(int a=0){l.fill(S*a);h=l;}
    F(Z a,Z b){l.fill(a);h.fill(b);}
    F(Vec a):l(a),h(a){}
    void check()const{
        for(int i=0;i<n;i++)assert(l[i]<=h[i]);
    }
    Z low()const{check();return smallest(l);}
    Z high()const{check();return largest(h);}
};
inline F operator-(const F&a){F f;for(int i=0;i<n;i++)f.l[i]=-a.h[i],f.h[i]=-a.l[i];return f;}
inline F operator+(const F&a,const F&b){F f;for(int i=0;i<n;i++)f.l[i]=a.l[i]+b.l[i],f.h[i]=a.h[i]+b.h[i];return f;}
inline F operator-(const F&a,const F&b){return a+(-b);}
inline F operator*(int a,const F&b){
    if(a<0)return (-a)*(-b);
    F f;for(int i=0;i<n;i++)f.l[i]=a*b.l[i],f.h[i]=a*b.h[i];return f;
}
inline F operator/(const F&a,int b){
    assert(b>0 && !(b&(b-1)));
    int k=__builtin_ctz(unsigned(b));F f;
    for(int i=0;i<n;i++) f.l[i]=a.l[i]>>k,f.h[i]=-((-a.h[i])>>k);
    return f;
}
inline F either(const F&a,const F&b){F f;for(int i=0;i<n;i++)f.l[i]=min(a.l[i],b.l[i]),f.h[i]=max(a.h[i],b.h[i]);return f;}
inline F pos(F f){
    // positive part: convex upper majorant, two lower supports
    Z sum=0;for(int i=0;i<n;i++)sum+=f.l[i],f.h[i]=max(Z(0),f.h[i]);
    if(sum<0)f.l.fill(0);
    return f;
}
inline F physical(F x,Z low=0,Z high=S){
    // Replace a whole supporting polynomial, never individual coefficients.
    if(x.low()<low){Z sum=0;for(int i=0;i<n;i++)sum+=x.l[i]-low;if(sum<=0 || largest(x.l)-low < low-x.low())x.l.fill(low);}
    if(x.high()>high){Z sum=0;for(int i=0;i<n;i++)sum+=x.h[i]-high;if(sum>=0 || high-smallest(x.h) < x.high()-high)x.h.fill(high);}
    for(int i=0;i<n;i++)if(x.l[i]>x.h[i])std::swap(x.l[i],x.h[i]);
    return x;
}
inline F sq(const F&a){
    F b;
    Z m=(a.low()+a.high())/2;
    for(int i=0;i<n;i++){
        b.l[i]=down(W(m)*(2*(m<0?a.h[i]:a.l[i])-m));
        Z v=max(-a.l[i],a.h[i]);b.h[i]=up(W(v)*v);
    }
    return b;
}
inline F operator*(const F&a,const F&b){
    Z lo=a.low(),hi=a.high(),L=b.low(),H=b.high();
    if(hi<lo || H<L) throw Large{};
    F f;
    if(hi==lo||H==L){
        const F&x=hi==lo?b:a; Z r=hi==lo?lo:L;
        for(int i=0;i<n;i++){
            f.l[i]=down(W(r)*(r<0?x.h[i]:x.l[i]));
            f.h[i]=up(W(r)*(r<0?x.l[i]:x.h[i]));
        }
        return f;
    }
    Z c=(lo+hi)/2,d=(L+H)/2;
    int shift=std::clamp(__builtin_clzll(hi-lo)-__builtin_clzll(H-L),-35,35);
    // (a-c)(b-d) >= -(r(a-c)-s(b-d))^2/(4rs).
    int j=max(0,shift),k=max(0,-shift);
    if(hi-lo>(Z(1)<<(59-j)) || H-L>(Z(1)<<(59-k)))throw Large{};
    Z r=Z(1)<<j,s=Z(1)<<k;
    for(int i=0;i<n;i++){
        // bound residual at vertices by Jensen
        Z v=(a.l[i]-c)*r,V=(a.h[i]-c)*r,w=(b.l[i]-d)*s,U=(b.h[i]-d)*s;
        Z m=max(U-v,V-w),p=max(V+U,-v-w);
        W lower=W(c)*(c<0?b.h[i]:b.l[i])+W(d)*((d<0?a.h[i]:a.l[i])-c);
        W upper=W(c)*(c<0?b.l[i]:b.h[i])+W(d)*((d<0?a.l[i]:a.h[i])-c);
        f.l[i]=down(lower-((W(m)*m+(4*r*s-1))>>(2+j+k)));
        f.h[i]=up(upper+((W(p)*p+(4*r*s-1))>>(2+j+k)));
    }
    return f;
}
inline F inv(const F&a){
    Z l=a.low(),h=a.high();
    if(l<=0||h<l)throw Large{};
    Z r=fit(W(S)*S/((l+h)/2));
    Z u=up(W(r)*r);
    F b;
    for(int i=0;i<n;i++) {
        b.l[i]=2*r-up(W(u)*a.h[i]);
        b.h[i]=fit(1+(W(S)*S-1)/a.l[i]);
    }
    return b;
}
// Used only when the actual ratio is known to lie in [0,1].
inline F ratio(const F&x,const F&y){
    if(y.low()<=0)return {0,S};
    return physical(x*inv(y));
}
