// Common baseline through (x,y,1). Values in units of (rho-1/2)/M.
#include "../six_positions/bounds.cpp"
namespace q4xy {

I hi(R p,I a,I b){
    I q=a>=b?p.h:p.l;
    return up(q*a+(S-q)*b,S);
}
I lo(R p,I a,I b){
    I q=a>=b?p.l:p.h;
    return down(q*a+(S-q)*b,S);
}
I slope(I t,I h){
    I T=mulup(t,mulup(h,h));
    return (12*S-4*T+mul(T,T))/16;
}
R high(R a,R b){return {max(a.l,b.l),max(a.h,b.h)};}
R low(R a,R b){return {min(a.l,b.l),min(a.h,b.h)};}

// Upper excess for (x,y,z,1,c,d,e), e<=min(c,d).
I incumbent(R x,R y,R z,R c,R d,R t){
    I e=min(c.h,d.h);
    auto tail=[&](R v,int m){
        if(v.l>=max(c.h,d.h))return I(0);
        auto sixth=[&](R k){
            I g6=gainup(d.h,k.l);
            I g7=gainup(e,m==0?km(k,d,t).l:plusK(k,d,t).l);
            R p=prob(k,d,t);
            return g6+mulup(g7,m==0?S-p.l:p.h);
        };
        I a=m>0?0:sixth(plusK(v,c,t));
        I b=m<0?0:sixth(km(v,c,t));
        return gainup(c.h,v.l)+hi(prob(v,c,t),a,b);
    };
    auto fourth=[&](R h,int m){
        return mulup(S-prob(h,1,t).l,tail(km(h,1,t),m));
    };
    auto third=[&](R u,bool agree){
        I a=fourth(plusK(u,z,t),agree?-2:0);
        I b=u.l>=z.h?0:fourth(km(u,z,t),agree?2:0);
        I s=mul(t.l,mul(u.l,u.l));
        I more=up(max<I>(0,mulup(z.h,z.h)-mul(u.l,u.l))*(S-s),16*S-s);
        return more+hi(prob(u,z,t),a,b);
    };
    return hi(prob(half(x),y,t),third(plusK(half(x),y,t),true),
              third(km(half(x),y,t),false));
}

// Lower excess through (w,x,y,1,p,q). Here w>=p>=q sort z,c,d.
I rival(R w,R x,R y,R p,R q,R t){
    I X=mul(w.l,w.l)/4;
    I Y=mul(slope(t.h,x.h)+9*mul(t.l,X)/64,X);
    I lift=mul(slope(t.h,y.h)+9*mul(t.l,mul(x.l,x.l)/2+Y)/64,Y)/4;
    auto fourth=[&](R h,int m){
        R v=km(h,1,t);
        I a=m>0?0:g(q.l,plusK(v,p,t).h);
        I b=m<0?0:g(q.l,km(v,p,t).h);
        return mul(S-prob(h,1,t).h,g(p.l,v.h)+lo(prob(v,p,t),a,b));
    };
    auto third=[&](R u,bool agree){
        return lo(prob(u,y,t),fourth(plusK(u,y,t),agree?-2:0),
                  fourth(km(u,y,t),agree?2:0));
    };
    return lift+lo(prob(half(w),x,t),third(plusK(half(w),x,t),true),
                   third(km(half(w),x,t),false));
}

bool reduce(A& b,int s){
    auto& [x,y,z,c,d,t]=b;
    auto asc=[](R& a,R& b){a.h=min(a.h,b.h);b.l=max(a.l,b.l);};
    asc(x,y);
    if(s)asc(c,d);else asc(d,c);
    for(auto v:b)if(v.l>v.h)return false;
    z.l=max(z.l,km(half(x),y,t).l);
    return z.l<=z.h;
}
struct Result { I oldUB,newLB; };
Result bounds(A b){
    auto [x,y,z,c,d,t]=b;
    R a=high(c,d),f=low(c,d);
    R w=high(z,a),p=low(a,high(z,f)),q=low(z,f);
    return {incumbent(x,y,z,c,d,t),rival(w,x,y,p,q,t)};
}
I visits,accepted,depth;
void walk(A b,int s,int dep=0){
    if(!reduce(b,s))return;
    if(++visits>6000000||dep>67){
        printf("[FAIL] sector %d visits %lld depth %d\n",s,visits,dep);
        exit(1);
    }
    depth=max<I>(dep,depth);
    auto v=bounds(b);
    if(v.newLB>v.oldUB){++accepted;return;}
    constexpr int weights[]={6,6,5,3,3,1};
    int k=0;
    for(int i=1;i<6;++i)
        if(weights[i]*(b[i].h-b[i].l)>weights[k]*(b[k].h-b[k].l))k=i;
    I mid=(b[k].l+b[k].h)/2;
    check(mid>b[k].l);
    A a=b;
    a[k].h=b[k].l=mid;
    walk(a,s,dep+1);
    walk(b,s,dep+1);
}
}

#ifdef Q4XY_PROBE
int main(){
    int s;
    I r;
    while(scanf("%d%lld",&s,&r)==2){
        A b;
        for(auto& a:b){
            I n;
            if(scanf("%lld",&n)!=1)return 2;
            a=R(max<I>(0,n-r),min(S,n+r+1));
        }
        b[0].l=max(S/2,b[0].l);
        for(int i:{2,3,4})b[i].h=min(S/2,b[i].h);
        check(q4xy::reduce(b,s));
        auto v=q4xy::bounds(b);
        printf("%lld %lld",v.oldUB,v.newLB);
        for(auto a:b)printf(" %lld %lld",a.l,a.h);
        puts("");
    }
}
#else
int main(int argc,char**argv){
    int lo=0,hi=23;
    if(argc==2){
        char* end;
        long k=std::strtol(argv[1],&end,10);
        if(end==argv[1]||*end||k<0||k>hi)return 2;
        lo=hi=k;
    }else if(argc!=1)return 2;
    for(int k=lo;k<=hi;++k){
        int s=k/12,i=4+k/3%4,j=1+k%3;
        R weak(0,S/2);
        A a={R(S/2,S),R(max(8*S/13,i*S/8),(i+1)*S/8),
             R(j*S/8,(j+1)*S/8),weak,weak,R(0,S)};
        q4xy::visits=q4xy::depth=q4xy::accepted=0;
        q4xy::walk(a,s);
        printf("[PASS] %d/%d/%d visits %lld accepted %lld depth %lld\n",
               s,i,j,q4xy::visits,q4xy::accepted,q4xy::depth);
        fflush(stdout);
    }
}
#endif
