// Directed fixed-point proof of the vote-six derivative bound.
// Scale S, integer numerators, no floating point. Compile with -ftrapv.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>

using I=long long;
using Box=std::array<I,7>;
using std::min;
using std::max;
constexpr I S=1LL<<24;
void guard(bool ok) {
    if(!ok) { std::puts("[FAIL] arithmetic or subdivision guard"); std::exit(1); }
}
I down(I n,I d) { guard(d>0); return n/d-(n%d<0); }
I up(I n,I d) { return -down(-n,d); }
struct R {
    I l,h;
    R(I n):l(n),h(n) {}
    R(I lo,I hi):l(lo),h(hi) {guard(lo<=hi);}
};
R operator+(R a,R b){return R(a.l+b.l,a.h+b.h);}
R operator-(R a){return R(-a.h,-a.l);}
R operator-(R a,R b){return a+(-b);}
R operator*(R a,R b){
    I m=a.l*b.l,n=a.l*b.h,u=a.h*b.l,v=a.h*b.h;
    return R(down(min({m,n,u,v}),S),up(max({m,n,u,v}),S));
}
R operator/(R a,R b){
    guard(b.l>0);
    return R(down(a.l*S,a.l>=0?b.h:b.l),up(a.h*S,a.h>=0?b.l:b.h));
}
R sq(R a){return a*a;}
R half(R a){return a/(2*S);}
R sign(int e,R a){return e>0?a:-a;}
R unit(R a){return R(max(I(0),a.l),min(S,a.h));}
R D(R v,R w,R t){return 2*S+t*v*(w-v);}
R P(R v,R w,R t){return (w+v)*D(v,w,t)/(4*S*w);}
R K(R v,R w,R t){return (w+v)/D(v,w,t);}

// Here q is nonnegative. Use monotonicity in q before changing w and t.
R kval(R q,R w,R t,int e){
    if(e>0) return R(K(q.l,w.l,t.h).l,K(q.h,w.h,t.l).h);
    return R(q.h>=w.l?0:K(-q.h,w.l,t.l).l,K(-q.l,w.h,t.h).h);
}
R prob(R q,R w,R t,int e){
    R p=unit(R(P(q.l,w.h,t.l).l,q.h>=w.l?S:P(q.h,w.l,t.h).h));
    return e>0?p:S-p;
}
R pv(R v,R w,R t){return (2*S+t*(sq(w)-3*S*sq(v)))/(4*S*w);}
R kv(R v,R w,R t){
    return S/2+(t*(3*S*sq(v)-sq(w))-half(sq(t*v*(w-v))))/sq(D(v,w,t));
}
I peak(R z){
    // Maximum of z(1-z^2) over a subinterval of [0,1].
    if(3*z.l*z.l<=S*S && 3*z.h*z.h>=S*S) return up(385*S,1000);
    R a=3*z.l*z.l>S*S?z.l:z.h;
    return (a*(S-sq(a))).h;
}

I cost(const Box& lo,const Box& hi){
    // beta=d/c. Last voter changes at speed -1 in physical normalized units.
    R x(lo[0],hi[0]),y(lo[1],hi[1]),c(lo[2],hi[2]),beta(lo[3],hi[3]);
    R t(lo[4],hi[4]),C(lo[5],hi[5]),X=half(x),theta=t*sq(c);
    R Z(lo[6],hi[6]);
    I total=0;
    for(int e:{1,-1}){
        R v=kval(X,y,t,e),vx=sign(e,half(kv(sign(e,X),y,t)));
        R P2=prob(X,y,t,e),P2x=sign(e,half(pv(X,y,t)));
        for(int s:{1,-1}){
            R u=kval(v,Z,t,s),ux=kv(sign(s,v),Z,t)*sign(s,vx);
            R P3=prob(v,Z,t,s),P3x=pv(v,Z,t)*sign(s,vx);
            R p=P2*P3,px=P2x*P3+P2*P3x;
            R k=kval(u,C,t,-1);
            if(k.l>=c.h)continue;
            k.h=min(k.h,c.h);
            R a=unit(k/c),kappa=kv(-u,C,t);
            kappa=R(max(I(0),kappa.l),min(S/2,kappa.h));
            R h=sq(half(D(-u,C,t))),A=p*a*h;
            R B=(2*S+t*(sq(C)-3*S*sq(u)))/(4*S);
            R cAx=k*h*px-p*ux*B;
            R G=(2*S+t*(sq(c)-3*S*sq(k)))/(4*S);
            for(int w:{1,-1}){
                if(e==1 && w!=s)continue;  // a majority has stopped observation
                R Y=kval(a,S,theta,w);
                if(Y.l>=beta.h)continue;
                R z(down(Y.l*S,beta.h),beta.l?min(S,up(Y.h*S,beta.l)):S);
                R J=prob(a,S,theta,w),kv1=kv(sign(w,a),S,theta);
                R L=sign(-w,ux*kappa),delta=0,main=0;
                if(w==1){
                    delta=J/R(max(beta.l,Y.l),beta.h);
                    main=A*delta*(S-sq(z));
                }else{
                    R factor=sq(half(D(-a,S,theta)));
                    delta=factor*z;  // eliminates division by beta near zero
                    main=A*factor*peak(z);
                }
                R rest=2*S*A*delta*(S-z)*kv1*L-(cAx*J+A*G*L)*sq(S-z);
                total+=max(I(0),main.h+rest.h);
            }
        }
    }
    return total;
}
I leaves=0;
int deepest=0;
void visit(Box lo,Box hi,int depth=0){
    lo[2]=max(lo[0],lo[2]);
    lo[6]=max(lo[6],lo[1]);
    hi[1]=min(hi[1],hi[6]);
    hi[0]=min(hi[0],hi[2]);
    if((__int128)lo[4]*lo[5]*lo[5]>(__int128)S*S*S)return;
    for(int i=0;i<7;++i) if(lo[i]>hi[i])return;
    if(1000*cost(lo,hi)<227*S){
        ++leaves;deepest=max(depth,deepest);return;
    }
    constexpr I weights[]={4,5,10,8,25,6,6};
    int axis=-1;I best=0;
    for(int j=0;j<7;++j){
        I size=(hi[j]-lo[j])*weights[j];
        if(size>best){best=size;axis=j;}
    }
    guard(axis>=0 && depth<120);
    I mid=(lo[axis]+hi[axis])/2;
    guard(lo[axis]<mid && mid<hi[axis]);
    Box right=lo,left=hi; right[axis]=left[axis]=mid;
    visit(lo,left,depth+1);
    visit(right,hi,depth+1);
}
int main(){
    visit({0,S/2,9*S/16,0,0,2*S,S},{S,S,S,S,S/4,23*S/8,S});
    visit({0,S/2,S,0,0,2*S,S/2},{S,S,S,S,S/4,23*S/8,S});
    std::printf("[PASS] sixth gain derivative cost below .227d on %lld boxes, depth %d\n",leaves,deepest);
}
