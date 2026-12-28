// Independent active inversion loss bound. Compile -std=c++17 -O3 -ftrapv.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
using Z=int64_t;
using H=__int128_t;
constexpr Z S=Z(1)<<32;
static void need(bool ok){if(!ok){std::puts("[FAIL] invalid enclosure or unresolved leaf"); std::exit(1);}}
static Z bounded(H n){need(-(H(1)<<60)<n && n<(H(1)<<60));return Z(n);}
static Z fl(H a,Z b){need(b>0);return bounded(a>=0?a/b:-((-a+b-1)/b));}
struct I{
    Z lo,hi;
    I(Z v=0):lo(bounded(H(v)*S)),hi(lo){}
    I(Z a,Z b):lo(bounded(a)),hi(bounded(b)){need(a<=b);}
};
static I operator+(I a,I b){return {a.lo+b.lo,a.hi+b.hi};}
static I operator-(I a,I b){return {a.lo-b.hi,a.hi-b.lo};}
static I operator*(I a,I b){
    auto v={H(a.lo)*b.lo,H(a.lo)*b.hi,H(a.hi)*b.lo,H(a.hi)*b.hi};
    return {fl(*std::min_element(v.begin(),v.end()),S),-fl(-*std::max_element(v.begin(),v.end()),S)};
}
static I operator/(I a,I b){
    need(b.lo>0);
    auto lower=[&](Z x){return std::min(fl(H(x)*S,b.lo),fl(H(x)*S,b.hi));};
    return {lower(a.lo),-lower(-a.hi)};
}
static I pos(I a){return {std::max(a.lo,Z(0)),std::max(a.hi,Z(0))};}
static I cap(I x,I y){return {std::min(x.lo,y.lo),std::min(x.hi,y.hi)};}
static I sq(I a){return pos(a*a);}
static I D(I u,I b,I t){return 2+t*u*(b-u);}
static I K(I u,I b,I t){return (b+u)/D(u,b,t);}
static I P(I u,I b,I t){return (b+u)*D(u,b,t)/(4*b);}
static I Kp(I u,I v,I b,I t){
    return (2-t*(b*(b-u-v)-u*v))/(D(u,b,t)*D(v,b,t));
}
static I Ka(I u,I w,I t){return (2-2*t*sq(u))/(D(u,1,t)*D(u,w,t));}
static I Pp(I u,I v,I b,I t){return (2+t*(sq(b)-sq(u)-u*v-sq(v)))/(4*b);}
static I Pa(I u,I w,I t){return u*(t*(w+sq(u))-2)/(4*w);}
struct Data{
    I a,b,ds,p,q,dp,k,l,dk,L,N,dL;
    Data(I v,I w,I y,I t,I C,int sign){
        I T=t*sq(y),r=sign*K(v,1,T),f=sign*K(v,w,T);
        I diff=sign*Ka(v,w,T);
        a=y*K(r,w,T); b=y*K(f,1,T);
        // Vary the prior at w, then vary w at the new prior.
        ds=y*pos(Ka(f,w,T)-diff*Kp(r,f,w,T));
        I old=P(v,1,T),fresh=P(v,w,T);
        p=old*P(r,w,T); q=fresh*P(f,1,T);
        dp=old*(Pp(r,f,w,T)*diff-Pa(f,w,T))+Pa(v,w,T)*P(f,1,T);
        if(sign==1)dp=cap(pos(dp),(1+w)/(8*w));
        k=K(0-a,C,t); l=K(0-b,C,t);
        dk=ds*Kp(0-a,0-b,C,t);
        I Wb=(C-b)*D(0-b,C,t);
        L=p*(C-a)*D(0-a,C,t); N=q*Wb;
        dL=dp*Wb+p*ds*(2+t*(sq(C)-sq(a)-a*b-sq(b)));
    }
    I hinge(I u)const{return dL*(u-l)-L*dk;}
};
static I unanimity(const Data&A,I c,I t){
    if(c.hi<=A.k.lo)return 0;
    I x(std::max(c.lo,A.k.lo),c.hi);
    I j=A.l,i=A.k,r=K(i,x,t);
    I g=pos(1-r), dN=A.dL*P(j,x,t)+A.L*A.dk*Pp(i,j,x,t);
    I edge=A.dL*sq(pos(x-j))-A.L*A.dk*(pos(x-i)+pos(x-j));
    I diff=dN*g-A.N*P(j,x,t)*A.dk*Kp(i,j,x,t)*3/2;
    return pos(edge/(4*x)+pos(diff)*g*(4+sq(1+t))/16);
}
static I tied(const Data&B,const Data&E,I w,I t){
    if(B.k.lo>=S)return 0;
    Z high=0;
    if(E.l.hi>=B.k.lo)high=std::max(high,B.hinge(cap(1,E.l)).hi);
    if(E.l.lo<S){
        Z h=E.hinge(1).hi;
        if(E.k.hi>S){
            Z only=w.hi==S?0:((0-E.N)*pos(1-E.l)/(1-w)).hi;
            h=std::max(h,only);
        }
        high=std::max(high,B.hinge(1).hi+h);
    }
    I b=cap(1,B.k);
    return I(0,high)*(I(1)/2-3*b*(2+b-t)/32);
}
using Cell=std::array<I,6>;
static Z visits=0,pass=0,cut=0,minimum=S;
static int deepest=0;
static void search(Cell box,int depth=0){
    need(++visits<30000000 && depth<86);
    deepest=std::max(depth,deepest);
    auto &[v,w,y,t,C,c]=box;
    t.hi=std::min(t.hi,(1/sq(C)).hi);
    if(t.hi<t.lo){cut++;return;}
    w.lo=std::max(w.lo,K(v,1,t*sq(y)).lo);
    if(w.hi<w.lo){cut++;return;}
    I base=3*(2-3*t*sq(y))*(1+w)*sq(y)/100;
    Data A(v,w,y,t,C,1),B(0-v,w,y,t,C,1),E(0-v,w,y,t,C,-1);
    I bound=base-unanimity(A,c,t)-tied(B,E,w,t);
    if(bound.lo>0){++pass;minimum=std::min(minimum,bound.lo);return;}
    int weights[]={8,7,5,9,5,4};
    int k=0;
    for(int i=1;i<6;++i)
        if((box[i].hi-box[i].lo)*weights[i]>(box[k].hi-box[k].lo)*weights[k])k=i;
    Z mid=(box[k].hi+box[k].lo)/2;
    need(box[k].lo<mid);
    Cell other=box; other[k].lo=mid;box[k].hi=mid;
    search(other,depth+1);search(box,depth+1);
}
int main(){
    search({I(0,S/2),I(S/2,S),I(11*S/20,S),I(0,S/4),I(2*S,5*S/2),I(9*S/16,S)});
    need(visits+1==2*(pass+cut));
    std::printf("[PASS] active middle, %lld visits, %lld proved, %lld infeasible, depth %d, lower gap %lld/2^32\n",
        (long long)visits,(long long)pass,(long long)cut,deepest,(long long)minimum);
}
