#include <cmath>
#include <cstdio>
#include <algorithm>
#include <cstdlib>
#include <random>
#include <string>
#include <vector>
using namespace std;
struct P{double v,d;};
constexpr int K=12;
double a[28],g[28];
int n;
template<bool G> P rec(int j,int y,double x,double m){
 if(j==n||y>K||j-y>K)return {fabs(x),copysign(1.,x)};
 double h=a[j];
 if(fabs(x)>=h)return rec<G>(j+1,y+(x>0),x,m);
 if(j==n-1){
    if(G)g[j]+=m*.5*(1-x*x/(h*h));
    return {.5*(h+x*x/h), x/h};
 }
 double p=(h+x)/(2*h),q=1-p;
 auto r=rec<G>(j+1,y+1,.5*(x+h),m*p),s=rec<G>(j+1,y,.5*(x-h),m*q);
 double v=q*s.v+p*r.v;
 if(!G)return {v,0};
 double c=.5*(r.v-s.v)/h;
 g[j]+=m*(.5*(p*r.d-q*s.d)-x*c/h);
 return {v,c+.5*(p*r.d+q*s.d)};
}
extern "C" double score(const char*w,double*x,double*z,double delta){
  n=0;for(int j=0;w[j];j++)a[n++]=x[w[j]-65];
  a[15]+=delta;a[14]-=delta;
  fill(g,g+n,0.);
  double val=rec<true>(0,0,0,1).v;
  for(int j=0;j<n;j++)z[w[j]-65]+=g[j];
  z[31]=g[15]-g[14];
  return val;
}

