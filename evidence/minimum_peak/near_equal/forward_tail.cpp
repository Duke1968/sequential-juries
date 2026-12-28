// Independent signed mass check at squared scale zero. Integer dyadic inputs.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Z=long long;
using W=__int128;
constexpr Z H=Z(1)<<23, U=Z(1)<<56;
constexpr Z B=3*(Z(1)<<15);
using Order=array<Z,15>;
int n,q,cases,relocated,places;
Z score(const Order &a,int i=0,int plus=0,Z x=0,Z mass=U){
  if(!mass)return 0;
  if(plus==q||i-plus==q){
     if((plus==q&&x<=0)||(plus!=q&&x>=0))abort();
     return Z((W(mass)*abs(x))>>(23+i));
  }
  Z h=a[i]<<i;
  if(abs(x)>=h)return score(a,i+1,plus+(x>0),2*x,mass);
  Z pos=Z(W(mass)*(x+h)/(2*h));
  return score(a,i+1,plus+1,x+h,pos)+score(a,i+1,plus,x-h,mass-pos);
}
void check(vector<int> low,int e,int cap){
  ++places;
  auto weak=[&](int i){return find(low.begin(),low.end(),i)!=low.end();};
  int j=q-1;while(weak(j))--j;
  for(int l=q;l<n;l++)if(!weak(l))for(int test=0;test<7;test++){
     Order a{};
     for(int i=0;i<n;i++)a[i]=H-(H>>e)+17*i;
     a[l]=H;
     Z h=H-(H>>cap);
     Z inputs[7][3]={{3,2,1},{h,h-1,h-2},{H/2,H/4,H/8},
          {H/2-1,H/2,H/4+1},{(H-(H>>e))/2,H/8,H/16},{5,h,4},{h,H/2,2}};
     for(unsigned i=0;i<low.size();i++)a[low[i]]=inputs[test][i];
     if(weak(n-2)&&a[n-1]>a[n-2])swap(a[n-1],a[n-2]);
     Order alt=a;
     swap(alt[j],alt[l]);
     Z base=score(a);
     if(score(alt)<=base+2*B){
        ++relocated;
        int r=0;
        for(int i=0;i<n;i++)if(!weak(i))alt[r++]=a[i];
        for(int i:low)alt[r++]=a[i];
        swap(alt[0],*find(alt.begin(),alt.begin()+n,H));
        if(score(alt)<=base+2*B){
           printf("[FAIL] n=%d placement=%d test=%d peak=%d\n",n,places,test,l+1);
           exit(1);
        }
     }
     ++cases;
  }
}
int main(){
  for(int size:{9,11,13,15}){
    n=size;q=(n+1)/2;places=cases=relocated=0;
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
       if(n==9){
          for(int k=j+1;k<n;k++)if(k!=n-2)check({i,j,k},10,7);
       }else if(j!=n-2)check({i,j},n==11?9:n==13?10:11,n==15?8:7);
    }
    if(places!=(n==9?63:n==11?46:n==13?67:92))return 1;
    printf("[PASS] n=%d placements=%d finite comparisons=%d direct=%d\n",n,places,cases,relocated);
  }
}
