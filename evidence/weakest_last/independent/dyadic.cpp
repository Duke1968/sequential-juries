// Exhaustive comparison for a common denominator followed by nine increasing numerators.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using I=long long;
using W=__int128;
constexpr I S=I(1)<<51;
struct R {I l,h;};
struct State {R p,q;int y;};
struct Row {R score; std::string word;};
using Frontier=std::array<State,128>;
std::array<I,9> A;
I D;
std::vector<Row> scores;
I low(W a,W d){return I(a/d-(a%d<0));}
I high(W a,W d){return -low(-a,d);}
I cut(I p,I q,I b,bool upper){
    W x=W(q-p)*D,z=W(p+q)*b;
    if(!z) return upper ? S : -S;
    if(x>=z) return S;
    if(x<=-z) return -S;
    return upper?high(x*S,z):low(x*S,z);
}
R event(I b,I t,I u){
    auto num=[&](I v){return W(S-v)*(W(2)*D*S+W(b)*(S+v));};
    return {low(num(u),W(4)*D*S),high(num(t),W(4)*D*S)};
}
R product(R p,R h){
    return {I((W(p.l)*h.l)>>51),I((W(p.h)*h.h+S-1)>>51)};
}
R other(R h){return {S-h.h,S-h.l};}
std::string word;
void walk(int i,int mask,const Frontier &prev,int n,R old){
    for(int j=0;j<9;++j) if(mask&(1<<j)){
        I b=A[j];
        R score=old;
        Frontier next;
        int m=0;
        auto take=[&](R p,R q,int y){
            if(!p.h&&!q.h)return;
            if(y==5||i+1-y==5){
                R hit=y==5?p:q;
                score.l+=hit.l;score.h+=hit.h;
            }else{
                assert(i<8 && m<128);
                next[m++]={p,q,y};
            }
        };
        for(int k=0;k<n;++k){
            auto [p,q,y]=prev[k];
            I t=cut(p.h,q.l,b,false),u=cut(p.l,q.h,b,true);
            assert(t<=u);
            R f=event(b,t,u),g=event(-b,t,u);
            take(product(p,f),product(q,g),y+1);
            take(product(p,other(f)),product(q,other(g)),y);
        }
        word.push_back(char('0'+j));
        if(i==8)scores.push_back({score,word});
        else walk(i+1,mask^(1<<j),next,m,score);
        word.pop_back();
    }
}
int main(){
    while(std::cin>>D){
        if(D<=0 || D>1000000)return 2;
        I last=0;
        for(I &a:A){
            if(!(std::cin>>a) || a<=last || a>=D)return 2;
            last=a;
        }
        scores.clear();
        for(int j=0;j<9;j++){
            // Condition on an initial positive vote, which has probability 1/2 by symmetry.
            R p=event(A[j],0,0);
            Frontier f;
            f[0]={p,other(p),1};
            word=char('0'+j);
            walk(1,511^(1<<j),f,1,{0,0});
        }
        assert(scores.size()==362880);
        auto win=std::max_element(scores.begin(),scores.end(),
                 [](const Row &x,const Row &y){return x.score.l<y.score.l;});
        I top=0;
        std::string rival;
        for(auto it=scores.begin();it!=scores.end();++it){
            if(it!=win && it->score.h>top){top=it->score.h;rival=it->word;}
        }
        if(win->score.l<=top){
           std::cout<<"[FAIL] unresolved comparison "<<win->word<<' '<<rival<<std::endl;
           return 1;
        }
        std::cout<<"[PASS] unique "<<win->word<<" lower "<<win->score.l<<" others upper "<<top
                 <<" including "<<rival<<" gap ticks "<<win->score.l-top<<std::endl;
    }
}
