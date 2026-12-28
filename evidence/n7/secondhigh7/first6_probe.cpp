#define FIRST6_PROBE
#include "first6.cpp"
int main(){
 using namespace first6;
 constexpr I D0=4096;
 static_assert(S%D0==0,"dyadic samples");
 int k;I delta;
 while(std::scanf("%d %lld",&k,&delta)==2){
    B b;
    for(auto &x:b){I v;check(std::scanf("%lld",&v)==1);x=pt(v*(S/D0));}
    Id id;for(auto &i:id)check(std::scanf("%d",&i)==1);
    I s=rate(b);int sorted=suffix(b);
    R gap=midpoint(b,id,false)-midpoint(b,{0,1,2,3,4},true);
    b[k].h+=delta*(S/D0);
    auto O=old(b);
    auto N=ex::Tree{{b[id[0]],b[id[1]],b[id[2]],1,b[id[3]],b[id[4]]},b[6],b[5]}.go();
    B gnd={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t},g;
    for(int i=0;i<5;i++)g[id[i]]=N.d[i+(i>=3)];
    g[5]=N.de;g[6]=N.t;
    R grad=g[k]-gnd[k];
    std::printf("%lld %lld %d %lld %lld %lld %lld\n",S,s,sorted,gap.l,gap.h,grad.l,grad.h);
 }
}
