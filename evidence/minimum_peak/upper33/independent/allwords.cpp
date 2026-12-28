// Exhaustive direct type scores via a 9+12 split; no special input and no dominance pruning.
#include <array>
#include <vector>
#include <algorithm>
#include <string>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr I T=I(1)<<42, D=I(1)<<17, C=228115430492774LL;
constexpr int K=9, N=21, J=8*512;
constexpr int num[5]={5,10,24,13,64};
constexpr char alphabet[]="abceU";
constexpr int mult[5]={2,1,1,1,16};
using Counts=array<int,5>;
void require(bool cond){if(!cond){puts("[FAIL] arithmetic invariant");exit(1);}}
array<I,J+1> knots;
using Tab=array<I,J+1>;
struct Intp{
 int i,s,r;
 I apply(const Tab& v)const{
    return ((v[i]*((1<<s)-r)+v[i+1]*r)>>s);
 }
};
Intp locate(I twice){
 int i=min<int>(J-1,upper_bound(knots.begin(),knots.end(),twice/2)-knots.begin()-1);
 int s=__builtin_ctzll(2*(knots[i+1]-knots[i]));
 int r=twice-2*knots[i];
 require((1LL<<s)==2*(knots[i+1]-knots[i])&&r>=0&&r<=(1<<s));
 return {i,s,r};
}
struct Row{Intp a,b;int u,v;};
Row tr[5][J];
void init(){
 int z=0;
 for(int i=0;i<8;i++){
    I step=1<<max(1,7-i);
    
    for(int j=0;j<512;j++){knots[z+1]=knots[z]+step;z++;}
 }
 // 512*(128+64+32+16+8+4+2+2)=131072
 require(knots[J]==D);
 for(int m=0;m<5;m++){
    int h=num[m]*(D/64);
    for(int i=0;i<J;i++){
       int x=knots[i];
       tr[m][i]=x<h?Row{locate(x+h),locate(h-x),h+x,2*h}:Row{locate(2*x),locate(0),1,1};
    }
 }
}
struct Atom{I m; Intp loc;};
struct Hist{I x,mass;};
struct Prefix{string w;vector<Atom> states;};
vector<Prefix> pool[24];
int key(Counts c){return ((c[0]*2+c[1])*2+c[2])*2+c[3];}
void prefix(Counts c,string w,const vector<Hist>& v){
   if(w.size()==K){
       Prefix p{w,{}};
       for(auto a:v)p.states.push_back({a.mass,locate(2*a.x)});
       pool[key(c)].push_back(move(p));return;
   }
   for(int j=0;j<5;j++)if(c[j]){
      I h=num[j]*(D/64);
      vector<Hist> y;
      for(auto a:v){
          if(a.x>=h)y.push_back(a);
          else{
             require(!(a.x%2));
             for(I b:{h+a.x,h-a.x})y.push_back({b/2,(a.mass*b)/(2*h)});
          }
      }
      c[j]--;prefix(c,w+alphabet[j],y);c[j]++;
   }
}
long long cnt=0,cut=0;
I bound=T;
Tab vals[13];
void suffix(Counts c,string w){
  int k=w.size();
  if(k==N-K){
     auto& v=vals[k];
     for(auto& p:pool[key(c)]){
        W a=0;
        for(auto& z:p.states)a+=W(z.m)*z.loc.apply(v);
        cnt++; I val=a/T;
        if(W(val)*(1LL<<55)<=W(C)*T){
           cut++;
           string word=p.w+w;
           word[word.rfind('a')]='d';
           printf("%s\n",word.c_str());
        }else bound=min(bound,val);
     }
     return;
  }
  for(int j=0;j<5;j++)if(c[j]<mult[j]){
     const auto &v=vals[k];auto& out=vals[k+1];
     for(int i=0;i<J;i++){
        const Row& q=tr[j][i];
        out[i]=(q.a.apply(v)*q.u+q.b.apply(v)*(q.v-q.u))/q.v;
     }
     out[J]=0;c[j]++;suffix(c,string(1,alphabet[j])+w);c[j]--;
  }
}
int main(){
  init();
  prefix({2,1,1,1,16},"",{{0,T}});
  for(int i=0;i<=J;i++)vals[0][i]=(D-knots[i])*(T/D);
  suffix({},"");
  require(cnt==1220940);
  fprintf(stderr,"[PASS] %lld words, %lld exceptions, other deficit floor >= %lld / 2^42\n",cnt,cut,(long long)bound);
}
