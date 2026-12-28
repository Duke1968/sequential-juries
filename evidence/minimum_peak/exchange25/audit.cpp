#include <cstdint>
#include <vector>
#include <algorithm>
#include <cstdio>
using namespace std;
using Mass=__int128;
using Num=int64_t;
using Order=vector<int>;
constexpr Mass M=Mass(1)<<72;
constexpr Num D=Num(1)<<26;
constexpr Mass err=3*(Mass(1)<<25);
Num c(int id){
  int units=id==1||id>=18 ?16:id==2?18:id==3?31:id==4?56:id==15?59:id==16?53:id==17?50:64;
  return units*(D/64)+(id-1)+(id==14?1024:0);
}
Mass go(const Order&w,int t,int sum,Num x,Mass m){
    if(m==0)return 0;
    if(sum==13||t-sum==13)return (m*(x<0?-x:x))>>(26+t);
    Num h=c(w[t])<<t;
    if(x<=-h||x>=h)return go(w,t+1,sum+(x>0),2*x,m);
    Mass up=m*(x+h)/(2*h);
    return go(w,t+1,sum+1,x+h,up)+go(w,t+1,sum,x-h,m-up);
}
Mass score(const Order&w){return go(w,0,0,0,M);}
int main(){
    Order base;for(int j=1;j<=25;j++)base.push_back(j);
    Mass v=score(base),best=0;
    int ct=0;
    auto test=[&](const Order&w){ct++;best=max(best,score(w));};
    for(int i=0;i<13;i++){
       auto w=base;
       swap(w[i],w[13]);test(w);
       w=base;w.erase(w.begin()+13);w.insert(w.begin()+i,14);test(w);
       for(int j=13;j<25;j++){
          w=base;w.erase(w.begin()+i);w.insert(w.begin()+j,i+1);test(w);
       }
    }
    Mass b=score({2,3,17,16,4,15,5,6,7,8,9,10,14,11,12,13,1,18,19,20,21,22,23,24,25});
    bool ok=ct==182 && v>best+2*err && b>v+2*err;
    printf("[%s] forward gaps scaled 2^60 = %lld, %lld\n",ok?"PASS":"FAIL",(long long)((v-best)>>12),(long long)((b-v)>>12));
    return !ok;
}

