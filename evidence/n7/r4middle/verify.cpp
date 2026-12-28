// Exchange the second and sixth voters. Use common mass and gain secants.
#define Q4ZD_SAMPLE
#include "../q4zd/verify.cpp"

namespace middle {
using latehigh::T;
using latehigh::prod;
using latehigh::inc;
using latehigh::meet;
using Cube=std::array<R,7>;

// Old sixth ability d, new sixth ability z. The last ability e can exceed z.
T finish(T x,R z,R d,R e,R t,int m){
    auto [v,w,r]=x;
    if(v.l>=d.h&&w.l>=z.h)return {0,0,0};
    int i=-m;
    if(z.h<=S/8){
        R p=prob(v,d,t);
        R old=gain(d,v)+(i>0?p:1-p)*gain(e,i>0?plusK(v,d,t):km(v,d,t));
        return {old,0,(0-old)/(d-z)};
    }
    T value={gain(d,v),gain(z,w),bound(z,d,v,w,r)};
    R range=hull(frac(d,v),frac(z,w));
    R raw=range*(range-2*(1+r));
    value.s={max(value.s.l,raw.l),raw.h};
    R V=lo(v,d),W=lo(w,z);
    R D=v.h<=d.l&&w.h<=z.l?r:hull(r,-1);
    R q=prob(V,d,t),p=prob(W,z,t);
    R dp=i*(V*(2-t*(V*V+z*d))/(z*d)+D*(2+t*(z*z-V*V-V*W-W*W))/z)/4;
    T mass=i>0?T{q,p,dp}:T{1-q,1-p,dp};
    R K=i>0?plusK(V,d,t):km(V,d,t),J=i>0?plusK(W,z,t):km(W,z,t);
    if(e.h<=min(K.l,J.l))return value;
    R avg=mean(K,J);
    R der=(i*t*avg*mean(V,W)-1+i*D*(1-t*avg*(mean(z,d)-i*(V+W))))
          /mean(den(i*V,d,t),den(i*W,z,t));
    // Restore any excess on a confirming copy before evaluating the final gain.
    if(i>0){K=plusK(v,d,t);J=plusK(w,z,t);der=der+r-D;}
    return value+prod(mass,inc(e,{K,J,der}));
}

T continuation(T x,R z,R d,R b,R e,R t,int m,bool active){
    auto [v,w,r]=x;
    if(v.l>=b.h&&w.l>=b.h)
        return m==2?T{0,0,0}:finish(x,z,d,e,t,1+m);
    T value=inc(b,x);
    R V=lo(v,b),W=lo(w,b);
    R D=active||(v.h<=b.l&&w.h<=b.l)?r:hull(r,0);
    R q=prob(V,b,t),p=prob(W,b,t);
    R dp=D*(2+t*(b*b-V*V-V*W-W*W))/(4*b);
    for(int i:{1,-1}){
        if(m*i==2)continue;
        T mass=i>0?T{q,p,dp}:T{1-q,1-p,0-dp};
        R K=i>0?plusK(V,b,t):km(V,b,t),J=i>0?plusK(W,b,t):km(W,b,t);
        R der=i*D*(1-t*mean(K,J)*(b-i*(V+W)))/mean(den(i*V,b,t),den(i*W,b,t));
        if(i>0){K=plusK(v,b,t);J=plusK(w,b,t);der=der+r-D;}
        value=value+prod(mass,finish({K,J,der},z,d,e,t,1+i*m));
    }
    return value;
}

I margin(Cube box){
    auto [j,y,H,b,c,a,t]=box;
    R u=j*y,L=1-t*u*u,h=t*H*H;
    R target=((12-4*h+h*h)/16)*(L*(c+y)/4);
    I ans=target.l;
    for(int i:{1,-1}){
        R v=i*u,r=i>0?plusK(u,y,t):km(u,y,t),rp=i>0?plusK(u,c,t):km(u,c,t);
        R A=(1+i*j)*den(v,y,t)/4,Ap=i>0?prob(u,c,t):1-prob(u,c,t);
        R dA=(0-i*j)*(2-t*(v*v+y*c))/(4*c);
        R dr=2*L/(den(v,y,t)*den(v,c,t));
        for(int s:{1,-1}){
            R q=s>0?plusK(r,H,t):km(r,H,t),qp=s>0?plusK(rp,H,t):km(rp,H,t);
            R B=s>0?prob(r,H,t):1-prob(r,H,t),Bp=s>0?prob(rp,H,t):1-prob(rp,H,t);
            R V=s*r,U=s*rp;
            R dB=(2+t*(H*H-V*V-V*U-U*U))*s*dr/(4*H);
            R dq=(1-q*t*(H-V-U))*s*dr/den(U,H,t);
            T M=prod({A,Ap,dA},{B,Bp,dB});
            for(int k:{-1,1}){
                int m=1+k*(1+s*(1+i));
                if(k==1&&m>0)continue;
                R g=k>0?plusK(q,1,t):km(q,1,t),gp=k>0?plusK(qp,1,t):km(qp,1,t);
                R p=k>0?prob(q,1,t):1-prob(q,1,t),pp=k>0?prob(qp,1,t):1-prob(qp,1,t);
                R z=k*q,Z=k*qp;
                R dp=(2+t*(1-z*z-z*Z-Z*Z))*k*dq/4;
                R dg=(1-g*t*(1-z-Z))*k*dq/den(Z,1,t);
                bool active=s==1&&k==-1;
                if(active){
                    g.h=min(g.h,b.h);
                    gp.h=min(gp.h,g.h);
                    if(g.l>g.h||gp.l>gp.h)return S; // empty under g'<=g<=b
                }
                T path=prod(prod(M,{p,pp,dp}),continuation({g,gp,dg},y,c,b,a,t,m,active));
                if(c.l>y.h)path.s=meet(path.s,(path.b-path.a)/(c-y));
                ans+=path.s.l;
            }
        }
    }
    return ans;
}

I calls,accepted,depth;
bool reduce(Cube& box){
    auto& [j,y,H,b,c,a,t]=box;
    // x=2jy <= 1/2, including the copying boundary j=1.
    if(y.l>0)j.h=min(j.h,up(S*S,4*y.l));
    if(j.l>0)y.h=min(y.h,up(S*S,4*j.l));
    H.l=max(H.l,c.l);c.h=min(H.h,c.h);
    b.l=max({b.l,S/2-up(H.h,4)-up(y.h,8),a.l});a.h=min(a.h,b.h);
    for(auto u:box)if(u.l>u.h)return false;
    b.l=max(b.l,km(plusK(km(j*y,y,t),H,t),1,t).l);
    return b.l<=b.h;
}
void walk(Cube box,int dep=0){
    if(!reduce(box))return;
    if(++calls>8000000||dep>65){
        printf("[FAIL] %lld visits depth %d\n",calls,dep);
        exit(1);
    }
    depth=max<I>(depth,dep);
    if(margin(box)>0){++accepted;return;}
    constexpr int w[]={2,5,4,6,5,1,2};
    int k=0;
    for(int i=1;i<7;i++)
        if(w[i]*(box[i].h-box[i].l)>w[k]*(box[k].h-box[k].l))k=i;
    I mid=(box[k].l+box[k].h)/2;
    check(mid>box[k].l);
    Cube left=box;
    left[k].h=box[k].l=mid;
    walk(left,dep+1);walk(box,dep+1);
}
}

