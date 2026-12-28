// Deficit certificate for the full 27-voter instance.
// Work with expected deficit 1-|x|, and condition on the current favorite.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
using namespace std;
using Int=long long;
using Wide=__int128_t;
constexpr int mesh=256, types=6, n=27, quota=14;
constexpr Int mag=1LL<<35, step=mag/mesh, unit=1LL<<41, total=1LL<<60;
constexpr int ability[]={36,47,89,165,250,256};
constexpr int amounts[]={12,1,1,1,3,9};
constexpr int places[]={1,13,26,52,104,416};
constexpr int inventories=4160;
Wide cutoff, nearest=Wide(total)*unit; const string target="123455666666666511111111111";
void test(bool ok){if(!ok){puts("[FAIL] independent deficit audit");exit(1);}}

struct Curve {
    Int d[mesh+1];
    Int below(Int x) const {
        int j=x/step; if(j==mesh)return d[j];
        Int r=x%step;
        return Int((Wide(d[j])*(step-r)+Wide(d[j+1])*r)/step);
    }
    Int twice(int j) const {return d[j/2]+d[(j+1)/2];}
};
struct Node {
    int left, code;
    Curve *f[14][14]{};
    Curve*& at(int a,int b){
        return f[max(0,left-a)][max(0,left-b)];
    }
    Curve* prepare(int a,int b);
} graph[inventories];
Curve stop;
bool available(int code,int i){return (code/places[i])%(amounts[i]+1);}
Curve* Node::prepare(int a,int b) {
    if(!left||!a||!b)return &stop;
    Curve*& cur=at(a,b);
    if(cur)return cur;
    a=min(a,left); b=min(b,left);
    cur=new Curve;
    fill_n(cur->d,mesh+1,unit);
    for(int j=0;j<types;++j)if(available(code,j)){
        Node& child=graph[code-places[j]];
        const Curve &keep=*child.prepare(a-1,b), &turn=*child.prepare(b-1,a);
        int h=ability[j]*(mesh/256);
        for(int i=h;i<=mesh;++i)cur->d[i]=min(cur->d[i],keep.d[i]);
        Int prev=0,prevDiff=0;
        for(int i=0;i<=h;++i){
            Int A=keep.twice(h+i),B=turn.twice(h-i);
            Int raw=4*((h+i)*A+(h-i)*B);
            if(i>0){
                Int correction=max(0LL,A-B-prevDiff);
                auto lower=[&](int p,Int num){
                    test(num>=correction);
                    cur->d[p]=min(cur->d[p],(num-correction)/(16*h));
                };
                lower(i-1,prev);
                lower(i,raw);
            }
            prevDiff=A-B;
            prev=raw;
        }
    }
    return cur;
}
struct History {Int x,p; int a,b;};
vector<History> frontier[n+1];
string word;
Int survivors=0,pruned=0,covered=0;
Int combinations[inventories];
Wide fixed(int i, Int x, Int p, int a,int b){
    if(!a||!b||i==n)return Wide(p)*(mag-x)*(unit/mag);
    Int h=ability[target[i]-'1']*(mag/256);
    if(x>=h)return fixed(i+1,x,p,a-1,b);
    Int q=Int(Wide(p)*(h-x)/(2*h));
    return fixed(i+1,(h-x)/2,q+1,b-1,a)+fixed(i+1,(h+x)/2,p-q,a-1,b);
}
void branch(int code,Wide done){
    int l=graph[code].left;
    if(!l){
        if(word!=target)printf("[FAIL] rival %s\n",word.c_str());
        test(word=="123455666666666511111111111");
        ++survivors; ++covered;
        return;
    }
    for(int j=types-1;j>=0;--j)if(available(code,j)){
        Node &child=graph[code-places[j]];
        auto& next=frontier[l-1];
        next.clear();
        Wide ended=done,open=0;
        auto send=[&](Int x,Int p,int a,int b){
            if(!p)return;
            if(!a||!b||l==1)ended+=Wide(p)*(mag-x)*(unit/mag);
            else{
                open+=Wide(p)*child.at(a,b)->below(x);
                next.push_back({x,p,a,b});
            }
        };
        Int h=ability[j]*(mag/256);
        for(auto [x,p,a,b]:frontier[l]){
            if(x>=h)send(x,p,a-1,b);
            else{
                Int q=Int(Wide(p)*(h-x)/(2*h));
                send((h-x)/2,q,b-1,a);
                send((h+x)/2,p-q-1,a-1,b);
            }
        }
        if(ended+open>cutoff){
            nearest=min(ended+open,nearest); ++pruned;
            covered+=combinations[child.code];
        } else {
            word.push_back('1'+j);
            branch(child.code,ended);
            word.pop_back();
        }
    }
}
int main(){
    for(int i=0;i<=mesh;++i)stop.d[i]=unit-i*(unit/mesh);
    combinations[0]=1;
    for(int c=0;c<inventories;++c){
        graph[c].code=c;
        for(int i=0;i<types;++i){
            graph[c].left+=(c/places[i])%(amounts[i]+1);
            if(available(c,i))combinations[c]+=combinations[c-places[i]];
        }
    }
    cutoff=fixed(0,0,total,quota,quota);
    test(cutoff < (Wide(total)*unit/1000000000)*19338301);
    puts("[PASS] target deficit below 19338301/1000000000");
    graph[inventories-1].prepare(quota,quota);
    frontier[n].push_back({0,total,quota,quota});
    branch(inventories-1,0);
    test(survivors==1 && covered==10440746316000LL);
    printf("[PASS] %lld words, %lld prefixes pruned, sole survivor has types 123455666666666511111111111\n",covered,pruned);
    test(nearest-cutoff > (Wide(total)*unit/1000000000+1)*9);
    puts("[PASS] margin above 9/1000000000");
}
