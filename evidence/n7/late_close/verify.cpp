// Directed integer bounds for the late-position theorem in README.md.
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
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

constexpr int mx=256;
struct Transition {int a,b,d,e;I q,r,inc;};
Transition state[mx][mx];
I range(I* f,int i,int j){
 check(0<=i && i<=j && j<mx);
 return *max_element(f+i,f+j+1);
}
I hi2(I x){return high(x,x);}
I uppergain(I b,I v){return v>=b?0:up((b-v)*(b-v),4*b);}
I lowergain(I b,I v){return v>=b?0:dn((b-v)*(b-v),4*b);}
// Both signs of voter C. a=0 denotes a single remaining ballot.
I terminal(I c,I C,I v,I V,I t,I T,int h,I b,I a){
    I ans=0;
    for(int j:{-1,1}){
       if(h*j>0)continue;
       I k=j==1?kp(v,c,T,false):km(V,c,t,false);
       if(k>=b)continue;
       I W=j==1?high(C+V,2*S+high(T,high(V,C-V))):high(C-v,2*S-low(t,low(v,C+v)));
       I G=uppergain(b,k);
       if(a>0){
         I q=h?S-pd(k,b,T,false):pd(k,b,t,true);
         I z=h?kp(k,b,T,false):km(k,b,t,false);
         G+=high(q,uppergain(a,z));
       }
       ans+=high(W,G);
    }
    return ans;
}
// Four closed pieces for C.
I bound(I c,I C,I v,I V,I t,I T,int h,I b,I a){
    I u=0;
    for(I j=0;j<4;j++){
       I l=c+j*(C-c)/4,r=c+(j+1)*(C-c)/4;
       u=max(u,terminal(l,r,v,V,t,T,h,b,a));
    }
    return u;
}
// Upper increment of the squared moment prior to C.
I Umax(I v,I w,I t){
    if(v>=w)return 0;
    I a=hi2(w),z=sq(v),b=hi2(t),d=2*S-high(t,z);
    return up((a-z)*hi2(S-low(t,z)),sq(d)-high(b,high(z,a)));
}
void reinit(I t,I T,int n){
 check(0<n && n<=mx && S%n==0);
 I width=S/n;
 for(int i=0;i<n;i++)for(int k=i;k<n;k++){
    I v=i*width,V=v+width,w=k*width,W=w+width;
    I q=pd(V,w,T,false),r=pd(v,W,t,true);
    I a=kp(v,w,T,false),b=kp(V,W,t,true);
    I d=km(V,w,t,false),e=km(v,W,T,true);
    I inc=Umax(v,W,t);
    state[i][k]={int(a/width),int(min<I>(n-1,b/width)),int(d/width),int(min<I>(n-1,e/width)),q,r,inc};
 }
}
I Mmin(I v,I t){
    I z=sq(v),d=2*S-low(t,z);
    return z+dn((S-z)*sq(S-high(t,z)),hi2(d)-low(sq(t),z));
}
// Exact three-vote moment rounded down.
I lb(I T,I x,I y){
    I a=kp(y/2,x,T,false),b=km(up(y,2),x,T,false);
    I q=pd(y/2,x,T,true);
    return low(S-q,Mmin(a,T))+low(q,Mmin(b,T));
}

I Xf[7][11][8][mx];
// Mask bits 4,2,1 correspond to remaining caps 1,H,Q.
I solve3(int prefix,I C,I top,I t,I T,I H,I Q,I R,int n){
 I width=S/n;
 int change[mx][8];
 for(int k=0;k<n;k++)for(int m=0;m<8;m++){
    int u=0;
    if(k*width>=R){
       int v=k*width<Q?1:k*width<H?2:4;
       u=-1;
       while(v<=4){if(m&v){u=v;break;}v*=2;}
    }
    change[k][m]=(u<0?-1:m-u);
 }
 for(int j=prefix;j>=0;j--){
    for(int h=(j==0?0:max(2,2*j-6)-j);h<=min(j,8-j);h+=2){
       for(int m=0;m<8;m++){
          if(__builtin_popcount(m)<3-j)continue;
          for(int i=0;i<(j?n:1);i++){
            I v=i*width,V=j?v+width:0;
            I &ans=Xf[j][h+4][m][i];
            if(j+h==8){ans=-sq(C-V);continue;}
            if(j==prefix){
                I b=m&4?S:m&2?H:m?Q:R;
                I a=(m&6)==6?H:((m&6)&&(m&1))?Q:R;
                ans=bound(C,top,v,V,t,T,h,b,prefix==5?0:a);
                continue;
            }
            ans=j?Xf[j+1][h+5][m][i]:-4*S;
            for(int k=i;k<n;k++){
              int next=change[k][m];if(next<0)break;
              if(!j){
                 I W=(k+1)*width;
                 ans=max(ans,Xf[1][5][next][k/2]+up(W*W,4*S));continue;
              }
              const auto &z=state[i][k];
              I A=range(Xf[j+1][h+5][next],z.a,z.b);
              I B=range(Xf[j+1][5-h][next],z.d,z.e);
              ans=max(ans,z.inc+mix(A,B,z.q,z.r));
            }
          }
       }
    }
 }
 return Xf[0][4][7][0];
}
I g(I v,I w){return v>=w?0:dn((w-v)*(w-v),4*w);}
// Lower gain of the fifth ADO ballot, optionally including ++++.
I extra(I y,I Y,I x,I X,I z,I c,I C,I t,I T,bool full){
 I total=0;
 for(int i:{1,-1}){
    I a=i==1?S-pd(y/2,X,t,true):pd(up(Y,2),x,T,false);
    I u=i==1?kp(y/2,x,T,false):km(up(Y,2),x,t,false);
    I U=i==1?kp(up(Y,2),X,t,true):km(y/2,X,T,true);
    for(int j:{1,-1}){
       I b=j==1?S-pd(u,S,t,true):pd(U,S,T,false);
       I v=j==1?kp(u,S,T,false):km(U,S,t,false);
       I V=j==1?kp(U,S,t,true):km(u,S,T,true);
       I w=low(c-V,2*S-high(T,high(V,c+V)));
       I val=low(w,g(km(v,C,T,true),z));
       if(full||i<0||j<0){
           I w1=low(c+v,2*S+low(t,low(v,c-v)));
           val+=low(w1,g(kp(V,C,t,true),z));
       }
       total+=low(low(a,b),val);
    }
 }
 return total;
}

