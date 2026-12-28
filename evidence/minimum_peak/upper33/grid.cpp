// Integer lower bounds on deficits of all competing type words.
#include <algorithm>
#include <iostream>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using I = int64_t;
using Wide = __int128;
constexpr int N = 2048;
constexpr I G = I(N)*N, S = I(1)<<55;
constexpr int H = 16;
constexpr int M = 5;
constexpr int levels[M+1] = {5,10,24,5,13,64};
vector<string> special;
using Values = vector<I>;
using Word = pair<string, Values>;
using Pool = vector<Word>;
struct Step { int index; I right, width; };
struct Row { I p, total; Step up, down; };
vector<Row> rows[M+1];
I x(int i) {return G-I(N-i)*(N-i);}

// The child magnitude in grid units is twice_x/2.
Step locate(I twice_x) {
    int lo=0, hi=N;
    while(hi-lo>1) {
        int mid=(lo+hi)/2;
        if(2*x(mid)<=twice_x) lo=mid;
        else hi=mid;
    }
    I right=twice_x-2*x(lo), width=2*(x(hi)-x(lo));
    assert(0<=right && right<=width);
    return {lo,right,width};
}
void prepare() {
    for(int t=0;t<=M;t++) {
        I h=G*levels[t]/64;
        for(int i=0;i<N;i++) {
            I u=x(i);
            if(u>=h) rows[t].push_back({1,1,locate(2*u),locate(0)});
            else rows[t].push_back({h+u,2*h,locate(h+u),locate(h-u)});
        }
    }
}
I weighted(const Values& f, const Step& a, I p, I d) {
    Wide v=Wide(f[a.index])*(a.width-a.right)+Wide(f[a.index+1])*a.right;
    return I(v*p/(Wide(a.width)*d));
}
Values prepend(int t, const Values& f) {
    Values g(N+1,0);
    for(int i=0;i<N;i++) {
        auto& a=rows[t][i];
        g[i]=weighted(f,a.up,a.p,a.total)+weighted(f,a.down,a.total-a.p,a.total);
        assert(0<=g[i] && g[i]<=S);
    }
    return g;
}

bool below(const Values& a, const Values& b) {
    if(a[0]>b[0] || a[N/2]>b[N/2] || a[N-1]>b[N-1])return false;
    for(int i=1;i<N;i++) if(a[i]>b[i])return false;
    return true;
}
void keep(Pool& u, Word w) {
    for(const auto& z:u) if(below(z.second,w.second))return;
    u.erase(remove_if(u.begin(),u.end(),[&](const Word& z){return below(w.second,z.second);}),u.end());
    u.push_back(move(w));
}
bool exceptional(const string& w) {
    for(const auto& s:special)
        if(w.size()<=s.size() && s.compare(s.size()-w.size(),w.size(),w)==0)return true;
    return false;
}
int main(){
    string input;
    while(cin>>input) special.push_back(input);
    assert(!special.empty());
    prepare();
    Values terminal(N+1);
    for(int i=0;i<=N;i++) terminal[i]=(G-x(i))*(S/G);
    vector<Pool> previous(1<<M), current(1<<M);
    for(int h=0;h<=H;h++){
        for(int mask=0;mask<(1<<M);mask++){
            Pool regular,reserved;
            if(!h&&!mask)reserved.emplace_back("",terminal);
            for(int t=0;t<=M;t++){
                if(t==M ? !h : !(mask&(1<<t)))continue;
                if(t==3 && (mask&1)) continue; // name the earlier copy a
                const Pool& source=(t==M ? previous[mask] : current[mask^(1<<t)]);
                for(const auto& z:source){
                    string w=char(t==M?'U':'a'+t)+z.first;
                    if(exceptional(w)) reserved.emplace_back(w,prepend(t,z.second));
                    else keep(regular,{w,prepend(t,z.second)});
                }
            }
            if(h==H && mask==(1<<M)-1){
                assert(reserved.size()==special.size() && !regular.empty());
                I best=S;
                for(const auto& z:regular) best=min(best,z.second[0]);
                if(best<228122625731578LL || reserved.size()!=22) {
                    puts("[FAIL] deficit or exception count");
                    return 1;
                }
                printf("[PASS] competing deficit >= %lld / %lld\n",(long long)best,(long long)S);
                return 0;
            }
            for(auto& z:reserved) regular.push_back(move(z));
            current[mask]=move(regular);
        }
        previous.swap(current);
    }
    return 1;
}
