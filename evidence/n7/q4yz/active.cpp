#define OPENING_TESTS
#include "../seven_first/high.cpp"

namespace middle {
// j=x/(2y), h=y, r=z/y, Dlt=1-r. Pair moments use units of h.
struct Shift:Weighted {
    I margin(Cube b){
        auto [j,h,r,c,d,f,G]=b;
        Dlt=1-r;
        t=G;
        tail[2]=c;tail[3]=d;tail[4]=f;
        R T=t*sq(h);
        R P=prob(j,1,T,1),Q=prob(j,r,T,1);
        R dp=j*(2-T*(r+sq(j)))/(4*r);
        R Z=right(T);
        R F=1-Z*(2-Z+(10-4*Z)*sq(right(j)))/4;
        I total=(sq(h)*(1+r)*F/32).l;
        for(int e:{1,-1}){
            R V=bias(j,1,T,e),U=bias(j,r,T,e);
            V.h=min(V.h,r.h);
            R du=(0-2*(1-T*sq(j)))/(D(e*j,1,T)*D(e*j,r,T));
            R p=prob(V,r,T,1),q=prob(U,1,T,1);
            R dq=(du*(2+T*(1-sq(V)-V*U-sq(U)))-V/r*(2-T*(r+sq(V))))/4;
            R A=e==1?P:1-P,B=e==1?Q:1-Q;
            for(int i:{1,-1}){
                R v=bias(V,r,T,i),u=bias(U,1,T,i);
                R dD=T*(i*(mean(V,U)+mean(r,1)*du)-(V+U)*du);
                R dv=(1+i*du-mean(v,u)*dD)/mean(D(i*V,r,T),D(i*U,1,T));
                if(Dlt.l>0)dv=meet(dv,(u-v)/Dlt);
                R m=i==1?p:1-p,n=i==1?q:1-q;
                R mass=A*m,mass1=B*n;
                R dm=meet(e*dp*m+B*i*dq,e*dp*n+A*i*dq);

                // In strongest-voter units, only dissent leaves further gains.
                R x=h*v,y=h*u;
                R k=bias(x,1,t,-1),l=bias(y,1,t,-1);
                if(min(k.l,l.l)>=max({c.h,d.h,f.h}))continue;
                R D0=D(0-x,1,t),D1=D(0-y,1,t);
                R K0=(0-dv)*h*(2-t*(1+x+y-x*y))/(D0*D1);
                R J0=mass*sq(D0)/4,J1=mass1*sq(D1)/4;
                R dk=0-dv*h*(2+t*(1-sq(x)-x*y-sq(y)))/4;
                R loss0=prob(x,1,t,-1),loss1=prob(y,1,t,-1);
                R change=meet(dm*loss0+mass1*dk,dm*loss1+mass*dk);
                total+=go({k,l,K0},{mass*loss0,mass1*loss1,change},
                          2,e==1?-2*i:0,J0,J1);
            }
        }
        return total;
    }
};
I visits,accepted,depth;
bool restrict_box(Cube& b){
    R& j=b[0]; R h=b[1]; R& r=b[2];
    j.h=min(j.h,up(S*S,4*h.l));
    if(j.h<j.l)return false;
    r.l=max({r.l,down(S*S,2*h.h),bias(j,1,b[6]*sq(h),1).l});
    return r.l<=r.h;
}
void walk(Cube b,int dep=0){
    if(!restrict_box(b))return;
    if(++visits>3000000||dep>64){
        printf("[FAIL] active visits %lld depth %d\n",visits,dep);
        exit(1);
    }
    depth=max<I>(depth,dep);
    if(Shift{}.margin(b)>0){++accepted;return;}
    constexpr int w[]={5,6,4,5,3,2,2};
    int k=0;
    for(int i=1;i<7;i++)
        if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
    I m=(b[k].h+b[k].l)/2;
    check(m>b[k].l);
    Cube a=b;
    a[k].h=b[k].l=m;
    walk(a,dep+1);
    walk(b,dep+1);
}
}

int main(){
    using namespace middle;
    R w(0,S/2),h(S/2,S);
    Cube domain={w,h,h,w,w,w,R(0,S)};
#ifdef Q4YZ_PROBE
    I radius;
    while(scanf("%lld",&radius)==1){
        Cube b=domain;
        for(auto& v:b){
            I k;
            if(scanf("%lld",&k)!=1)return 2;
            v=cut(v,k-radius,k+radius+1);
        }
        check(restrict_box(b));
        printf("%lld",Shift{}.margin(b));
        for(auto v:b)printf(" %lld %lld",v.l,v.h);
        puts("");
    }
#else
    middle::walk(domain);
    printf("[PASS] active visits %lld accepted %lld depth %lld\n",visits,accepted,depth);
#endif
}
