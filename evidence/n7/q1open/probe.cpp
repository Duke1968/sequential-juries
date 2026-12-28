#define Q1OPEN_PROBE
#include "verify.cpp"
int main(){
    constexpr I D0=4096;
    static_assert(S%D0==0,"dyadic scale");
    int k;I step;
    while(std::scanf("%d %lld",&k,&step)==2){
        B b;
        for(auto &v:b){I n;check(std::scanf("%lld",&n)==1);v=pt(n*(S/D0));}
        ex::Ind id;
        for(auto &i:id)check(std::scanf("%d",&i)==1);
        ex::Ind org={0,1,2,3,4,5};
        R f=qq::midpoint(b,id)-qq::midpoint(b,org);
        auto [x,y,z,t,c,d,e]=b;
        auto conv=[](R a){return flips::R(a.l/4,up(a.h,4));};
        R r=hi(pt(S/2),lo(1,y/x));
        I lower=flips::increasing::Swap{}.diff({conv(x),conv(r),conv(z),conv(c),conv(d),conv(e),conv(t)});
        bool swapped=ex::flip(b);
        b[k].h+=step*(S/D0);
        A a={b[0],b[1],b[2],1,b[4],b[5]};
        auto G=ex::Tree{ex::place(a,id),b[3],b[6]}.go();
        auto O=ex::Tree{a,b[3],b[6]}.go();
        B deriv;
        deriv[3]=G.t-O.t;
        deriv[6]=G.de-O.de;
        for(int i:{0,1,2,4,5})deriv[id[i]]=G.d[i]-O.d[id[i]];
        std::printf("%lld %lld %lld %lld %lld %lld %lld %d\n",
            S,f.l,f.h,deriv[k].l,deriv[k].h,flips::S,lower,int(swapped));
    }
}
