// Exact upper bound on all assignments via adaptive Bellman caps and integer branch-and-bound.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr int k=13,Q=14,n=27,A=6,C=13*2*2*2*4*10,N=256;
constexpr I M=I(1)<<52,G=I(1)<<38,X=I(1)<<35,J=X/N;
constexpr int count0[A]={12,1,1,1,3,9};
constexpr int h[A]={36,47,89,165,250,256};
const string target="123455666666666511111111111";
int stride[A];
void require(bool b, const char*msg){
    if(!b){printf("[FAIL] %s\n",msg);exit(1);}
}
inline int count(int c,int j){return c/stride[j]%(count0[j]+1);}
struct Grid{
    I f[2*N+1];
    I at(I x)const{
        const int u=int((x+X)/J);
        if(u==2*N)return f[u];
        const I rem=(x+X)%J;
        return I((W(J-rem)*f[u]+W(rem)*f[u+1]+J-1)/J);
    }
};
Grid* ub[C][14][14];
int numg=0;

// r, s = 12 minus the number of previous negatives, positives respectively,
// truncated below at -1. The remaining positive quota is left-1-r if r>=0.
Grid* solve(int c,int r,int s){
    r=max(-1,r);s=max(-1,s);
    auto& out=ub[c][r+1][s+1];
    if(out)return out;
    out=new Grid{};++numg;
    int left=0;
    for(int j=0;j<A;j++)left+=count(c,j);
    if(!left||left<=r+1||left<=s+1){
        for(int u=0;u<=2*N;u++)out->f[u]=I(abs(u-N))*(G/N);
        return out;
    }
    for(int j=0;j<A;j++)if(count(c,j)){
        auto& a=*solve(c-stride[j],r,s-1);
        auto& b=*solve(c-stride[j],r-1,s);
        int H=h[j];
        for(int u=0;u<=N-H;u++)out->f[u]=max(out->f[u],b.f[u]);
        for(int u=N+H;u<=2*N;u++)out->f[u]=max(out->f[u],a.f[u]);
        I prevP=0,prevN=0,prevV=0;
        for(int u=N-H;u<=N+H;u++){
            int t=u-N+H,i=N+t/2,l=i-H;
            // P and B are twice the child chord heights at this endpoint.
            I P=a.f[i]+a.f[i+(t&1)],B=b.f[l]+b.f[l+(t&1)];
            I V=t*P+(2*H-t)*B;
            if(t){
                I bow=max<I>(0,(B-prevN)-(P-prevP));
                // Endpoint cap (4V+bow)/(16H) in integer grid ticks.
                out->f[u-1]=max(out->f[u-1],(4*prevV+bow+16*H-1)/(16*H));
                out->f[u]=max(out->f[u],(4*V+bow+16*H-1)/(16*H));
            }
            prevP=P;prevN=B;prevV=V;
        }
    }
    for(I t:out->f)require(t>=0&&t<=2*G,"grid overflow bound");
    return out;
}
struct State{I x,p;int y;};
vector<State> part[n+1];
string word(n,' ');
W lower=0, runner=0;
long long visits[n+1], leaves=0,scans=0,prunes=0,covered=0;
long long words[C];
long long completions(int c){
    if(c==0)return 1;
    if(words[c])return words[c];
    long long v=0;
    for(int j=0;j<A;j++)if(count(c,j)) v+=completions(c-stride[j]);
    return words[c]=v;
}
inline I probabilityTick(I x,I p,int j){
    return I((W(p)*(h[j]*J+x))/(2*J))/h[j];
}
W fixedLower(int i,int y,I x,I p){
    if(!p)return 0;
    if(i==n||y==Q||i-y==Q)return W(p)*abs(x)*(G/X);
    int j=target[i]-'1';I t=h[j]*J;
    if(abs(x)>=t)return fixedLower(i+1,y+(x>0),x,p);
    I u=probabilityTick(x,p,j);
    return fixedLower(i+1,y+1,(x+t)/2,u)+fixedLower(i+1,y,(x-t)/2,p-u-1);
}
void dfs(int c,int i,W fixed){
    ++visits[i];
    if(i==n){
        ++leaves;++covered;
        if(word!=target){
            if(fixed>=lower)printf("[FAIL] surviving rival %s\n",word.c_str());
            require(fixed<lower,"rival margin");
        }
        return;
    }
    for(int j=0;j<A;j++)if(count(c,j)){
        int dd=c-stride[j];
        auto& next=part[i+1];next.clear();
        W score=fixed,bound=0;
        scans+=part[i].size();
        for(auto [x,p,y]:part[i]){
            auto add=[&](I t,I mass,int z){
                if(z==Q||i+1-z==Q||i+1==n){
                    score+=W(mass)*abs(t)*(G/X);return;
                }
                next.push_back({t,mass,z});
                int r=max(0,12-i+z),s=max(0,13-z);
                auto* g=ub[dd][r][s];
                bound+=W(mass)*g->at(t);
            };
            I t=h[j]*J;
            if(abs(x)>=t)add(x,p,y+(x>0));
            else{
                I u=probabilityTick(x,p,j);
                add((x+t)/2,u+1,y+1);
                add((x-t)/2,p-u,y);
            }
        }
        if(score+bound>=lower){word[i]='1'+j;dfs(dd,i+1,score);}
        else{
            ++prunes;covered+=completions(dd);runner=max(runner,score+bound);
        }
    }
}
int main(){
    stride[0]=1;
    for(int j=1;j<A;j++)stride[j]=stride[j-1]*(count0[j-1]+1);
    require(stride[A-1]*(count0[A-1]+1)==C,"multiset size");
    require((int)target.size()==n,"target length");
    for(int j=0;j<A;j++)require(count(target.begin(),target.end(),'1'+j)==count0[j],"target inventory");
    lower=fixedLower(0,0,0,M);
    solve(C-1,12,12);
    part[0].push_back({0,M,0});
    dfs(C-1,0,0);
    require(covered==completions(C-1)&&leaves==1&&runner<lower,"coverage");
    W unit=W(M)*G;
    printf("[PASS] target %s lower floor %lld/10^10; rival upper ceiling %lld/10^10\n",target.c_str(),(long long)(lower*10000000000LL/unit),(long long)((runner*10000000000LL+unit-1)/unit));
    printf("[PASS] covered %lld, prunes %lld, full leaves %lld, history scans %lld, Bellman grids %d, margin floor %lld/10^11\n",covered,prunes,leaves,scans,numg,(long long)((lower-runner)*100000000000LL/unit));
}
