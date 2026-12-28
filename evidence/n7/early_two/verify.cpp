// Proof by rational inequalities. No floating-point operations.
// Endpoints are multiples of 1/S. Build with signed overflow traps.
// Box order q,r,s,C,t,d,e. The descending weak ranks are 1,q,r,s,d,e.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using Box=std::array<I,7>;
using std::max;
using std::min;
constexpr I S=1LL<<26;
void check(bool ok) {
    if(!ok) { std::puts("[FAIL] early-position certificate, arithmetic or subdivision guard"); std::exit(1); }
}
I down(I n,I d){check(n>=0&&d>0); return n/d;}
I up(I n,I d){check(n>=0&&d>0); return (n+d-1)/d;}
I mul(I a,I b){return down(a*b,S);}
I mulup(I a,I b){return up(a*b,S);}
I kplus(I v,I h,I t,bool high) {
    check(v<=h);
    if(high) return up((h+v)*S,2*S+mul(t,mul(v,h-v)));
    return down((h+v)*S,2*S+mulup(t,mulup(v,h-v)));
}
I kminus(I v,I h,I t,bool high) {
    if(v>=h)return 0;
    if(high)return up((h-v)*S,2*S-mulup(t,mulup(v,h+v)));
    return down((h-v)*S,2*S-mul(t,mul(v,h+v)));
}
I p(I v,I h,I t,bool high) {
    if(v>=h)return S;
    if(high)return min(S,up((h+v)*(2*S+mulup(t,mulup(v,h-v))),4*h));
    return down((h+v)*(2*S+mul(t,mul(v,h-v))),4*h);
}
I g(I h,I v) {return h<=v?0:down((h-v)*(h-v),4*h);}

// Lower bound on second moment after one observation
I H(I v,I w,I t){
    I a=mul(w,w);
    if(a<=v)return v;
    I b=S-mulup(t,v);
    I d=2*S-mul(t,v);
    return v+down((a-v)*mul(b,b),mulup(d,d)-mul(mul(t,t),mul(v,a)));
}
I base(I r,I q,I t){
    if(!q)return S/4;
    I v=r/2,V=up(r,2);
    I z=kplus(v,q,t,false),w=kminus(V,q,t,false);
    I P=p(v,q,t,false);
    return mul(P,H(mul(z,z),S,t))+mul(S-P,H(mul(w,w),S,t));
}
// ADO lower bounds. The current favorite leads iff the fifth vote broke a tie.
I sixth(I w,I W,const Box&a,const Box&b,bool leader){
    I d=a[5],D=b[5],s=a[4],t=b[4],e=a[6];
    if(W>=d)return 0;
    if(leader)return g(d,W)+mul(S-p(W,d,t,true),g(e,kminus(w,D,t,true)));
    return g(d,W)+mul(p(w,D,s,false),g(e,kplus(W,D,s,true)));
}
// sign=0 allows both fifth-vote directions, otherwise only the given sign.
I after(I k,I K,const Box&a,const Box&b,int sign){
    I z=a[2],Z=b[2],s=a[4],t=b[4];
    if(K>=z)return 0;
    I gain=g(z,K);
    if(sign>=0) gain+=mul(p(k,Z,s,false),sixth(kplus(k,z,t,false),kplus(K,Z,s,true),a,b,sign==0));
    if(sign<=0) gain+=mul(S-p(K,z,t,true),sixth(kminus(K,z,s,false),kminus(k,Z,t,true),a,b,sign==0));
    return gain;
}
I extra(const Box &a,const Box &b){
    I y=a[0],Y=b[0],x=a[1],X=b[1],z=a[2],C=a[3],E=b[3],s=a[4],t=b[4];
    if(z==0)return 0;
    I sum=0;
    for(int i:{1,-1}){
        I A=i<0?S-p(up(X,2),y,t,true):p(x/2,Y,s,false);
        if(!A)continue;
        I v=i<0?kminus(up(X,2),y,s,false):kplus(x/2,y,t,false);
        I V=i<0?kminus(x/2,Y,t,true):kplus(up(X,2),Y,s,true);
        for(int j:{1,-1}){
            I B=j<0?S-p(V,S,t,true):p(v,S,s,false);
            I u=j<0?kminus(V,S,s,false):kplus(v,S,t,false);
            I U=j<0?kminus(v,S,t,true):kplus(V,S,s,true);
            I K=kminus(u,E,t,true);
            I W=mul(C-U,2*S-mulup(t,mulup(U,E+U)));
            I gain=mul(W,after(kminus(U,C,s,false),K,a,b,i<0?0:j));
            if(i<0||j<0){
                I R=kplus(U,E,s,true);
                gain+=mul(mul(C+u,2*S+mul(s,mul(u,C-U))),after(kplus(u,C,t,false),R,a,b,i<0?-1:0));
            }
            sum+=mul(mul(A,B),gain);
        }
    }
    return sum;
}
// Unstopped future gain. Round posterior magnitudes down to bound gains above.
I future(I v,I t,const I* tail,int n){
    while(n && v>=*tail){++tail;--n;}
    if(n==0)return 0;
    I w=*tail;
    I gain=up((w-v)*(w-v),4*w);
    if(n==1)return gain;
    I A=future(kplus(v,w,t,false),t,tail+1,n-1);
    I B=future(kminus(v,w,t,false),t,tail+1,n-1);
    I P=p(v,w,t,A>B);
    return gain+up(P*A+(S-P)*B,S);
}

