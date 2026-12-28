// Independent integer bound on the marginal derivative in the winning type.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr int n=20,Q=16;
constexpr I X=I(1)<<30,G=I(1)<<52;
constexpr array<int,n> ord={108,184,408,1023,1023,1023,1023,1023,1023,1024,1024,1024,1024,1024,1024,1024,1024,1023,108,200};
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
    I h=ord[i]*(X/1024);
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
    for(int i=0;i<Q;i++)if(ord[i]==1024)early=max(early,grads[i]);
    W diff=grads[16]-early;
    require(diff>0&&diff*100000>W(13)*G*G,"marginal gap");
    printf("[PASS] winner checked at %lld nodes, position 17 beats each early unit by >0.00012, normalized score floor %lld/10^10\n",nodes,(long long)(W(root.v)*10000000000LL/G));
}
