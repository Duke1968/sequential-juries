#define Q2OPEN_PROBE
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
    qopen::Id id;
    for(int &i:id)check(std::scanf("%d",&i)==1);
    int j=0;while(j<4&&id[j]!=axis)j++;
    auto o=qopen::old(p),n=qopen::rival(p,id);
    const int map[]={0,1,3,4,5};
    R do1=axis<5?o.d[map[axis]]:(axis==5?o.de:o.t);
    R dn=axis<4?n.d[j+(j==3)]:axis==4?n.d[5]:axis==5?n.de:n.t;
    R v=qopen::pointscore(p,{0,1,2,3},true),f=qopen::pointscore(p,id,false);
    p[1]=lo(1,p[1]/p[0]);
    tri::Cube b;
    for(int i=0;i<7;i++)b[i]=tri::R(p[i].l*tri::S/S,up(p[i].h*tri::S,S));
    std::printf("%lld %lld",tri::v3third::FirstSwap{}.secant(b),tri::S);
    for(R z:{1+o.g,1+n.g,v,f,do1,dn})std::printf(" %lld %lld",z.l,z.h);
    std::puts("");
 }
}
