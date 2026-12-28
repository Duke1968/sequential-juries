#define Q0DOWN_PROBE
#include "verify.cpp"
int main(){
 int axis;
 while(std::scanf("%d",&axis)==1){
    check(axis>=0&&axis<=6);
    B p;
    for(auto &r:p){
       I l,h;check(std::scanf("%lld%lld",&l,&h)==2);
       r=R(l,h);
    }
    q1t::Id id;
    for(int &i:id)check(std::scanf("%d",&i)==1);
    int j=0;while(j<6&&id[j]!=axis)j++;
    auto o=qopen::old(p),n=q1t::fresh(p,id);
    R old=axis<5?o.d[axis+(axis>=2)]:axis==5?o.de:o.t;
    R fresh=j<5?n.d[j+(j>=3)]:j==5?n.de:n.t;
    R u=q1t::midpoint(p,{0,1,2,3,4,5},true),v=q1t::midpoint(p,id,false);
    tri::Cube box;
    p[1]=lo(1,p[1]/p[0]);
    for(int i=0;i<7;i++) box[i]=tri::R(p[i].l*tri::S/S,up(p[i].h*tri::S,S));
    std::printf("%lld %lld ",tri::v3third::FirstSwap{}.secant(box),tri::S);
    for(R z:{1+o.g,1+n.g,u,v,old,fresh})std::printf("%lld %lld ",z.l,z.h);
    std::puts("");
 }
}