#ifndef R4MIDDLE_LIBRARY
int main(int argc,char**argv){
    using namespace middle;
    R w(0,S/2),h(S/2,S),b(3*S/16,S/2),u(0,S);
#ifdef R4MIDDLE_SAMPLE
    I radius;
    while(scanf("%lld",&radius)==1){
        Cube a={u,w,h,b,h,w,u};
        for(auto&v:a){
            I n;
            if(scanf("%lld",&n)!=1)return 2;
            v=R(max(v.l,n-radius),min(v.h,n+radius+1));
        }
        check(reduce(a));
        printf("%lld",margin(a));
        for(auto v:a)printf(" %lld %lld",v.l,v.h);
        puts("");
    }
#else
    int lo=0,hi=31;
    if(argc==2){
        char* end;
        long k=std::strtol(argv[1],&end,10);
        if(end==argv[1]||*end||k<0||k>hi)return 2;
        lo=hi=k;
    }else if(argc!=1)return 2;
    for(int k=lo;k<=hi;k++){
        int i=k/4%4,j=k%4+4;
        calls=depth=accepted=0;
        walk({k<16?w:h,R(i*S/8,(i+1)*S/8),h,b,R(j*S/8,(j+1)*S/8),w,u});
        printf("[PASS] panel %d visits %lld accepted %lld depth %lld\n",
               k,calls,accepted,depth);
        fflush(stdout);
    }
#endif
}
#endif