// Direct and unrestricted-minus-stopped comparisons on one C subinterval.
I benchmark(I y,I Y,I x,I X,I r,I R,I c,I C,I t,I T){
 I w=kp(y/2,x,T,false),w0=kp(up(Y,2),X,t,true);
 I u=kp(w,S,T,false),U=kp(w0,S,t,true);
 I mass=high(S-pd(up(Y,2),x,T,false),S-pd(w0,S,T,false));
 I denominator=2*S+high(T,high(U,C-U));
 I penalty=high(high(mass,high(C+U,denominator)),uppergain(R,kp(u,c,T,false)));
 I z=min(T,dn(S*S,hi2(C)));
 I a=extra(y,y,x,x,r,c,C,z,T,true)-penalty;
 I b=extra(y,Y,x,X,r,c,C,t,T,false);
 return lb(T,x,y)+max(a,b);
}
I compare(I y,I Y,I x,I X,I r,I R,I c,I C,I t,I T){
 I ans=4*S;
 for(int i=0;i<8;i++){
     I g=c+(C-c)*i/8,G=c+(C-c)*(i+1)/8;
     I p=min(T,up(S*S,sq(g)));
     if(p>=t)ans=min(ans,benchmark(y,Y,x,X,r,R,g,G,t,p));
 }
 return ans;
}

using A=std::array<I,5>;
int pre;
I total=0,accepted=0,depth=0,gap=-9*S,work=0;
I widths[5]={5,5,5,3,3};
void visit(A a,A b,int dep=0){
 for(int i=1;i<3;i++)b[i]=min(b[i],b[i-1]);
 for(int i=1;i>=0;i--)a[i]=max(a[i],a[i+1]);
 b[3]=min(b[3],up(S*S,sq(a[4])));
 for(int i=0;i<5;i++)if(a[i]>b[i])return;
 I x=a[0],X=b[0],y=a[1],Y=b[1],r=a[2],R=b[2],t=a[3],T=b[3],C=a[4],D=b[4];
 int n=dep<8?32:dep<15?64:dep<21?128:256;
 I cmp=compare(y,Y,x,X,r,R,C,D,t,T);
 reinit(t,T,n);
 I score=solve3(pre,C,D,t,T,X,Y,R,n);
 work+=n*n/1024;
 total++;
 if(score<cmp){++accepted;depth=max(depth,I(dep));gap=max(gap,score-cmp);return;}
 if(dep>35||total>1000000){std::printf("[FAIL] unresolved %d boxes %lld, gap %.6f h %.4f q %.4f r %.4f t %.4f C %.4f \n",dep,total,(score-cmp)*1./S,x*1./S,y*1./S,r*1./S,t*1./S,C*1./S);std::exit(1);}
 int j=0;
 for(int i=1;i<5;i++)if((b[i]-a[i])*widths[i]>(b[j]-a[j])*widths[j])j=i;
 A lo=b;
 I mid=(b[j]+a[j])/2;check(a[j]<mid&&mid<b[j]);lo[j]=mid;
 visit(a,lo,dep+1);a[j]=mid;visit(a,b,dep+1);
}
int main(){
 for(pre=5;pre>=4;--pre){
   total=accepted=depth=work=0;gap=-9*S;
   visit({0,0,0,0,5*S/4},{S,S,S,up(16*S,25),pre==5?up(7*S,5):3*S/2});
   std::printf("[PASS] prefix %d boxes %lld accepted %lld depth %lld gap %lld work %lld\n",pre,total,accepted,depth,-gap,work);std::fflush(stdout);
 }
}
