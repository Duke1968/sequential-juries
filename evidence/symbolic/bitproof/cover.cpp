#include "secant.hpp"
#include <cinttypes>
using Code=std::array<int,5>;
constexpr Code ADO={2,3,4,1,0},DADO={1,3,4,2,0};
using Domain=std::array<Vec,5>;
using Rank=std::array<F,6>;
Rank forms(const Domain&d){return {F(d[0]),F(d[1]),F(d[2]),F(d[3]),1,F(d[4])};}
Args at(const Rank&a,Code o){return {a[o[0]],a[o[1]],a[o[2]],a[o[3]],a[o[4]],a[5]};}
long long cnt[10],nodes=0;
int depth=0;
long long coefficients=0;
Code R;
constexpr long long limit=3000000;
std::FILE* output=nullptr;
std::string path;
int accept(int kind, Code target, const F& lower){
    assert(lower.low()>=(kind==0?0:1));
    if(output){
        const char* types[]={"inactive","direct","secant"};
        for(int rank:R)fprintf(output,"%d",rank);
        fprintf(output," %s %s ",path.c_str(),types[kind]);
        for(int rank:target)fprintf(output,"%d",rank);
        fprintf(output," %d",n);
        for(int i=0;i<n;i++)fprintf(output," %" PRId64,lower.l[i]);
        fprintf(output,"\n");
    }
    return kind;
}
int certify(const Domain&d){
    Rank a=forms(d);
    F slack=4-8*a[R[3]]-3*a[R[1]];
    if(slack.low()>=0)return accept(0,ADO,slack); // suffix vanishes
    auto b=at(a,R);
    Code C=R==Code{0,1,4,3,2}?Code{0,2,4,3,1}:R==Code{0,2,4,3,1}?Code{1,2,4,3,0}:DADO;
    bool first=C[0]!=R[0];
    int i=first?0:1,j=C[3]!=R[3]?3:4;
    Code swapped=R;std::swap(swapped[i],swapped[j]);
    assert(C==swapped&&C[i]>R[i]);
    try {
        auto q=secant(b,at(a,C),first,C[3]!=R[3]?-1:0,C[4]!=R[4]?-1:0);
        if(q.low()>0)return accept(2,C,q);
    }catch(Large&){}
    try {
        auto v=merit(b);
        for(Code c:{ADO,DADO}){
            auto p=merit(at(a,c));
            if((p-v).low()>0)return accept(1,c,p-v);
        }
    }catch(Large&){}
    return -1;
}
void summary(){
    printf("%lld nodes, %lld inactive, %lld direct, %lld secant, %lld positive coefficients, depth %d\n",nodes,cnt[0],cnt[1],cnt[2],coefficients,depth);
}
struct Fan{Z origin[5]={}, scale[5]={S,S,S,S,S};};
// Each equal-origin block is one ordered simplex. The scale t is independent.
int end(const Fan& f,int j){
    int k=j+1;
    while(k<4 && f.origin[j]==f.origin[k] && f.scale[j]==f.scale[k])k++;
    return k;
}
// Enumerate products of the ordered-simplex vertices.
Domain chart(const Fan& f){
    Domain d{};
    n=1;
    for(int j=0;j<5;){
        int k=end(f,j);
        for(int a=0;a<=k-j;a++){
            for(int i=0;i<j;i++) for(int m=0;m<n;m++) d[i][a*n+m]=d[i][m];
            for(int i=j;i<k;i++) for(int m=0;m<n;m++) d[i][a*n+m]=f.origin[i]+(i-j<a?0:f.scale[i]);
        }
        n*=k+1-j; j=k;
    }
    assert(n<=32);
    return d;
}
long long edges;
void prove(Fan f,int h){
    nodes++;
    depth=max(h,depth);
    int done=certify(chart(f));if(done>=0){++cnt[done];if(done)coefficients+=n;return;}
    Z score=-1;
    int r=-1;
    for(int j=0;j<5;){
        int k=end(f,j);
        int weights[5]={2,3,4,4,1};
        Z cost=f.scale[j]*weights[k-1];
        if(cost>score) r=j,score=cost;
        j=k;
    }
    if(h>=100||nodes>=limit||f.scale[r]<=1){
        puts("[FAIL] remaining product");
        exit(2);
    }
    int k=end(f,r);
    for(int j=r;j<k;j++)f.scale[j]/=2;
    // Every possible count of ranks in the lower half.
    for(int a=k;a>=r;a--){
        if(a<k)f.origin[a]+=f.scale[a];
        path.push_back(char('0'+a-r));
        edges++;prove(f,h+1);
        path.pop_back();
    }
}
int main(int argc,char**argv){
    assert(argc==2||argc==3);
    std::string id=argv[1];
    assert(id=="01432"||id=="02431"||id=="03421"||id=="12430");
    for(int i=0;i<5;i++)R[i]=id[i]-'0';
    if(argc==3){output=fopen(argv[2],"a");assert(output);}
    prove(Fan{},0);
    assert(edges+1==nodes);
    if(output){int status=fclose(output);assert(status==0);}
    printf("[PASS] %s ",argv[1]);summary();
}
