// Proof by rational inequalities. No floating-point operations.
// All numbers are nonnegative multiples of 1/S. The proof explains every bound.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using Box=std::array<I,8>;
using std::max;
using std::min;
constexpr I S=1LL<<24;
void check(bool ok) {
    if(!ok) { std::puts("[FAIL] third-position certificate, arithmetic or subdivision guard"); std::exit(1); }
}
I down(I n,I d){check(n>=0&&d>0); return n/d;}
I up(I n,I d){check(n>=0&&d>0); return (n+d-1)/d;}
I mul(I a,I b){return down(a*b,S);}
I mulup(I a,I b){return up(a*b,S);}
I kplus(I v,I h,I t,bool high) {
    check(v<=h);
    if(high) return up((h+v)*S,2*S+mul(t,mul(v,h-v)));
    return down((h+v)*S,2*S+mulup(t,mulup(v,h-v)));
}
I kminus(I v,I h,I t,bool high) {
    if(v>=h)return 0;
    if(high)return up((h-v)*S,2*S-mulup(t,mulup(v,h+v)));
    return down((h-v)*S,2*S-mul(t,mul(v,h+v)));
}
I p(I v,I h,I t,bool high) {
    if(v>=h)return S;
    if(high)return min(S,up((h+v)*(2*S+mulup(t,mulup(v,h-v))),4*h));
    return down((h+v)*(2*S+mul(t,mul(v,h-v))),4*h);
}
I g(I h,I v) {return h<=v?0:down((h-v)*(h-v),4*h);}

// Unstopped four-observation gain at t=0. Only the remaining gains
// are rounded, since child magnitudes up to the last voter are exact.
template<int i=0> I unrestricted(I v,const I* seq){
    I h=seq[0];
    if constexpr(i==3) return h<=v?0:up((h-v)*(h-v),4*h);
    else {
        if(v>=h) return unrestricted<i+1>(v,seq+1);
        check(((h+v)&1)==0);
        I r=(h+v)/2, s=(h-v)/2;
        return up(s*s+r*unrestricted<i+1>(r,seq+1)+s*unrestricted<i+1>(s,seq+1),h);
    }
}

// Lower bound for gains after C in a sorted-triple comparator.
I extra(Box a,Box b){
    I h=a[3],H=b[3],j=a[4],J=b[4],l=a[5],C=a[6],E=b[6],s=a[7],t=b[7];
    if(h==0) return 0;
    std::sort(a.begin(),a.begin()+3); std::sort(b.begin(),b.begin()+3);
    I x=a[0],X=b[0],y=a[1],Y=b[1],z=a[2],Z=b[2];
    // One of the three abilities is the unit of measurement.
    check(z==S&&Z==S);
    I sum=0;
    for(int split:{0,1}){
        I A=split? S-p(X/2,y,t,true):p(x/2,Y,s,false);
        if(!A)continue;
        I v=split?kminus(X/2,y,s,false):kplus(x/2,y,t,false);
        I V=split?kminus(x/2,Y,t,true):kplus(X/2,Y,s,true);
        for(int dissent:{0,1}){
            I B=dissent?S-p(V,z,t,true):p(v,Z,s,false);
            I u=dissent?kminus(V,z,s,false):kplus(v,z,t,false);
            I U=dissent?kminus(v,Z,t,true):kplus(V,Z,s,true);
            I k=kminus(U,C,s,false), K=kminus(u,E,t,true);
            if(K>=h||!B)continue;
            I W=mul(C-U,2*S-mulup(t,mulup(U,E+U)));
            I gain=g(h,K);
            I P=p(k,H,s,false), Q=S-p(K,h,t,true);
            I r=kplus(k,h,t,false), R=kplus(K,H,s,true);
            I D=kminus(k,H,t,true);
            if(!split&&!dissent&&R<j){
                gain+=mul(P,g(j,R)+mul(p(r,J,s,false),g(l,kplus(R,J,s,true))));
            }else if(!split&&dissent){
                gain+=mul(Q,g(j,D));
            }else if(split){
                auto two=[&](I u0,I u1)->I{
                    if(u1>=j)return 0;
                    return g(j,u1)+mul(S-p(u1,j,t,true),g(l,kminus(u0,J,t,true)));
                };
                gain+=mul(P,two(r,R))+mul(Q,two(0,D));
            }
            sum+=mul(mul(A,B),mul(W,gain));
        }
    }
    return sum;
}
I leaves=0,nodes=0,hard=0,deepest=0;
bool proven(const Box& a,const Box& b){
    I x=a[0],X=b[0],y=a[1],Y=b[1],B=b[2],C=a[6],s=a[7],t=b[7];
    I U=X/2>=Y?X/2:kplus(X/2,Y,s,true);
    I u=x/2>=y?x/2:kplus(x/2,y,t,false);
    I M=kminus(x/2,Y,t,true),m=kminus(X/2,y,s,false);
    I k=kminus(U,C,s,false),r=kminus(M,C,s,false);
    if(k>=B)return true;
    I prob=p(x/2,Y,s,false),Prob=p(X/2,y,t,true);
    I D=2*S-mul(s,mul(u,C+u)),d=2*S-mul(s,mul(m,C+m));
    // Round the magnitude lower bounds to multiples of 8 so
    // halving in unrestricted() stays exact even at depth three.
    k-=k%8; r-=r%8;
    check(k>=S/2&&r>=S/2);
    I w=mulup(k,mulup(D,D)),z=mulup(r,mulup(d,d));
    I beta=(3*S-t)/4;
    I base=mul(mul(beta,beta),mul(a[2],a[2]))/4;
    I target=base+extra(a,b);
    I tail[4]={b[2],b[3],b[4],b[5]};
    hard++;
    do{
        I f=mulup(w,unrestricted(k,tail)),g=mulup(z,unrestricted(r,tail));
        I q=(f>g)?Prob:prob;
        if(q*f+(S-q)*g>=S*target) return false;
    }while(std::prev_permutation(tail,tail+4));
    return true;
}
void visit(Box a,Box b,int depth=0){
    // Necessary inequalities b >= h >= j >= l.
    for(int i=2;i<5;i++)b[i+1]=min(b[i+1],b[i]);
    for(int i=5;i>2;i--)a[i-1]=max(a[i],a[i-1]);
    for(int i=0;i<8;i++){
        if(a[i]>b[i])return;
        check(a[i]%8==0&&b[i]%8==0);
    }
    ++nodes;
    if(proven(a,b)){
        ++leaves;
        deepest=max<I>(deepest,depth); return;
    }
    constexpr I weights[]={8,14,25,30,8,5,15,40};
    I extent=0;int split=-1;
    for(int i=0;i<8;i++){
        I e=weights[i]*(b[i]-a[i]);
        if(e>extent){extent=e;split=i;}
    }
    check(split>=0&&depth<120);
    I mid=(a[split]+b[split])/2;
    Box left=b,right=a;
    left[split]=right[split]=mid;
    visit(a,left,depth+1);visit(right,b,depth+1);
}
int main(){
    for(int i=0;i<3;i++){
        Box a={0,0,0,0,0,0,2*S,0}, b={S,S,S,S,S,S,5*S/2,S/4};
        a[i]=S;
        visit(a,b);
    }
    std::printf("[PASS] third excluded at ratios 2 to 5/2, %lld closed boxes, depth %lld\n",leaves,deepest);
}
