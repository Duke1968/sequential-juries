// Third vote copies on agreement. Subtract the score through (x,y,1).
#include "../six_positions/bounds.cpp"
namespace middle {
I blend(R p,I a,I b,bool upper){
    I q=(a>=b)==upper?p.h:p.l;
    return upper?up(q*a+(S-q)*b,S):down(q*a+(S-q)*b,S);
}
I slope(I t,I h){
    I T=mulup(t,mulup(h,h));
    return (12*S-4*T+mul(T,T))/16;
}
// Live suffix gain after fourth dissent with lead m toward the favorite.
I tail(R v,int m,R c,R d,R t,bool upper){
    if(v.l>=max(c.h,d.h))return 0;
    auto sixth=[&](R k){
        if(!upper)return g(d.l,k.h);
        I g6=gainup(d.h,k.l);
        I g7=gainup(d.h,m==0?km(k,d,t).l:plusK(k,d,t).l);
        R p=prob(k,d,t);
        return g6+mulup(g7,m==0?S-p.l:p.h);
    };
    I a=m>0?0:sixth(plusK(v,c,t));
    I b=m<0?0:sixth(km(v,c,t));
    return (upper?gainup(c.h,v.l):g(c.l,v.h))+blend(prob(v,c,t),a,b,upper);
}
I continuation(R x,R y,R z,R c,R d,R t,bool upper){
    auto fourth=[&](R h,int m){
        I G=tail(km(h,1,t),m,c,d,t,upper);
        R p=prob(h,1,t);
        return upper?mulup(S-p.l,G):mul(S-p.h,G);
    };
    auto third=[&](R u,bool agree){
        if(upper&&agree)return fourth(u,-2);
        I a=fourth(plusK(u,z,t),agree?-2:0);
        I b=fourth(km(u,z,t),agree?2:0);
        I lift=upper?up(max<I>(0,mulup(z.h,z.h)-mul(u.l,u.l)),16):0;
        return lift+blend(prob(u,z,t),a,b,upper);
    };
    return blend(prob(half(x),y,t),third(plusK(half(x),y,t),true),
                 third(km(half(x),y,t),false),upper);
}
struct Result { I oldUB,newLB; };
Result compare(A b){
    auto [x,y,z,c,d,t]=b;
    I X=up(mulup(x.h,x.h),4);
    I lift=mul(mul(slope(t.h,y.h),mul(z.l,z.l)-X),S-mulup(t.h,X))/16;
    return {continuation(x,y,z,c,d,t,true),lift+continuation(x,z,y,c,d,t,false)};
}
I visits,accepted,depth;
bool restrict_box(A& b){
    b[2].h=min(b[2].h,plusK(half(b[0]),b[1],b[5]).h);
    return b[2].l<=b[2].h;
}
void walk(A b,int dep=0){
    if(!restrict_box(b))return;
    if(++visits>3000000||dep>64){
        printf("[FAIL] copy visits %lld depth %d\n",visits,dep);
        exit(1);
    }
    depth=max<I>(depth,dep);
    Result v=compare(b);
    if(v.newLB>v.oldUB){++accepted;return;}
    constexpr int w[]={4,5,5,3,3,1};
    int k=0;
    for(int i=1;i<6;i++)
        if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
    I m=(b[k].h+b[k].l)/2;
    check(m>b[k].l);
    A a=b;
    a[k].h=b[k].l=m;
    walk(a,dep+1);
    walk(b,dep+1);
}
}

int main(){
    using namespace middle;
    R w(0,S/2);
    A domain={w,R(3*S/4,S),R(S/2,5*S/8),w,w,R(0,S)};
#ifdef Q4YZ_PROBE
    I radius;
    while(scanf("%lld",&radius)==1){
        A b=domain;
        for(auto& v:b){
            I k;
            if(scanf("%lld",&k)!=1)return 2;
            v=R(max(v.l,k-radius),min(v.h,k+radius+1));
        }
        check(restrict_box(b));
        auto r=compare(b);
        printf("%lld %lld",r.oldUB,r.newLB);
        for(auto v:b)printf(" %lld %lld",v.l,v.h);
        puts("");
    }
#else
    middle::walk(domain);
    printf("[PASS] copy visits %lld accepted %lld depth %lld\n",visits,accepted,depth);
#endif
}
