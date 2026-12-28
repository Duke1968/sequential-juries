#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
using namespace std;
constexpr int L=24;
using A=array<double,L>;
int n,r,Q;
double t;
A a,g;
struct V{double v,d;};
template<bool G> 
V go(int i,int yes,double x,double m){
 if(yes==Q||i-yes==Q||i==r)return {abs(x),copysign(1.,x)};
 double h=a[i];
 if(abs(x)>=h)return go<G>(i+1,yes+(x>0),x,m);
 double u=2+t*x*(h-x),w=2-t*x*(h+x);
 double y=(x+h)/u,z=(x-h)/w;
 double p=(h+x)*u/(4*h),q=1-p;
 auto A=go<G>(i+1,yes+1,y,p*m);
 auto B=go<G>(i+1,yes,z,q*m);
 double v=p*A.v+q*B.v;
 if(!G)return {v,0};
 double j=p*A.d/u,k=q*B.d/w;
 double ph=x*(t*(h*h+x*x)-2)/(4*h*h);
 double px=(2+t*(h*h-3*x*x))/(4*h);
 g[i]+=m*(ph*(A.v-B.v)+j*(1-t*x*y)-k*(1-t*x*z));
 return {v,px*(A.v-B.v)+j*(1-t*(h-2*x)*y)+k*(1+t*(h+2*x)*z)};
}
template<bool G>
double solve(){
 if(G)g.fill(0);
 auto v=go<G>(1,1,a[0]/2,1);
 if(G)g[0]=v.d/2;
 return v.v;
}
struct Hit{
 long long tests=0,words=0;
 double margin=-1e100,early=0,late=0,time=0;
 int posE=-1,posL=-1;
 A w{};
};
Hit hits[4];
void profile(int h,int w,double x,double y,int yc){
 r=h+w;if(r<=Q)return;
 auto &B=hits[w];B.tests++;
 for(int i=0;i<r;i++)a[i]=(i<w-yc?x:i<w?y:1.);
 double top=-1e6,early=-1e6,late=-1e6;
 int posE=0,posL=0;
 A winner{};
 do{
    B.words++;
    double v=solve<false>();
    if(v<top-1e-11)continue;
    if(v>top+1e-11){top=v;early=late=-1e6;}
    solve<true>();
    for(int i=0;i<Q;i++)if(a[i]==1&&g[i]>early){early=g[i];posE=i;}
    for(int i=Q;i<r;i++)if(a[i]==1&&g[i]>late){late=g[i];posL=i;winner=a;}
 }while(next_permutation(a.begin(),a.begin()+r));
 if(late-early>B.margin){
    B.margin=late-early;B.early=early;B.late=late;B.time=t;B.posE=posE;B.posL=posL;
    B.w=winner;for(int i=r;i<L;i++)B.w[i]=0;
 }
}
int main(int argc,char** argv){
 n=atoi(argv[1]);Q=n/2+1;int cnt=atoi(argv[2]);mt19937_64 rng(8099+n);
 auto U=[&](){return (rng()>>11)*0x1p-53;};
 for(int m=0;m<cnt;m++){
 t=m%4==0?0.:m%4==1?1.:U();
 double y=0.05+.94*U(),x=y*(0.03+.94*U());
 for(int w=0;w<=3;w++)for(int r=Q+1;r<=n;r++){
    if(!w && m%4<2&&m>=2)continue;
    profile(r-w,w,x,y,w>1?1+(w==3&&(m%2)):w);
 }
 }
 for(int i=0;i<=3;i++){
    auto b=hits[i];
    printf("[%s] n=%d s=%d count=%lld programs=%lld delta=%.10g Early%d=%.8g Late%d=%.8g t=%.8g pattern=",b.margin>=-1e-10?"FAIL":"PASS",n,i,b.tests,b.words,b.margin,b.posE+1,b.early,b.posL+1,b.late,b.time);
    for(int j=0;j<n;j++)printf("%.8g,",b.w[j]);puts("");fflush(stdout);
 }
}
