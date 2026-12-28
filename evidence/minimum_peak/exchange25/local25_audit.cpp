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
  int scale=id>=4&&id<=14?1024:id==2?280:id==3?528:id==15?864:id==16?888:id==17?792:228;
  int rank=0;
  if(scale==1024)rank=id-4;
  if(scale==228){
     int low[]={25,24,23,22,18,21,19,20,1};
     rank=find(low,low+9,id)-low;
  }
  return scale*(D/1024)+16*rank+(id==14?1024:0);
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

#include <set>
int main(){
 Order base;for(int i=1;i<=25;i++)base.push_back(i);
 Mass t=score(base),best=0;
 set<Order> words;
 for(int i=0;i<25;i++)for(int j=0;j<25;j++)if(i!=j){
    bool near=abs(i-j)<=9;
    if(near||(i==13&&j<13)||(i<13&&j>=13)){
       Order w=base;w.erase(w.begin()+i);w.insert(w.begin()+j,i+1);words.insert(w);
    }
    if(i<j&&(near||(j==13&&i<13))){
       Order w=base;swap(w[i],w[j]);words.insert(w);
    }
 }
 if(words.size()!=611)return 2;
 for(int j=0;j<21;j++){
   for(int k=1;k<=119;k++){
     auto w=base;
     int m=k;
     for(int i=4;i>=1;i--){
       int a=m%(i+1);
       m/=i+1;
       swap(w[j+i],w[j+i-a]);
     }
     words.insert(w);
   }
 }
 for(int i=1;i<=24;i++)for(int j=i+1;j<=24;j++){
   auto w=base;swap(w[i-1],w[i]);swap(w[j-1],w[j]);words.insert(w);
 }
 for(auto&w:words)best=max(best,score(w));
 Order far=base;swap(far[4],far[14]);
 Mass d=score(far);
 Mass b=score({2,3,17,15,16,4,5,6,7,8,9,10,14,11,12,13,1,18,19,20,21,22,23,24,25});
 bool ok=words.size()==2638 && t>best+2*err+4100*(M>>60) && b>t+2*err+4100*(M>>60) && d>t+2*err+4100*(M>>60);
 printf("[%s] moves %zu forward gaps units 2^-60 %lld %lld %lld\n",ok?"PASS":"FAIL",words.size(),(long long)((t-best)>>12),(long long)((b-t)>>12),(long long)((d-t)>>12));
 return !ok;
}
