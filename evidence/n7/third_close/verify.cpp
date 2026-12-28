// Proof by rational inequalities. No floating-point operations.
// Nonnegative fixed-point arithmetic, apart from differences of bounds.
// The initial kernels are from ../third_below/verify.cpp. Unit = 2^-26.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using Box=std::array<I,8>;
using std::max;
using std::min;
constexpr I S=1LL<<26;
void check(bool ok) {
    if(!ok) { std::puts("[FAIL] third-close certificate, arithmetic or subdivision guard"); std::exit(1); }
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

// Bound the comparator gains separately on both fourth-vote signs.
I extra(Box a,Box b){
    I h=a[3],H=b[3],j=a[4],J=b[4],l=a[5],C=a[6],E=b[6],s=a[7],t=b[7];
    if(h==0) return 0;
    std::sort(a.begin(),a.begin()+3); std::sort(b.begin(),b.begin()+3);
    I x=a[0],X=b[0],y=a[1],Y=b[1],z=a[2],Z=b[2];
    check(z==S&&Z==S);
    I sums[2]={};
    for(int split:{0,1}){
        I A=split? S-p(X/2,y,t,true):p(x/2,Y,s,false);
        if(!A)continue;
        I v=split?kminus(X/2,y,s,false):kplus(x/2,y,t,false);
        I V=split?kminus(x/2,Y,t,true):kplus(X/2,Y,s,true);
        I ps=p(v,z,s,false),PS=p(V,z,t,true);
        I av[2]={};
        for(int dissent:{0,1}){
            I u=dissent?kminus(V,z,s,false):kplus(v,z,t,false);
            I U=dissent?kminus(v,Z,t,true):kplus(V,Z,s,true);
            for(int cnf:{0,1}){
                if(cnf&&!dissent&&!split)continue;
                I k=cnf?kplus(u,C,t,false):kminus(U,C,s,false), K=cnf?kplus(U,E,s,true):kminus(u,E,t,true);
                if(K>=h)continue;
                I W=cnf?mul(C+u,2*S+mul(s,mul(u,C-U))):mul(C-U,2*S-mulup(t,mulup(U,E+U)));
                I gain=g(h,K);
                I P=p(k,H,s,false), Q=S-p(K,h,t,true);
                I r=kplus(k,h,t,false), R=kplus(K,H,s,true);
                I D=kminus(k,H,t,true);
                if(!cnf&&!split&&!dissent&&R<j){
                    gain+=mul(P,g(j,R)+mul(p(r,J,s,false),g(l,kplus(R,J,s,true))));
                }else if((!cnf&&!split&&dissent)||(cnf&&split)){
                    gain+=mul(Q,g(j,D));
                }else if((!cnf&&split)||(cnf&&!split&&dissent)){
                    auto two=[&](I u0,I u1)->I{
                        if(u1>=j)return 0;
                        return g(j,u1)+mul(S-p(u1,j,t,true),g(l,kminus(u0,J,t,true)));
                    };
                    gain+=mul(P,two(r,R))+mul(Q,two(0,D));
                }
                av[dissent]+=mul(W,gain);
            }
        }
        I B=av[0]<av[1]?PS:ps;
        sums[split]=mul(B,av[0])+mul(S-B,av[1]);
    }
    I A=sums[0]<sums[1]?p(X/2,y,t,true):p(x/2,Y,s,false);return mul(A,sums[0])+mul(S-A,sums[1]);
}


// Bounds for the actual gains forfeited by observing all ballots.
struct Hist{
  I k,K,s,t;
  I w;
  Hist child(I a,I b,int sig) const{
     if(!w)return *this;
     if(sig<0){
       if(K>=a)return {0,0,s,t,0};
       return {kminus(K,a,s,false),kminus(k,b,t,true),s,t,mul(w,S-p(K,a,t,true))};
     }
     return {k>=a?k:kplus(k,a,t,false),K>=b?K:kplus(K,b,s,true),s,t,mul(w,p(k,b,s,false))};
  }
};
I penalty(Hist A,int sign,const I *a,const I *b){
   Hist P=A.child(a[0],b[0],sign);
   Hist Q=A.child(a[0],b[0],-sign);
   Hist R=P.child(a[1],b[1],1);
   I sum=mul(R.w,g(a[2],R.K));
   auto deduct=[&](Hist B,int i){
      Hist W=B.child(a[2],b[2],i);
      sum+=mul(W.w,g(a[3],W.K));
   };
   deduct(R,-1);deduct(R,1);
   deduct(P.child(a[1],b[1],-1),-1);
   deduct(Q.child(a[1],b[1],-1),1);
   deduct(Q.child(a[1],b[1],1),1);
   return sum;
}
I leaves=0,nodes=0,deepest=0;
bool proven(const Box& a,const Box& b){
    I x=a[0],X=b[0],y=a[1],Y=b[1],B=b[2],C=a[6],s=a[7],t=b[7];
#ifdef N7_TIGHT_SCALE
    auto unrestricted=[&](I v,const I* seq){
        return min(::unrestricted(v,seq),positive::future(v,s,seq,4));
    };
#endif
    I U=X/2>=Y?X/2:kplus(X/2,Y,s,true);
    I u=x/2>=y?x/2:kplus(x/2,y,t,false);
    I M=kminus(x/2,Y,t,true),m=kminus(X/2,y,s,false);
    I k=kminus(U,C,s,false),r=kminus(M,C,s,false);
    // On C confirmation gains need not vanish below a twofold gap.
    I f0=kplus(u,C,t,false), f1=kplus(m,C,t,false);
    I d0=2*S+mulup(t,mulup(U,b[6]-U)),d1=2*S+mulup(t,mulup(M,b[6]-M));
    if(k>=B)return true;
    I prob=p(x/2,Y,s,false),Prob=p(X/2,y,t,true);
    I D=2*S-mul(s,mul(u,C+u)),d=2*S-mul(s,mul(m,C+m));
    // Round the magnitude lower bounds to multiples of 8 so
    // halving in unrestricted() stays exact even at depth three.
    k-=k%8; r-=r%8; f0-=f0%8; f1-=f1%8;
    check(k>=3*S/8&&r>=S/2&&f0>=S/2&&f1>=S/2);
    // A chord to (B,0) controls the product k G(k) below B/2.
    I K=kminus(u,b[6],t,true);
    I adj=k;
    if(2*k<B){
      I x1=min(K,up(B,2));
      adj=up(x1*(B-x1),B-k);
    }
    I w=mulup(adj,mulup(D,D)),z=mulup(r,mulup(d,d));
    I beta=(3*S-t)/4;
    I base=mul(mul(beta,beta),mul(a[2],a[2]))/4;
    I more=extra(a,b);
    // ADO moment before the post-C terms
    I A[6];std::copy(a.begin(),a.begin()+6,A);std::sort(A,A+6);
    I Ym=std::max(X,Y), Xm=std::min(X,Y);
    I first=(S+mul(beta,mul(A[4],A[4]))+mul(mul(beta,beta),mul(A[3],A[3])))/4;
    I second=up(4*mulup(Ym,Ym)+3*mulup(Xm,Xm),16);
    // If b=1 insert it last. If x or y is 1 and b is the middle
    // ability then insert b immediately before that unit voter.
    if(a[2]==S){
        base=max(base,mul(S-second,S-mulup(t,second))/4);
    }else if(a[2]>=Xm){
        check(max(x,y)==S);
        I V=up(mulup(Xm,Xm),4);
        I added=mul(beta,max<I>(0,mul(a[2],a[2])-V));
        base=max(base,mul(added,S-mulup(t,V))/4);
    }
    I target=max(base+more,first-second);

    Box l=a,h=b;
    std::sort(l.begin(),l.begin()+6); std::sort(h.begin(),h.begin()+6);
    for(int alt:{0,1}){
        Box ml={l[3-alt],l[4],S,l[2+alt],l[1],l[0],C,s},mh={h[3-alt],h[4],S,h[2+alt],h[1],h[0],b[6],t};
        I nm=(S+mul(beta,mul(l[4],l[4]))+mul(mul(beta,beta),mul(ml[0],ml[0])))/4;
        I prep=mul(mul(beta,beta),mul(ml[0],ml[0]))/4;
        target=max(target,max(prep,nm-second)+extra(ml,mh));
    }
    I W=mul(C-U,2*S-mulup(t,mulup(U,b[6]+U)));
    I Z=mul(C-M,2*S-mulup(t,mulup(M,b[6]+M)));
    I R=kminus(m,b[6],t,true);
    I order[4]={0,1,2,3},tail[4],small[4];
    // The last pair may be sorted without loss.
    do{
        if(order[2]>order[3])continue;
        for(int j=0;j<4;j++){tail[j]=b[2+order[j]];small[j]=a[2+order[j]];}
        I G=unrestricted(k,tail);
        I f=mulup(w,G),g=mulup(z,unrestricted(r,tail));
        if(2*k<B && G){
           I h=up(K,8)*8;
           if(h>k && h<B){
             I H=unrestricted(h,tail);
             if(k*(G-H)>=(h-k)*G)
                 f=mulup(mulup(k,mulup(D,D)),G);
           }
        }
        if(f0<B)f+=mulup(mulup(f0,mulup(d0,d0)),unrestricted(f0,tail));
        if(f1<B)g+=mulup(mulup(f1,mulup(d1,d1)),unrestricted(f1,tail));
        I q=(f>g)?Prob:prob;
        if(q*f+(S-q)*g>=S*target){
           f=max<I>(0,f-penalty({k,K,s,t,W},-1,small,tail));
           g=max<I>(0,g-penalty({r,R,s,t,Z},1,small,tail));
           q=(f>g)?Prob:prob;
           if(q*f+(S-q)*g>=S*target)return false;
        }
    }while(std::next_permutation(order,order+4));
    return true;
}
void visit(Box a,Box b,int depth=0){
    // Necessary inequalities b >= h >= j >= l.
    for(int i=2;i<5;i++)b[i+1]=min(b[i+1],b[i]);
    for(int i=5;i>2;i--)a[i-1]=max(a[i],a[i-1]);
    b[7]=min(b[7],up(S*S,8*mul(a[6],a[6]))*8);
    for(int i=0;i<8;i++){
        if(a[i]>b[i])return;
        check(a[i]%8==0&&b[i]%8==0);
    }
    ++nodes;

    if(proven(a,b)){
        ++leaves;
        deepest=max<I>(deepest,depth); return;
    }
    constexpr I weights[]={8,10,14,14,7,4,10,18};
    I extent=0;int split=-1;
    for(int i=0;i<8;i++){
        I e=weights[i]*(b[i]-a[i]);
        if(e>extent){extent=e;split=i;}
    }
    if(depth>=105||extent<150||nodes>200000000){
        printf("[FAIL] visits %lld depth %d",nodes,depth);
        for(int i=0;i<8;i++) printf(" %.5g..%.5g",double(a[i])/S,double(b[i])/S);
        puts("");exit(1);
    }
    I mid=(a[split]+b[split])/16*8; check(mid>a[split]);
    Box left=b,right=a;
    left[split]=right[split]=mid;
    visit(a,left,depth+1);visit(right,b,depth+1);
}
#ifndef N7_THIRD_CLOSE_HELPERS_ONLY
int main(){
    for(int i=0;i<3;i++){
        Box a={0,0,0,0,0,0,13*S/8,0}, b={S,S,S,S,S,S,7*S/4,29*S/64};
        a[i]=S;
        visit(a,b); printf("[PASS] third-close through domain %d visits %lld leaves %lld depth %lld\n",i,nodes,leaves,deepest);fflush(stdout);
    }
    std::printf("[PASS] third excluded at ratios 13/8 to 7/4, %lld closed boxes, depth %lld\n",leaves,deepest);
}
#endif


