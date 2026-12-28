// Numerical exploration only, not a proof. C++17.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <cstdint>
#include <random>
#include <string>
#include <limits>
#include <vector>
using namespace std;
using A=array<double,7>;
struct State { double m,p; int l; };
struct Score {
    double best=-1,second=-1;
    int top=-1,next=-1;
    void add(double v,int o) {
        if(v>best) { second=best; next=top; best=v; top=o; }
        else if(v>second) { second=v; next=o; }
    }
};
struct Eval {
    A a,rec;
    double t;
    Score out;
    void set(const A &b){
        t=b[6]*b[6]; out=Score();
        for(int i=0;i<7;i++){a[i]=b[i]/b[6];rec[i]=0.25/a[i];}
    }
    template<int d> inline double extend(const State* prev, int n, int k, State *next, int &nn) const {
        const double b=a[k], c=rec[k];
        double sum=0; nn=0;
        for(int i=0;i<n;i++){
            const double m=prev[i].m, p=prev[i].p; int l=prev[i].l;
            if(m>=b) {
                if(d+1+l+1<8) next[nn++]={m,p,l+1}; continue;
            }
            double u=b+m, v=b-m;
            sum+=p*v*v;
            if(d+1+l+1<8){
                double den=2+t*m*v;
                next[nn++]={u/den,p*u*den*c,l+1};
            }
            if(d+1+1-l<8){
                double den=2-t*m*u;
                next[nn++]={v/den,p*v*den*c,1-l};
            }
        }
        return sum*c;
    }
    inline double last(const State* prev,int n, int k, int j) const {
        const double b=a[k], c=rec[k], w=a[j], r=rec[j];
        double sum=0;
        for(int i=0;i<n;i++){
            const double m=prev[i].m, p=prev[i].p; int l=prev[i].l;
            if(m>=b){
                if(l<0&&m<w) sum+=p*r*(w-m)*(w-m);
            } else {
                double sgn=m*l;
                double v=b-sgn;
                double den=2-t*sgn*(b+sgn);
                double e=max(0., w*den-v);
                sum+=p*c*((b-m)*(b-m)+r*v*e*e/den);
            }
        }
        return sum;
    }
    template<int d> void branch(const State* prev,int n, unsigned mask, double sum,int prefix) {
        if constexpr(d==5) {
            unsigned k=__builtin_ctz(mask),j=__builtin_ctz(mask&(mask-1));
            out.add(sum+last(prev,n,j,k),prefix*100+j*10+k);
            out.add(sum+last(prev,n,k,j),prefix*100+k*10+j);
        } else {
            State dest[1<<d]; int nn;
            for(unsigned m=mask;m;m&=m-1){
                int k=__builtin_ctz(m);
                double gain=extend<d>(prev,n,k,dest,nn);
                branch<d+1>(dest,nn,mask^(1<<k),sum+gain,prefix*10+k);
            }
        }
    }
    Score full(const A& b){
        set(b);
        for(int k=0;k<7;k++){State first{a[k]*.5,1,1};branch<1>(&first,1,127^(1<<k),a[k]*.25,k);}
        return out;
    }
    inline double one(const char *s) const {
        int i=s[0]-'0'; State p[10]={{.5*a[i],1,1}},q[8];int n=1,m;
        double sum=a[i]*.25;
        sum+=extend<1>(p,n,s[1]-'0',q,m);
        sum+=extend<2>(q,m,s[2]-'0',p,n);
        sum+=extend<3>(p,n,s[3]-'0',q,m);
        sum+=extend<4>(q,m,s[4]-'0',p,n);
        return sum+last(p,n,s[5]-'0',s[6]-'0');
    }
};
#ifndef LIBSCAN
static void printout(A b,const Score&sc,FILE *f){
    // 1e9 re-scaling is only for reproducible search vectors
    for (auto x:b)fprintf(f,"%.0f,",x*1e9);
    fprintf(f,"%07d,%07d,%.17g,%.17g\n",sc.top,sc.next,sc.best,sc.best-sc.second);
}
int main(int argc,char**argv){
    if(argc<2)return 1;
    FILE *f=fopen(argv[1],"w");if(!f)return 1;
    Eval ev;
    A b; int rows=0;
    while(cin>>b[0]>>b[1]>>b[2]>>b[3]>>b[4]>>b[5]>>b[6]){
        for(int i=0;i<7;i++)if(!(b[i]>0&&b[i]<1&&(!i||b[i]>b[i-1])))return 2;
        Score sc=ev.full(b);printout(b,sc,f);
        if(++rows%1000==0)fflush(f);
    }
    fclose(f);
    cout<<"[PASS] "<<rows<<" complete permutation scans\n";
}
#endif
