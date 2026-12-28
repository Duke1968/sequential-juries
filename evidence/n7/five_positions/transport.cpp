#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using std::min;
using std::max;
using I=long long;
using W=__int128;
constexpr I S=1LL<<26;
void check(bool b){if(!b){puts("[FAIL] arithmetic");std::exit(1);}}
I floorq(I x,I y){check(y>0);return x<0?-((-x+y-1)/y):x/y;}
I ceilq(I x,I y){return -floorq(-x,y);}
struct R{
    I l,h;
    R(int n=0):l(S*n),h(l){}
    R(I a,I b):l(a),h(b){check(l<=h);}
};
R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
R operator*(R a,R b){
    I x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
    return {floorq(min(min(x,y),min(z,w)),S),ceilq(max(max(x,y),max(z,w)),S)};
}
R operator/(R a,R b){
    check(b.l>0);
    return {floorq(a.l*S,a.l>=0?b.h:b.l),ceilq(a.h*S,a.h>=0?b.l:b.h)};
}
R cut(R a,I l=0,I h=S){return {max(a.l,l),min(a.h,h)};}
R pt(I x){return {x,x};}
R half(R x){return {floorq(x.l,2),ceilq(x.h,2)};}
R den(R v,R w,R t){return 2+t*v*(w-v);}
R K(R v,R w,R t){return (w+v)/den(v,w,t);}
R P(R v,R w,R t){return (w+v)*den(v,w,t)/(4*w);}
struct Pair { R a,b,d; }; // old, new, divided difference
Pair neg(Pair v){return {0-v.a,0-v.b,0-v.d};}
Pair times(Pair p,Pair q){return {p.a*q.a,p.b*q.b,p.d*q.a+p.b*q.d};}
struct Event {Pair mag,mass;};
Event ballot(Pair v,Pair w,R t){
    // Both inputs active, with boundary by continuity.
    R k=K(v.a,w.a,t),r=K(v.b,w.b,t);
    R dk=((1-k*t*v.b)*w.d+(1-k*t*(w.a-v.a-v.b))*v.d)/den(v.b,w.b,t);
    R p=P(v.a,w.a,t),q=P(v.b,w.b,t);
    R dp=((2+t*(w.a*w.a-v.a*v.a-v.a*v.b-v.b*v.b))*v.d
          +v.b*(t*w.a-(2-t*v.b*v.b)/w.b)*w.d)/(4*w.a);
    return {{cut(k),cut(r),dk},{cut(p),cut(q),dp}};
}
// A signed uniform segment. All coordinates in S, masses in S^2.
struct Seg{I l,h,m;};
struct Kernel{
    Seg seg[7];int n=0;
    void add(I x,I y,I mass){
        if(!mass)return;
        if(y<x)std::swap(x,y);
        if(y-x<128){if(mass<0)x=y;else y=x;}
        seg[n++]={x,y,mass*S};
    }
    // All surviving positives lie to the left of all uncovered negatives.
    bool certify(I ratio){
        I grid[14];int size=0;
        for(int i=0;i<n;i++){grid[size++]=seg[i].l;grid[size++]=seg[i].h;}
        std::sort(grid,grid+size);
        size=std::unique(grid,grid+size)-grid;
        Seg stk[30];int m=0;
        W due=0;
        auto take=[&](I l,I h,I mass){
            if(!mass)return;
            if(mass>0){stk[m++]={l,h,mass};return;}
            I debt=-mass;
            // Pay the rightmost part first. Rounding shifts the unused
            // positive part left and unpaid negative part right.
            while(m&&debt){
                Seg &s=stk[m-1];
                if(s.m<=debt){debt-=s.m;--m;}
                else{
                    s.l+=I(W(s.h-s.l)*debt/s.m);
                    s.m-=debt;debt=0;
                }
            }
            if(debt){
                I u=l+I((W(h-l)*debt-mass-1)/(-mass));
                due+=W(debt)*(u+l);
            }
        };
        for(int j=size-1;j>=0;--j){
            I atom=0,dens=0;
            for(int i=0;i<n;++i){
                auto e=seg[i];
                if(e.h==e.l){if(e.h==grid[j])atom+=e.m;}
                else if(e.l<grid[j]&&e.h>=grid[j])dens+=floorq(e.m,e.h-e.l);
            }
            take(grid[j],grid[j],atom);
            if(j)take(grid[j-1],grid[j],dens*(grid[j]-grid[j-1]));
        }
        W avail=0;
        for(int j=0;j<m;++j)avail+=W(stk[j].l+stk[j].h)*stk[j].m;
        return avail*S>due*ratio;
    }
};
using Box=std::array<R,3>;
bool pass(Box B,int branch){
    R u=B[0],z=B[1],t=B[2];
    R x=branch?cut(z+(1-z)*u):u*z;
    if(K(half(pt(x.l)),1,pt(t.h)).l>z.h)return true;
    Pair v{half(x),half(branch?z:x),branch?0-half(u):R(0)};
    Pair w{1,branch?x:z,branch?u-1:R(-1)};
    Event nodes[4];
    for(int g=0;g<2;++g){
        auto a=ballot(g?neg(v):v,w,t);
        for(int sign=0;sign<=1;++sign){
            auto b=ballot(sign?a.mag:neg(a.mag),{z,1,1},t);
            int j=sign?3-g:g;
            nodes[j]={b.mag,times(a.mass,b.mass)};
        }
    }
    if(nodes[3].mag.d.l<0||nodes[3].mass.d.h>0)return false;
    // Uniform averages of G' between the old and new knots,
    // with the cumulative probability correction on each old gap.
    Kernel K0;
    for(int i=0;i<4;++i){
        auto [v,p]=nodes[i];
        R m=p.b*v.d;
        if(m.l>=0)K0.add(v.a.l,v.b.l,m.l);
        else K0.add(v.a.h,v.b.h,m.l);
        if(i==3)break;
        R gap=nodes[i+1].mag.a-v.a;
        I xgap=i==2?-nodes[3].mass.d.l:(i==0?p.d.h:
            min(p.d.h+nodes[0].mass.d.h,-nodes[3].mass.d.l-nodes[2].mass.d.l));
        if(xgap>0)K0.add(v.a.h,nodes[i+1].mag.a.h,-ceilq(xgap*max<I>(0,gap.h),S));
    }
    I k=ceilq(16*S*S,(12-4*pt(t.h)+pt(t.h)*pt(t.h)).l);
    return K0.certify(k);
}
I n=0,depth=0,lim=8000000;
void traverse(Box b,int mode,int d=0){
    ++n;
    if(pass(b,mode)){depth=max<I>(depth,d);return;}
    if(n>lim||d>72){
        printf("[FAIL] mode%d n%lld depth%d",mode,n,d);
        for(auto u:b)printf(" %.7f..%.7f",double(u.l)/S,double(u.h)/S);
        puts("");exit(1);
    }
    int w[3]={4,10,3};
    int i=0;
    for(int j=1;j<3;++j)if((b[j].h-b[j].l)*w[j]>(b[i].h-b[i].l)*w[i])i=j;
    auto a=b;I mid=(b[i].l+b[i].h)/2;check(mid>b[i].l);
    a[i].h=b[i].l=mid;
    traverse(a,mode,d+1);traverse(b,mode,d+1);
}
int main(){
    for(int m=0;m<2;++m){
        n=depth=0;
        traverse({R(0,S),R(S/2,S),R(0,S)},m);
        printf("[PASS] mode%d visits %lld depth%lld\n",m,n,depth);fflush(stdout);
    }
}
