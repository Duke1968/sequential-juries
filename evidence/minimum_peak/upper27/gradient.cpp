// Independent integer bound on the marginal derivative in the winning type.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr int n=27,Q=14;
constexpr I X=I(1)<<35,G=I(1)<<52;
constexpr array<int,n> ord={36,47,89,165,250,250,256,256,256,256,256,256,256,256,256,250,36,36,36,36,36,36,36,36,36,36,36};
W grads[n]{};
long long nodes=0;
void require(bool b, const char*msg){
    if(!b){printf("[FAIL] %s\n",msg);exit(1);}
}
struct Vertex{I v,d;};
Vertex visit(int i,int y,I x,I mass){
    ++nodes;
    if(i==n||y==Q||i-y==Q){
        require(x!=0,"zero terminal");
        return {abs(x)*(G/X), x>0?G:-G};
    }
    I h=ord[i]*(X/256);
    require(abs(x)!=h,"threshold contact");
    if(abs(x)>h)return visit(i+1,y+(x>0),x,mass);
    require((x+h)%2==0,"posterior grid");
    I weightP=I(W(mass)*(h+x)/(2*h)),weightN=I(W(mass)*(h-x)/(2*h));
    auto [u,a]=visit(i+1,y+1,(x+h)/2,weightP);
    auto [v,b]=visit(i+1,y,(x-h)/2,weightN);
    I val=I((W(h+x)*u+W(h-x)*v)/(2*h));
    I dx=I((2*W(X)*(u-v)+W(h+x)*a+W(h-x)*b)/(4*h));
    require(0<=val&&val<=G&&abs(dx)<=10*G,"bound");
    if(h==X){
        I dh=I((2*W(x)*(v-u)+W(h+x)*a-W(h-x)*b)/(4*h));
        require(abs(dh)<=6*G,"ability derivative");
        grads[i]+=W(mass)*dh;
    }
    return {val,dx};
}
int main(){
    auto root=visit(0,0,0,G);
    W early=0;
    for(int i=0;i<Q;i++)if(ord[i]==256)early=max(early,grads[i]);
    W diff=grads[14]-early;
    require(diff>0&&diff*1000000>W(408)*G*G,"marginal gap");
    printf("[PASS] winner checked at %lld nodes, position 15 beats each early unit by >0.000407, normalized score floor %lld/10^10\n",nodes,(long long)(W(root.v)*10000000000LL/G));
}