// Reverse rounding to bound the unasked gains from below.
I missing(I v,I t,const I* tail,int n){
    while(n && v>=*tail){++tail;--n;}
    if(n==0)return 0;
    I w=*tail;
    I gain=g(w,v);
    if(n==1)return gain;
    I A=missing(kplus(v,w,t,true),t,tail+1,n-1);
    I B=missing(kminus(v,w,t,true),t,tail+1,n-1);
    I P=p(v,w,t,A<B);
    return gain+down(P*A+(S-P)*B,S);
}
// Correction for paths ending at four unanimous ballots.
I unanimous(const Box& a,const Box& b,int idx,I v){
    I C=a[3],E=b[3],s=a[4],t=b[4],e=a[6];
    I l=C/2,h=up(E,2),weight=4*C;
    if(idx){
        I x=(idx==1?S:idx==2?a[0]:idx==3?a[1]:idx==4?a[2]:idx==5?a[5]:a[6])/2;
        weight=mul(C+x,2*S+mul(s,mul(x,C-v)));
        l=kplus(x,C,t,false);h=kplus(v,E,s,true);
    }
    for(int j=(idx?2:1);j<4;j++){
        if(h>=a[2])return 0;
        weight=mul(weight,p(l,S,s,false));
        h=kplus(h,S,s,true);
        if(l<e)l=kplus(l,e,t,false);
    }
    if(h>=a[2])return 0;
    I T[3]={a[2],a[5],a[6]};
    I least=S;
    do{least=min(least,missing(h,t,T,3));}while(std::prev_permutation(T,T+3));
    return mul(weight,least);
}
I nodes=0,leaves=0,deep=0;
// idx=0 means strongest first. Otherwise remove the idx-th weak voter
// (decreasing rank) from the tail and put that voter before C.
bool prove(Box a,Box b,int idx){
    I y=b[0],x=b[1],s=b[2],C=a[3],t=a[4];
    I u=idx==0?0:idx==1?S:idx==2?y:idx==3?x:idx==4?s:idx==5?b[5]:b[6];
    I T[6]={S,y,x,s,b[5],b[6]};
    int n=idx?5:6;
    if(idx)for(int j=idx-1;j<5;j++)T[j]=T[j+1];
    I v=up(u,2);
    I k=kminus(v,C,t,false),h=kplus(v,C,t,false);
    if(k>=T[0])return true; // ADO moment is strictly above 1/4.
    I target=unanimous(a,b,idx,v)+base(a[1],a[0],b[4])+extra(a,b)-up(v*v,S);
    if(target<=0)return false;
    I W=mulup(C-v,2*S-mul(t,mul(v,C+v)));
    if(k<S/2)W=up(W*S,4*mul(k,S-k)); // chord correction
    I H=2*S+mulup(t,mulup(v,b[3]-v));
    I V=up((C+v)*mulup(H,H),2*S+mul(t,mul(v,C-v)));
    // Coarsen the weakest entries first. Final round uses all upper endpoints.
    for(int j=0;j<n;++j){
        I tail[6];for(int i=0;i<n;i++)tail[i]=T[min(i,j)];
        bool ok=true;
        do{
            I G=future(k,t,tail,n);
            I R=h==k?G:future(h,t,tail,n);
            if(W*G+V*R>=S*target){ok=false;break;}
        }while(std::prev_permutation(tail,tail+n));
        if(ok)return true;
    }
    return false;
}
void visit(Box a,Box b,int idx,int depth=0){
    for(int j=1;j<3;j++)b[j]=min(b[j],b[j-1]);
    b[5]=min(b[5],b[2]);b[6]=min(b[6],b[5]);
    a[5]=max(a[5],a[6]);a[2]=max(a[2],a[5]);
    for(int j=1;j>=0;j--)a[j]=max(a[j],a[j+1]);
    b[4]=min(b[4],up(S*S,mul(a[3],a[3])));
    for(int j=0;j<7;j++)if(a[j]>b[j])return;
    ++nodes;
    if(prove(a,b,idx)){++leaves;deep=max<I>(deep,depth);return;}
    if(depth>=100||nodes>5000000){
        std::printf("[FAIL] unresolved box at depth %d",depth);
        std::puts("");std::exit(1);
    }
    I wt[7]={8,6,5,7,6,3,2};
    I best=0;int j=0;
    for(int i=0;i<7;i++)if((b[i]-a[i])*wt[i]>best){j=i;best=(b[i]-a[i])*wt[i];}
    I mid=(a[j]+b[j])/2;check(mid>a[j]);
    Box left=b,right=a;left[j]=right[j]=mid;
    visit(a,left,idx,depth+1);visit(right,b,idx,depth+1);
}
#ifndef N7_EARLY_TWO_HELPERS_ONLY
int main(){
    I total=0,depth=0;
    for(int idx=0;idx<7;++idx){
        nodes=leaves=deep=0;
        visit({0,0,0,4*S/3,0,0,0},{S,S,S,2*S,up(4*S,7),S,S},idx);
        total+=leaves;depth=max(depth,deep);
    }
    std::printf("[PASS] early positions at C in [4/3,2], %lld leaves depth %lld\n",total,depth);
}
#endif
