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

#include <set>
int main(){
  int units[25]={228,280,528,1024,1024,1024,1024,1024,1024,1024,1024,1024,1024,1024,864,888,792,228,228,228,228,228,228,228,228};
  int rank[25]={8,0,0,0,1,2,3,4,5,6,7,8,9,10,0,0,0,4,6,7,5,3,2,1,0};
  Order base;
  for(int j=0;j<25;j++){
    base[j]=j;
    abilities[j]=Z(units[j])*(one/1024)+rank[j]*16+(j==13?1024:0);
    for(int i=0;i<j;i++)assert(abilities[j]!=abilities[i]);
  }
  Z target=score(base);
  std::set<Order> words;
  Z best=-1;
  int failures=0;
  auto test=[&](Order w,int i,int j,int mode){
      bool early=std::find(w.begin(),w.end(),13)-w.begin()<13;
      if(!early&&abs(i-j)>9)return;
      if(!words.insert(w).second)return;
      Z s=score(w);
      if(s>best)best=s;
      if(s+4125>=target&&++failures<6){printf("[FAIL] move %d %d %d margin %lld\n",i+1,j+1,mode,(long long)(target-s));fflush(stdout);}
  };
  for(int i=0;i<25;i++)for(int j=0;j<25;j++)if(i!=j){
    auto w=base;
    if(i<j)std::rotate(w.begin()+i,w.begin()+i+1,w.begin()+j+1);
    else std::rotate(w.begin()+j,w.begin()+i,w.begin()+i+1);
    test(w,i,j,0);
    if(i<j){w=base;std::swap(w[i],w[j]);test(w,i,j,1);}
  }
  if(words.size()!=611)return 2;
  for(int j=0;j<=20;j++){
    Order w=base;
    while(std::next_permutation(w.begin()+j,w.begin()+j+5))test(w,j,j+4,2);
  }
  for(int i=0;i<24;i++)for(int j=i+4;j<24;j++){
    Order w=base;std::swap(w[i],w[i+1]);std::swap(w[j],w[j+1]);test(w,i,i+1,3);
  }
  printf("[%s] distinct=%zu target=%lld best=%lld gap=%lld failures=%d\n",best+4125<target?"PASS":"FAIL",words.size(),(long long)target,(long long)best,(long long)(target-best),failures);fflush(stdout);
  Order rival={1,2,16,14,15,3,4,5,6,7,8,9,13,10,11,12,0,17,18,19,20,21,22,23,24};
  Z better=score(rival);
  printf("[%s] early rival=%lld gap=%lld\n",better>target+25?"PASS":"FAIL",(long long)better,(long long)(better-target));
  auto far=base;std::swap(far[4],far[14]);
  Z b=score(far);printf("[%s] radius 10 gap=%lld\n",b>target+25?"PASS":"FAIL",(long long)(b-target));
  return (words.size()==2638&&best+4125<target&&better>target+25&&b>target+25)?0:1;
}
