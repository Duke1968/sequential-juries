// Integer boxes for the scalar comparison of README.md. Compile with -ftrapv.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
using namespace std;
using Z = long long;
constexpr Z S = Z(1)<<26;
Z up(Z a,Z b) { return (a+b-1)/b; }   // nonnegative numerator
Z lo(Z a,Z b){return a*b/S;}
Z hi(Z a,Z b){return up(a*b,S);}
Z sq(Z a){return lo(a,a);}
Z SQ(Z a){return hi(a,a);}
struct Box{Z x,X,w,W,y,Y,b,B;};
array<Z,4> order(Z x,Z w,Z y,Z b,bool round_up){
    auto mul=round_up?hi:lo;
    array<Z,4> a={mul(x,y),mul(w,y),y,b};
    sort(a.begin(),a.end());
    return a;
}
Z unanimous(Z b,Z a){
    if(b<=a)return 0;
    Z p=up(a*S,b);
    return hi(hi(p,S+up(5*(S+p),32)),SQ(b-a));
}
Z split(Z b,Z a){
    if(b<=a)return 0;
    return hi(hi(a,b-a),2*S-9*(S+a*S/b)/16);
}
Z margin(Box t){
    auto [x,X,w,W,y,Y,b,B]=t;
    auto [i,j,k,l]=order(x,w,y,b,false);
    auto [I,J,K,L]=order(X,W,Y,B,true);
    Z q=S/2-up(X,4),Q=S/2-x/4;
    Z m=(3*sq(j)+4*sq(k))/16, M=up(3*SQ(J)+4*SQ(K),16);
    // W=0 denotes a third ballot copying on both histories.
    Z old=up(3*SQ(X)+4*S,16)+(W ? up(hi(Q,SQ(W)-sq(q)),4) : 0);
    Z L0=S/4+3*m/4-hi(SQ(Y),old);
    Z L1=up(3*hi(SQ(J),SQ(K)-sq(j)/4),64)+up(hi(M,S-m),4)
          -lo(sq(sq(y)),lo(sq(x),S-up(SQ(X),4)))/32;
    Z A=S-up(hi(Y,S-q),2);
    Z A1=W ? S-up(hi(Y,min(S,W+Q)),4) : S-up(hi(Y,Q),2);
    Z A2=W ? S-up(hi(Y,W-q),4) : S;
    Z P1=W ? up(hi(Q,S+min(S,up(Q*S,w))),2) : Q;
    Z P2=W ? up(hi(Q,S-q*S/W),2) : 0;
    Z H=hi(S-q,unanimous(B,A));
    Z R=hi(P1,split(B,A1))+hi(P2,split(B,A2));
    Z h=min(lo(x,y),b);
    Z D=93*lo(S+h/2,S+3*h/4)/512;
    Z a=i-3*S/4+3*h/16;
    Z slope=2*H+3*R/4-L1;
    Z p=max<Z>(0,min({113*(H+R)/100,40*slope/41,2*lo(D,max<Z>(0,a))}));
    Z residual=max<Z>(0,up(41*p,40)-slope);
    return L0-H-R+lo(p,max<Z>(0,a))-up(p*p,4*D)-up(residual,4);
}
Z depth=0;
Z prove(Box t,Z n){
    if(t.W){
        t.w=max(t.w,S/2-up(t.X,4));
        t.W=min(t.W,S/2+up(t.X,4));
    }
    if(t.w>t.W)return 0;
    auto [x,X,w,W,y,Y,b,B]=t;
    if(margin(t)>0){
        depth=max(depth,n);
        return 1;
    }
    Z size=max({2*(X-x),W-w,3*(Y-y),2*(B-b)});
    if(size<16){
        cerr<<"[FAIL] "<<x<<" "<<X<<" "<<w<<" "<<W<<" "<<y<<" "<<Y<<" "<<b<<" "<<B<<"\n";
        exit(1);
    }
    Box r=t;
    if(size==2*(X-x))t.X=r.x=(x+X)/2;
    else if(size==W-w)t.W=r.w=(w+W)/2;
    else if(size==3*(Y-y))t.Y=r.y=(y+Y)/2;
    else t.B=r.b=(b+B)/2;
    Z left=prove(t,n+1);
    return left+prove(r,n+1);
}
int main(){
    Z a=prove({0,S,S/4,3*S/4,0,S,S,S},0);
    Z b=prove({0,S,S/4,3*S/4,S,S,5*S/8,S},0);
    Z c=prove({0,S,0,0,0,S,S,S},0);
    Z d=prove({0,S,0,0,S,S,5*S/8,S},0);
    cout<<"[PASS] "<<a<<" + "<<b<<" + "<<c<<" + "<<d<<" scalar boxes, depth "<<depth<<"\n";
}
