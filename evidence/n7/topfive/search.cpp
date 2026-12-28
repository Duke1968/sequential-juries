// Floating diagnostics only. A putative counterexample requires exact checking.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <string>
#include <vector>

using Profile=std::array<double,5>;

// Force an opening vote for the positive side, and track whether all votes agree.
double gain(const Profile& a,const std::string& o,double t,int i,double v,bool all) {
    double x=a[o[i]-'2'];
    if(i==4) return x<=v?0:(x-v)*(x-v)/(4*x);
    if(x<=v) return all&&i==3?0:gain(a,o,t,i+1,v,all);
    double u=x+v,w=x-v,dp=2+t*v*w,dm=2-t*v*u;
    double plus=all&&i==3?0:gain(a,o,t,i+1,u/dp,all);
    return (w*w+u*dp*plus+w*dm*gain(a,o,t,i+1,w/dm,false))/(4*x);
}

int main() {
    std::mt19937_64 rng(412109);
    auto U=[&](){return std::uniform_real_distribution<double>(0.,1.)(rng);};
    std::vector<std::string> orders;
    std::string order="23456";
    do orders.push_back(order); while(std::next_permutation(order.begin(),order.end()));
    int checked=0;
    for(int it=0;it<250000;it++){
        Profile v;
        switch(it%5){
        case 0: for(auto& x:v)x=U(); break;
        case 1: {double s=U(),q=U();for(auto& x:v)x=s+q*(1-s)*U();break;}
        case 2: for(auto& x:v)x=std::exp(-8*U());break;
        case 3: {double z=0;for(auto& x:v) {z+=std::exp(-12*U());x=z;}
            z=v[4];double p=U();for(auto& x:v)x*=p/z;break;}
        case 4: {int k=2+rng()%3;for(int j=0;j<5;j++)v[j]=j<k?U():1-.1*U();
            double p=U();for(auto&x:v)x*=p;break;}
        }
        std::sort(v.begin(),v.end());
        double p=v[4];
        Profile a=v;
        for(auto& x:a)x/=p;
        double peak=-1,baseline=-1;
        std::string top;
        for(const auto& o:orders){
            double x=a[o[0]-'2'];
            double score=x/4+gain(a,o,p*p,1,x/2,true);
            if(score>peak){peak=score;top=o;}
            if(o=="34562"||o=="24563"||o=="23564"||
               o=="34652"||o=="35642"||o=="45632") baseline=std::max(baseline,score);
        }
        if(peak>baseline+1e-12){
            std::printf("[FAIL] diagnostic rival %s requires exact verification at",top.c_str());
            for(double x:v)std::printf(" %.17g",x);
            std::puts("");
            return 1;
        }
        checked++;
    }
    std::printf("[PASS] %d profiles, 120 orders each, no diagnostic excess above 1e-12\n",checked);
}
