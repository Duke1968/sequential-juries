#pragma once
#include "model.hpp"
struct State{F p,u,m;};
inline State state(const Args& a){
    auto [x,y,one,z,w,t]=a;
    F v=x/2,k=t*v,r=ratio(v,y);
    F D=2+k*(y-v),E=2-k*(y+v);
    return {physical((1+r)*D/4,S/2,27*S/32),physical((y+v)*inv(D),0,3*S/4),physical((y-v)*inv(E),0,S/2)};
}
struct Difference {F b,p,u,m; };
// Exact divided differences for the baseline, agreement mass and both biases.
inline Difference diff(const Args& a,const Args& b,bool first){
    auto [x,y,one,za,wa,t]=a;
    auto [X,Y,unit,zb,wb,T]=b;
    F v=x/2,V=X/2;
    F L=inv(sq(8-t*sq(x))-4*sq(t*x*y));
    F K=inv(sq(8-t*sq(X))-4*sq(t*X*Y));
    F U=inv(2+t*v*(y-v))*inv(2+t*V*(Y-V));
    F M=inv(2-t*v*(y+v))*inv(2-t*V*(Y+V));
    if(first){
        F i=t*sq(x),j=t*sq(X),k=t*sq(y);
        F d=192-64*k+16*sq(k)-(32+4*k)*(i+j)+(5+4*k)*i*j;
        return {(x+X)*d*L*K,(2+t*(sq(y)-sq(v)-v*V-sq(V)))*inv(y)/8,
                (2-t*(sq(y)-y*(v+V)-v*V))*U/2,-(2-t*(sq(y)+y*(v+V)-v*V))*M/2};
    }
    F h=4-t*sq(x),g=2*(1-t*sq(v));
    return {4*(y+Y)*sq(h)*h*L*K,-ratio(v,y)*(2-t*(sq(v)+y*Y))*inv(Y)/4,g*U,g*M};
}
struct Jump{F m,k,z,w;};
struct Branch{F m,k,z,w,P,A,D;};
inline Branch branch(F p,F v,F z,F w,F t){
    F D=2+t*v*(1-v);
    F A=physical((1+v)*D/4,0,S);
    F k=physical((1+v)*inv(D),S/8,3*S/4);
    return {p*A,k,z,w,p,A,D};
}
inline Jump direction(Branch a,Branch b,F v,F V,F dp,F dv,F t,int dz,int dw){
    F dm=dp*a.A+b.P*dv*(2+t*(1-sq(v)-sq(V)-v*V))/4;
    F dk=dv*(2-t*(1-v-V-v*V))*inv(a.D)*inv(b.D);
    return {dm,dk,dz,dw};
}
// Lower support for one mass-weighted continuation divided difference.
inline F term(Branch a,Branch b,Jump d,int s,F t){
    if((a.z-a.k).high()<=0)return {};
    F r=capped(a.k,a.z),R=capped(b.k,b.z);
    F f=gain(a.z,a.k);
    // The secant of g is exact when both fourth votes are informative.
    F e=((1-r*R)*d.z-(2-r-R)*d.k)/4;
    if((a.z-a.k).low()<0) e=((1-sq(r))*d.z-2*(1-r)*d.k)/4;
    F A=a.z-s*a.k,D=2-s*t*a.k*(a.z+s*a.k),B=a.w*D;
    if((B-A).high()>0&&a.w.high()>0){
        F q=1-s*r,Q=s==1?1-R:1+b.k*inv(b.z);
        F C=s==1?pos(A):A;
        F H=gain(B,C);
        F h=B.low()>0?physical(pos(B-C)*inv(B)):F(0,S);
        F dD=-t*(s*a.k*d.z+(s*b.z+a.k+b.k)*d.k);
        F dB=d.w*D+b.w*dD;
        F dA=d.z-s*d.k;
        // Below the actual quotient when s=1 and the new fourth voter copies.
        F dQ=s*(r*d.z-d.k)*inv(b.z);
        F gainD=physical(h*(2-h))*dB/4-h*dA/2;
        F e5=(Q*gainD+H*dQ)/4;
        // When the old fourth voter copies we can always retain zero.
        if(s==1&&(a.z-a.k).low()<0)e5=either(0,e5);
        f=f+q*H/4;
        e=e+e5;
    }
    return d.m*f+b.m*e;
}
inline F secant(Args a,Args b,bool first,int dz,int dw){
    State h=state(a),g=state(b);
    Difference d=diff(a,b,first);
    F t=a[5];
    auto piece=[&](int j){
        int e=(j==0?1:-1);
        F p=j==0?h.p:1-h.p,P=j==0?g.p:1-g.p;
        F v=j==0?-h.u:j==1?-h.m:h.m;
        F V=j==0?-g.u:j==1?-g.m:g.m;
        F dv=j==0?-d.u:j==1?-d.m:d.m;
        Branch A=branch(p,v,a[3],a[4],t),B=branch(P,V,b[3],b[4],t);
        Jump l=direction(A,B,v,V,e*d.p,dv,t,dz,dw);
        return term(A,B,l,-e,t);
    };
    return d.b+piece(0)+piece(1)+piece(2);
}
inline F merit(const Args& a){
    auto [x,y,one,z,w,t]=a;
    State stateA=state(a);
    auto f=[&](F v,int s){
        auto b=branch(1,v,z,w,t);
        if((z-b.k).high()<=0)return F();
        F k=b.k,A=z-s*k,D=2-s*t*k*(z+s*k),B=w*D;
        F r=capped(k,z);
        return b.m*(gain(z,k)+(1-s*r)*gain(B,s==1?pos(A):A)/4);
    };
    F h=f(-stateA.u,-1),g=f(-stateA.m,1)+f(stateA.m,1);
    return base(x,y,t)+mix(stateA.p,h,g);
}
