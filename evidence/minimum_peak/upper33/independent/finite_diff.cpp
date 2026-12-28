// Dyadic fixed-point verification of all exceptional stopped scores and a centered perturbation.
#include <cstdio>
#include <iostream>
#include <algorithm>
#include <string>
#include <set>
#include <cstdint>
#include <array>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr int n=21, quota=17;
constexpr I D=I(1)<<55,T=I(1)<<60,EPS=I(1)<<(55-34);
constexpr I lim=228115430492774LL;
const string target=string("abc")+string(16,'U')+"de";
void require(bool cond){if(!cond){puts("[FAIL] arithmetic invariant");exit(1);}}
I a[n];
bool smooth=false;
I rec(int i,int y,I x){
    if(i==n||y>=quota||i-y>=quota){
        if(smooth)require(abs(x)>EPS);
        return abs(x)*(T/D);
    }
    I h=a[i];
    if(smooth)require(abs(abs(x)-h)>EPS);
    if(abs(x)>=h)return rec(i+1,y+(x>0),x);
    I u=h+x,v=h-x;
    require(!(u&1)&&!(v&1));
    I up=rec(i+1,y+1,u/2),down=rec(i+1,y,-v/2);
    return I((W(u)*up+W(v)*down)/(u+v));
}
I run(const string& w,int pos=-1,I step=0){
   int i=0;
   for(char c:w){
      int num= c=='U'?64:c=='a'||c=='d'?5:c=='b'?10:c=='c'?24:c=='e'?13:0;
      require(i<n&&num);
      a[i]=num*(D/64)+(i==pos?step:0);
      i++;
   }
   require(i==n);
   return rec(0,0,0);
}
int main(){
  set<string> Wds;
  string w;while(cin>>w) Wds.insert(w);
  require(Wds.size()==22&&Wds.count(target));
  smooth=true;
  I ref=run(target);require(T-ref<lim*(T/D));
  smooth=false;
  I next=0;
  for(const auto&v:Wds)if(v!=target)next=max(next,run(v));
  require(ref-next-n>(T>>24));
  I early=-T,late=0;
  for(int i=3;i<=17;i++){
      I d=run(target,i,EPS)-run(target,i,-EPS);
      if(i<17)early=max(early,d);else late=d;
  }
  require(late-early>(I(1)<<15)+(I(1)<<8));
  printf("[PASS] target deficit upper %lld / 2^60, other margin lower %lld / 2^60, gradient separation lower %lld / 2^27\n",(long long)(T-ref),(long long)(ref-next-n),(long long)(late-early-256));
}
