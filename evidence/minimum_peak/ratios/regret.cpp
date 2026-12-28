#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=long long;
constexpr int N=128;
constexpr I S=1<<22;
int k;I M[8][9][9][N+1];
I up(I x,I y){return (x+y-1)/y;}
void dp(){
 for(int r=1;r<=k-1;r++)for(int i=0;i<=k+1;i++)for(int l=0;l<=k+1;l++){
 auto& F=M[r][i][l];
 F[N]=0;
 for(I x=N-1;x>=0;x--){
   I ans=F[x+1];
   if(i==k+1||l==k+1){
     I p=1,q=2;for(int t=1;t<r;t++){p*=3;q*=4;}
     ans=max(ans,S*(N-x)/N - S*p*(N*N-x*x)/(q*N*N));
   }else if(max(i,l)+r>k+1){
      auto& A=M[r-1][i+1][l];auto& D=M[r-1][l+1][i];
      ans=max(ans,A[x]);
      for(I h=x;h<N;h++){
       I a=max(x,4*N*N*(x+h)/(8*N*N+x*(h-x)));
       I e=max(0LL,h-x-1)/2;
       I lo=h<=x+1?0:S*(h-x-1)*(8*N*N-(x+1)*(h+x+2))/(16*N*N*h);
       I hi=up(S*(h+1-x),2*(h+1));
       I p=D[e]>A[a]?hi:lo;
       ans=max(ans,up(p*D[e]+(S-p)*A[a],S));
      }
   }
   F[x]=ans;
 }
 }
}

int U=128;
I cost(int T,int j,int B,int den,int Y,I budget){
 I hist[128];int n=k+1-j;
 for(int w=0;w<(1<<n);w++){
   int s=w&1,run=1;while(run<n&&((w>>run)&1)==s)run++;
   int count=__builtin_popcount(w);
   int i=s?count:n-count,l=n-i;
   I a=(1<<run);
   I yy=min<I>(N*(a-1)/a,N*Y/U);
   I z=min<I>(N,(den*N-B*yy)/(2*B)); 
   I F=0;for(int x=z;x<N;x++)F=max(F,(x+1)*M[T][l+1][i][x]);
   hist[w]=F;
 }
 sort(hist,hist+(1<<n));I v=0,q=budget;
 for(int w=(1<<n)-1;w>=0 && q>0;w--) {I m=min(q,S<<(j-1));v+=m*hist[w];q-=m;}
 return v;
}

using W=__int128;
int main(){
 // Integer B per 1000 by number of voters following strongest.
 constexpr int limits[4][7]={{500,500,500,500},{500,500,500,496,444},
    {500,500,500,471,417,387},{500,500,500,453,398,374,361}};
 constexpr I den=1000;
 for(k=4;k<=7;k++){
 dp();
 for(int T=0;T<=k-1;T++){
   I b=limits[k-4][T];
   for(int Y=1;Y<=U;Y++){
     I p=1,q=1;
     for(int r=0;r<k;r++){p*=max(U/2,U-((U-Y+1)<<r));q*=U;}
     I budget=(W(S)*q+p-1)/p;
     W best=0; I c=(1LL<<60);
     for(int j=1;j<=k;j++){
       c=min(c,cost(T,j,b,den,Y,budget));
       best+=W(c)<<(k-j);
     }
     W lhs=W(best)*8*b*b*U;
     W rhs=W(N)*S*S*(1<<k)*(4*den*den*U+b*b*U-8*b*den*max(Y,U/8));
     if(lhs>=rhs){
       printf("[FAIL] n=%d T=%d B=%lld Y=%d\n",2*k+1,T,b,Y);
       return 1;
     }
   }
   printf("[PASS] n=%d T=%d B=%lld/1000\n",2*k+1,T,b);
 }
 }
}
