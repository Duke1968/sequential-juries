#define Q1FOUR_PROBE
#include "../q1four/verify.cpp"
#include <iostream>
int main(){
    int j;
    I delta;
    while(std::cin>>q1::mode>>j>>delta){
        check(q1::mode==1&&j>=0&&j<7&&delta>0);
        uw::Arr a;
        for(auto& z:a){I u;std::cin>>u;z=pt(u);}
        q1::Id id;
        for(int& k:id)std::cin>>k;
        R old=q1::value(a,q1::base),now=q1::value(a,id);
        a[j].h+=delta;
        auto O=q1::eval(a,q1::base),N=q1::eval(a,id);
        R slope=j==6?N.de-O.de:N.d[j]-O.d[j];
        std::cout<<old.l<<' '<<old.h<<' '<<now.l<<' '<<now.h<<' '<<slope.l<<' '<<slope.h<<' '<<j<<'\n';
    }
}
