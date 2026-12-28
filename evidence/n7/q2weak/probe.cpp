#define Q2WEAK_PROBE
#include "verify.cpp"
int main(){
 int m; I l;
 while(scanf("%d",&m)==1){
    edge::Arr b;
    for(auto& v:b){
       if(scanf("%lld",&l)!=1)return 1;
       v=R(l,l+1);
    }
    printf("%lld\n",weak2::score(b,m));
 }
}
