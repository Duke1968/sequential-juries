#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>
using Z=int64_t;
using W=__int128_t;
using Order=std::array<int,25>;
constexpr Z u=Z(1)<<51;
constexpr int q=13;
constexpr Z one=Z(1)<<26;
constexpr Z U=Z(1)<<60;
std::array<Z,25> abilities,a;
Z visit(int j,int y,Z x){
  if(y>=q || j-y>=q)return (x>=0?x:-x)*(U/u);
  Z h=a[j];
  if(x>=h)return visit(j+1,y+1,x);
  if(x<=-h)return visit(j+1,y,x);
  assert(((x+h)&1)==0);
  Z p=visit(j+1,y+1,(x+h)/2),m=visit(j+1,y,(x-h)/2);
  return Z((W(h+x)*p+W(h-x)*m)/(2*h));
}
Z score(Order w){
 for(int j=0;j<25;j++)a[j]=abilities[w[j]]*(u/one);
 return visit(1,1,a[0]/2);
}
int main(){
  int units[25]={16,18,31,56,64,64,64,64,64,64,64,64,64,64,59,53,50,16,16,16,16,16,16,16,16};
  Order base;
  for(int j=0;j<25;j++){
    base[j]=j;
    abilities[j]=Z(units[j])*(one/64)+j+(j==13?1024:0);
    for(int i=0;i<j;i++)assert(abilities[j]!=abilities[i]);
  }
  Z target=score(base);
  int count=0;
  Z best=-1;
  auto test=[&](Order w){
      if(w[13]==13)return;
      auto p=std::find(w.begin(),w.end(),13);
      if(p-w.begin()>=13)return;
      Z v=score(w);
      if(v>best)best=v;
      count++;
  };
  for(int i=0;i<25;i++)for(int j=0;j<25;j++)if(i!=j){
    auto w=base;
    if(i<j)std::rotate(w.begin()+i,w.begin()+i+1,w.begin()+j+1);
    else std::rotate(w.begin()+j,w.begin()+i,w.begin()+i+1);
    test(w);
    if(i<j){w=base;std::swap(w[i],w[j]);test(w);}
  }
  printf("[%s] moves=%d target=%lld best=%lld gap=%lld\n",best+25<target?"PASS":"FAIL",count,(long long)target,(long long)best,(long long)(target-best));fflush(stdout);
  Order rival={1,2,16,15,3,14,4,5,6,7,8,9,13,10,11,12,0,17,18,19,20,21,22,23,24};
  Z better=score(rival);
  printf("[%s] global rival=%lld margin=%lld\n",better>target+25?"PASS":"FAIL",(long long)better,(long long)(better-target));
  std::swap(base[14],base[15]);
  Z shifted=score(base);
  bool ok=count==182 && target-best>28450000000LL && better-target>1500000000000000LL && shifted-target>80000000000000LL;
  printf("[%s] swap 15 and 16, gain %lld\n",ok?"PASS":"FAIL",(long long)(shifted-target));
  return ok?0:1;
}

