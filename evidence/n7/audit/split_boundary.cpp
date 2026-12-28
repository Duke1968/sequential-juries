// Independent four-vote comparison. Values are expected final magnitudes,
// not sums of gain terms. No project headers or floating-point arithmetic.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using I=std::int64_t;
using W=__int128;
constexpr I S=I(1)<<30;
constexpr W U=W(S)*S*S;
using Row=std::array<I,4>;
static void test(bool pass) { if(!pass){ std::puts("[FAIL] domain or traversal"); std::exit(1); } }
template<bool upper> static I roundq(W n,W d){
    test(0<=n && 0<d);
    W q=(n+(upper?d-1:0))/d;
    test(q<=S);
    return I(q);
}
static W den(I v,I h,I t){
    // v is signed. The physical denominator is scaled by S cubed.
    return 2*U+W(t)*v*(h-v);
}
template<bool upper> static I mag(I v,I h,I t){
    test(-h<=v && v<=h);
    if(!h || v==-h)return 0;
    return roundq<upper>(W(h+v)*U,den(v,h,t));
}
template<int left,bool upper> static I value(I v,const I* tail,I t) {
    const I h=tail[0];
    if constexpr(left==1){
        if(v>=h)return v;
        return roundq<upper>(W(v)*v+W(h)*h,2*h);
    } else {
        if(v>=h)return value<left-1,upper>(v,tail+1,t);
        I a=value<left-1,upper>(mag<upper>(v,h,t),tail+1,t);
        I b=value<left-1,upper>(mag<upper>(-v,h,t),tail+1,t);
        if(a==b)return a;
        W n=W(h+v)*den(v,h,t),d=W(4)*h*S*S;
        I p=((a>b)==upper)?roundq<true>(n,d):roundq<false>(n,d);
        return roundq<upper>(W(p)*a+W(S-p)*b,S);
    }
}
template<bool upper> static I score(const Row& a,I t){
    return value<3,upper>((a[0]+int(upper))/2,&a[1],t);
}
static I tried=0,empty=0,won=0,deep=0,small=S;
static void visit(Row l,Row u,I d) {
    test(++tried<=60000000 && d<=70);
    deep=std::max(d,deep);
    // Variables are fourth ability, second, first, squared scale, in units of z.
    l[1]=std::max(l[1],l[2]);
    u[2]=std::min(u[1],u[2]);
    if(u[1]<l[1]){++empty;return;}
    I r=std::min(S/2,mag<true>(-I(l[2]/2),u[1],u[3]));
    l[0]=std::max(l[0],mag<false>(-r,S,l[3]));
    u[0]=std::min(u[0],std::max(11*S/16,mag<true>(r,S,l[3])+5*S/64));
    if(u[0]<l[0]){++empty;return;}
    Row other={l[2],l[1],l[0],S};
    std::sort(other.begin(),other.end());
    I gap=score<false>(other,u[3])-score<true>({u[2],u[1],S,u[0]},l[3]);
    if(gap>0){
        ++won;small=std::min(small,gap);return;
    }
    constexpr Row weight={6,10,7,2};
    int split=0;
    for(int i=1;i<4;++i)if((u[i]-l[i])*weight[i]>(u[split]-l[split])*weight[split])split=i;
    I mid=(l[split]+u[split])/2;
    test(l[split]<mid && mid<u[split]);
    Row a=u,b=l;
    a[split]=mid;b[split]=mid;
    visit(l,a,d+1);
    visit(b,u,d+1);
}
int main(){
    visit({S/4,0,0,0},{53*S/64,S,S,S},0);
    test(tried==2*(won+empty)-1 && won>0 && small>0);
    std::printf("[PASS] 2^30 magnitude %lld visited %lld strict %lld empty depth %lld least %lld\n",
              (long long)tried,(long long)won,(long long)empty,(long long)deep,(long long)small);
}
