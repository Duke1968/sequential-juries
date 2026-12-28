// Late positions. Rational dynamic-programming bounds, with unit 2^-20.
// Compile with signed overflow traps. See README.md for the relaxation.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=long long;
constexpr I S=(1LL<<20);
void check(bool x){if(!x){puts("[FAIL] arithmetic");exit(1);}}
I dn(I x,I y){check(x>=0&&y>0);return x/y;}
I up(I x,I y){check(x>=0&&y>0);return (x+y-1)/y;}
I low(I x,I y){return dn(x*y,S);}
I high(I x,I y){return up(x*y,S);}
I sq(I x){return low(x,x);}
I kp(I v,I w,I t,bool hi){
 if(v>=w)return v;
 if(hi)return up((v+w)*S,2*S+low(t,low(v,w-v)));
 return dn((v+w)*S,2*S+high(t,high(v,w-v)));
}
I km(I v,I w,I t,bool hi){
 if(v>=w)return 0;
 if(hi)return up((w-v)*S,2*S-high(t,high(v,w+v)));
 return dn((w-v)*S,2*S-low(t,low(v,w+v)));
}
I pd(I v,I w,I t,bool hi){
 if(v>=w)return 0;
 if(hi)return up((w-v)*(2*S-low(t,low(v,w+v))),4*w);
 return dn((w-v)*(2*S-high(t,high(v,w+v))),4*w);
}
I mix(I A,I B,I q,I Q){
 return B>=A?A+high(Q,B-A):B+high(S-q,A-B);
}
constexpr int mx=512;
struct Transition{int a,b,d,e;I q,r,inc;};
Transition state[mx][mx];
void init(I t,I T,int n){
    check(0<n && n<=mx && S%n==0);
    I width=S/n;
    for(int i=0;i<n;i++)for(int k=i;k<n;k++){
        I v=i*width,V=v+width,w=k*width,W=w+width;
        I q=pd(V,w,T,0),r=pd(v,W,t,1);
        I a=kp(v,w,T,0),b=kp(V,W,t,1);
        I d=km(V,w,t,0),e=km(v,W,T,1);
        I inc=up(high(W+v,W-v)*(4*S-3*low(t,sq(v))),16*S);
        state[i][k]={int(a/width),int(min<I>(n-1,b/width)),int(d/width),int(min<I>(n-1,e/width)),q,r,inc};
    }
}
I F[7][11][4][mx];
I range(I* f,int i,int j){check(0<=i && i<=j && j<mx);return *max_element(f+i,f+j+1);}
// Exactly one remaining vote after the strongest.
I sixth(I C,I v,I V,I t,I T,int h){
 if(h>0){
    I D=2*S-low(t,low(v,C+v)),d=C-V;
    if(3*d<=D)return up(D*D,27*S);
    if(d>=D)return 0;
    return up(high(d,D-d)*(D-d),4*D);
 }
 I d=C+v,D=2*S+high(T,high(V,C-v));
 if(d>=D)return 0;
 return up(high(d,D-d)*(D-d),4*D);
}
// Two remaining votes. The mask gives the upper ability cap b.
I fifth(I C,I v,I V,I t,I T,int h,I b){
 I sum=0;
 for(int s:{-1,1}){
    if(s*h>0) continue;
    I D=s>0?2*S+S/4:2*S-low(t,low(v,C+v));
    I k=s>0?kp(v,C,T,0):km(V,C,t,0);
    if(k>=b) continue;
    k=dn(k*S,b);
    I r=S-k,G=0;
    if(!h){
        if(100*k<=41*S) G=13*S/8;
        else G=high(high(k,r),high(3*S-k,3*S-k));
    }else{
        I z=max(k,up(2*S,5));
        I M=8*S+high(S+z,high(S+high(T,z),S+high(T,z)));
        G=high(5*k<2*S?up(4*S,27):high(k,high(r,r)),M);
    }
    sum+=up(high(high(high(D,D),G),high(b,b)),32);
 }
 return sum;
}

// prefix=4 or 5. h counts votes for the current favorite minus votes
// for the other alternative. m has bits 1 and 2 for unused H and 1.
I solve(int prefix,I C,I t,I T,I H,I Q,int n){
 I width=S/n; check(n<=mx&&width*n==S);
 for(int j=prefix;j>=0;j--){
    for(int h=(j==0?0:max(2,2*j-6)-j);h<=min(j,8-j);h+=2){
        for(int m=0;m<4;m++){
            for(int i=0;i<(j?n:1);i++){
                I v=i*width,V=j?v+width:0;
                I &ans=F[j][h+4][m][i];
                if(j+h==8){ans=-sq(C-V);continue;}
                if(j==prefix){
                    ans=prefix==5 ? sixth(C,v,V,t,T,h) : fifth(C,v,V,t,T,h,(m&2)?S:m?H:Q);
                    continue;
                }
                ans=j?F[j+1][h+5][m][i]:-4*S;
                for(int k=i;k<n;k++){
                    I w=k*width,W=w+width;
                    // (w,W] is upper-closed. Treat ability cells crossing
                    // a cap as if all their members could use the smaller cap.
                    int next=m;
                    if(w>=H){if(!(m&2))continue;next-=2;}
                    else if(w>=Q){
                        if(m&1)next-=1;
                        else if(m&2)next-=2;
                        else continue;
                    }
                    if(!j){
                        ans=max(ans,F[1][5][next][k/2]+up(W*W,4*S));continue;
                    }
                    const auto &z=state[i][k];
                    I A=range(F[j+1][h+5][next],z.a,z.b);
                    I B=range(F[j+1][5-h][next],z.d,z.e);
                    ans=max(ans,z.inc+mix(A,B,z.q,z.r));
                }
            }
        }
    }
 }
 return F[0][4][3][0];
}
I lower(I T,I h,I q){
 I beta=(3*S-T+sq(T)/4)/4;
 return (S+low(beta,sq(h))+low(sq(beta),sq(q)))/4;
}

int prefix;
int calls,leaves; I worst;
void verify(I t,I T,I h,I H,I q,I Q,int level){
 if(q>H)return;
 h=max(h,q);Q=min(Q,H);
 check(level<=24);
 int n=32<<min(4,max(0,level/3-1));
 I cutoff=prefix==4 ? 3*S/2 : 7*S/5;
 init(t,T,n);
 I d=solve(prefix,cutoff,t,T,H,Q,n)-lower(T,h,q);
 ++calls;
 if(d<0){
    ++leaves;worst=max(worst,d);return;
 }
 if(2*(T-t)>=max(H-h,Q-q)){
   verify(t,(t+T)/2,h,H,q,Q,level+1);
   verify((t+T)/2,T,h,H,q,Q,level+1);
 }else if(H-h>=Q-q){
   verify(t,T,h,(h+H)/2,q,Q,level+1);
   verify(t,T,(h+H)/2,H,q,Q,level+1);
 }else{
   verify(t,T,h,H,q,(q+Q)/2,level+1);
   verify(t,T,h,H,(q+Q)/2,Q,level+1);
 }
}
int main(){
 for(prefix=4;prefix<=5;prefix++){
    calls=leaves=0;worst=-S;
    verify(0,prefix==4?up(4*S,9):33*S/64,0,S,0,S,0);
    check(leaves>0 && worst<0);
    printf("[PASS] position %d, %d boxes checked, %d accepted, margin at least %lld/2^20\n",
           prefix+1,calls,leaves,-worst);
 }
}
