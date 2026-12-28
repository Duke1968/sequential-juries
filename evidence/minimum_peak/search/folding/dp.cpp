#include <cmath>
#include <cstdio>
#include <algorithm>
#include <cstring>
using namespace std;
constexpr int Q=13,K=25,M=16;
struct Val{double f,d;};
struct P{double c[M+1],gh[M+1],mu[M+1];};
struct Branch{int child;double mat[M+1][M+1],p,q,dp,dq,dh;};
struct Cell{double mid,s;P v[Q];int nj;Branch b[2];};
struct Layer{int m,deg;double knots[M+4];Cell w[M+4];};
Layer lay[26];
int n,beg;
double g[26],h[26];
inline int findcell(const Layer&l,double x){
    int j=0;while(j+1<l.m&&x>=l.knots[j+1])j++;
    return j;
}
void build(){
 auto&z=lay[n];z.m=1;z.deg=1;z.knots[0]=0;z.knots[1]=2;
 z.w[0].mid=1;z.w[0].s=1;
 for(int k=n-1;k>=beg;k--){
    auto&l=lay[k];auto&f=lay[k+1];double a=h[k];
    l.deg=f.deg+1;
    int m=0;l.knots[m++]=0;l.knots[m++]=a;
    for(int i=1;i<f.m;i++){
       double x=f.knots[i];
       l.knots[m++]=x<a?abs(2*x-a):x;
    }
    sort(l.knots,l.knots+m);
    l.m=unique(l.knots,l.knots+m)-l.knots;
    l.knots[l.m]=2;
    for(int i=0;i<l.m;i++){
      auto&w=l.w[i];w.mid=.5*(l.knots[i]+l.knots[i+1]);w.s=.5*(l.knots[i+1]-l.knots[i]);
      w.nj=l.knots[i]>=a?1:2;
      int miny=max(0,k-12),maxy=min(k,12);
      for(int y=miny;y<=maxy;y++)memset(&w.v[y],0,sizeof(P));
      for(int j=0;j<w.nj;j++){
        auto&b=w.b[j];int e=j?-1:1;
        double alpha=w.nj==1?1.:.5*e,beta=w.nj==1?0.:.5*a;
        double xx=alpha*w.mid+beta;
        b.child=findcell(f,xx);auto&o=f.w[b.child];
        double d=alpha*w.s/o.s,u=(xx-o.mid)/o.s;
        b.p=w.nj==1?1.:.5*(1+e*w.mid/a);b.q=w.nj==1?0.:.5*e*w.s/a;
        b.dp=w.nj==1?0.:-.5*e*w.mid/(a*a);b.dq=w.nj==1?0.:-b.q/a;
        b.dh=w.nj==1?0.:.5/o.s;
        b.mat[0][0]=1.;
        for(int r=1;r<=f.deg;r++){
          b.mat[r][0]=u*b.mat[r-1][0];
          for(int c=1;c<r;c++)b.mat[r][c]=u*b.mat[r-1][c]+d*b.mat[r-1][c-1];
          b.mat[r][r]=d*b.mat[r-1][r-1];
        }
        for(int y=miny;y<=maxy;y++){
          int t=j?k+1-y:y+1;auto&v=w.v[y];
          double a0[M+1]={},a1[M+1]={};
          if(k+1==n||t==13){
             a0[0]=xx;a0[1]=alpha*w.s;a1[0]=w.nj==1?0.:.5;
          }else{
             auto&child=o.v[t];
             for(int r=0;r<=f.deg;r++){
                double x0=child.c[r],x1=b.dh*(r+1)*child.c[r+1];
                for(int c=0;c<=r;c++){
                   a0[c]+=x0*b.mat[r][c];
                   a1[c]+=x1*b.mat[r][c];
                }
             }
          }
          for(int c=0;c<=f.deg;c++){
             v.c[c]+=b.p*a0[c];v.c[c+1]+=b.q*a0[c];
             v.gh[c]+=b.dp*a0[c]+b.p*a1[c];
             v.gh[c+1]+=b.dq*a0[c]+b.q*a1[c];
          }
        }
      }
    }
 }
}
void back(){
 for(int k=beg;k<n;k++){
    auto&l=lay[k];auto&f=lay[k+1];
    for(int i=0;i<l.m;i++){
       auto&w=l.w[i];
       for(int y=max(0,k-12);y<=min(k,12);y++){
          auto&v=w.v[y];if(!v.mu[0])continue;
          for(int c=0;c<=l.deg;c++)g[k]+=v.gh[c]*v.mu[c];
          if(k+1==n)continue;
          for(int j=0;j<w.nj;j++){
             int t=j?k+1-y:y+1;if(t==13)continue;
             auto&b=w.b[j];auto&o=f.w[b.child].v[t];
             double u[M+1];
             for(int c=0;c<=f.deg;c++)u[c]=b.p*v.mu[c]+b.q*v.mu[c+1];
             for(int r=0;r<=f.deg;r++){
                double v1=0;
                for(int c=0;c<=r;c++)v1+=b.mat[r][c]*u[c];
                o.mu[r]+=v1;
             }
          }
       }
    }
 }
}
Val rec(int k,int y,double x,double m){
 if(k==n||y==13)return {x,1};
 if(k==beg){
    auto&l=lay[k];auto&w=l.w[findcell(l,x)];auto&v=w.v[y];
    double u=(x-w.mid)/w.s,mu=m,s=0,d=0,r=1;
    for(int c=0;c<=l.deg;c++){
        v.mu[c]+=mu;mu*=u;
        s+=v.c[c]*r;
        if(c<l.deg)d+=(c+1)*v.c[c+1]*r;
        r*=u;
    }
    return {s,d/w.s};
 }
 double a=h[k];if(x>=a)return rec(k+1,y+1,x,m);
 double p=.5*(1+x/a),q=1-p;
 auto u=rec(k+1,y+1,(x+a)/2,m*p);
 auto v=rec(k+1,k+1-y,(a-x)/2,m*q);
 double diff=(u.f-v.f)/(2*a);
 g[k]+=m*(.5*(p*u.d+q*v.d)-diff*x/a);
 return {p*u.f+q*v.f,diff+.5*(p*u.d-q*v.d)};
}
extern "C" double score(const char*w,double*x,double*z,double delta,int up,int down,int fast){
 n=strlen(w);
 for(int i=0;i<n;i++){g[i]=0;h[i]=x[w[i]-65];}
 h[up]+=delta;h[down]-=delta;
 beg=fast?min(n,max(11,n-14)):n;
 if(beg<n)build();
 auto a=rec(1,1,h[0]/2,1.);g[0]=a.d/2;
 if(beg<n)back();
 for(int i=0;i<n;i++){z[w[i]-65]+=g[i];z[32+i]=g[i];}
 z[27]=g[up]-g[down];
 return a.f;
}
