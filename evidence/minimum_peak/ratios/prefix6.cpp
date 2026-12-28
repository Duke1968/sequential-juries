// n=9, maximum sixth. Fixed-point interval certificate. Use -ftrapv.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <cstdint>
#include <cstdio>
using namespace std;
using I=long long;
constexpr I S=1ll<<19;
constexpr int L=9,N=1<<L;
constexpr I H=S/N;
inline I max0(I x){return max(0LL,x);}
inline I up(I x,I d){return (x+d-1)/d;}
inline I mul(I x,I y){return x*y/S;}
inline I MU(I x,I y){return up(x*y,S);}
struct R{I l,h;};
using Box=array<R,5>;
R s,b,U;
inline I mix(I p,I a,I d){return up(p*a+(S-p)*d,S);}
inline I gain(I x,I h,bool high){
 if(x>=h)return 0;
 return ((h-x)*(h-x)+(high?2*h-1:0))/(2*h);
}
inline I pmin(I x,I a,I t){
 if(x>=a)return S;
 return (x+a)*(2*S*S+t*x*(a-x)/S)/(4*a*S);
}
inline I pmax(I x,I a,I t){
 if(x>=a)return S;
 return min(S,up((x+a)*(2*S*S+up(t*x*(a-x),S)),4*a*S));
}
inline I kmin(I x,I a,I t){
 if(x>=a)return x;
 return (x+a)*(S*S)/(2*S*S+up(t*x*(a-x),S));
}
inline I kmax(I x,I a,I t){
 if(x>=a)return x;
 return up((x+a)*(S*S),2*S*S+t*x*(a-x)/S);
}
inline I dmin(I x,I a,I t){
 if(x>=a)return 0;
 return (a-x)*(S*S)/(2*S*S-t*x*(a+x)/S);
}
inline I dmax(I x,I a,I t){
 if(x>=a)return 0;
 return up((a-x)*(S*S),2*S*S-up(t*x*(a+x),S));
}
inline I Mpos(I x,I beta,I t){
 return (S*S+x*beta)*S/(2*beta*S+up(t*x*(S-mul(beta,x)),S));
}
inline I Mneg(I x,I beta,I t,bool high){
 I a=(S*S-x*beta)*S;
 I d=2*beta*S-(high?up(t*x*(S+MU(beta,x)),S):t*x*(S+mul(beta,x))/S);
 return high?up(a,d):a/d;
}
inline I pp(I x,I beta,I t){
 return min(S,up((S+MU(beta,x))*(2*S*S+up(t*x*(S-mul(beta,x)),beta)),4*S*S));
}
using Row=array<I,N+1>;
using Grid=array<array<Row,7>,7>;
Grid T2,T3;
I table[5][5][L+1][N];
inline I quota(I x,int r){
 if(x>=U.h)return 0;
 return U.h-x-(r==2?3:9)*(U.h-x)*(U.h+x)/((r==2?8:32)*U.h);
}
inline I strength(I x,I h,I t){
 return MU(pmax(x+H,h,t),gain(kmin(x,h,t),h,true));
}
void prep(){
 // Upper bounds on the benefit of continuing after a stop, in units of B.
 for(int i=0;i<=5;++i)for(int k=0;k<=5-i+1 && k<=5;++k){
   if(i+k<4||max(i,k)<4)continue;
   auto &A=T2[i][k];
   for(int l=N-1;l>=0;l--){
     I x=l*H,val=0,h=U.h;
     if(x<h){
       if(max(i,k)==5)val=quota(x,2);
       else if(i==4)val=strength(x,h,s.h);
       else val=up((h-x)*(h+x+H)*(h+x+H),16*h*h);
     }
     A[l]=max(A[l+1],val);
   }
 }
 for(int i=1;i<=5;++i)for(int k=0;k<=5-i;++k){
   if(i+k<3||max(i,k)<3)continue;
   auto &Z=T3[i][k];auto &A=T2[i+1][k];auto &D=T2[k+1][i];
   for(int l=N-1;l>=0;l--){
     I x=l*H,v=Z[l+1];
     if(x<U.h){
       if(max(i,k)==5)v=quota(x,3);
       else {
         v=max(v,A[l]);
         for(I y=x;y<U.h;y+=H){
           I w=min(U.h,y+H);
           I a=A[kmin(x,y,s.h)/H],d=D[dmin(x+H,y,s.l)/H];
           v=max(v,mix(a>d?pmax(x+H,y,s.h):pmin(x,w,s.l),a,d));
         }
       }
     }
     Z[l]=v;
   }
 }
 for(int i=1;i<=4;i++)for(int k=0;k<=4-i;k++){
   if(i+k<2)continue;
   auto &Y=T3[i+1][k];auto &D=T3[k+1][i];
   auto &A=table[i][k];
   Row rev{};for(int l=N-1;l>=0;l--)rev[l]=max(rev[l+1],MU((l+1)*H,D[l]));
   for(int l=0;l<N;l++){
     I x=l*H, y=x+H;
     I c=min<I>(N,Mpos(x,b.h,s.h)/H),d=min<I>(N,Mneg(y,b.h,s.l,false)/H);
     I q=S-s.l*x*(S+mul(b.h,x))/(2*b.h*S);
     I mt=MU(MU(b.h,MU(q,q)),rev[d]);
     I alt=MU(up(S-mul(b.l,x),2),D[d]);
     A[0][l]=MU(b.h,MU(pp(y,b.h,s.h),Y[c])+min(mt,alt));
   }
   for(int r=1;r<=L;r++)for(int l=0;l+(1<<r)<=N;l++)A[r][l]=max(A[r-1][l],A[r-1][l+(1<<(r-1))]);
 }
}
inline I lookup(int i,int k,R x){
 int left=min<I>(N-1,x.l/H), right=min<I>(N-1,x.h/H);
 int r=31-__builtin_clz((unsigned)(right+1-left));
 auto &A=table[i][k][r];return max(A[left],A[right+1-(1<<r)]);
}
template<int j>
I future(const Box&A,R v,int i,int k){
 if constexpr(j==5)return lookup(i,k,v);
 else {
    R h=A[j];
    if(v.l>=h.h)return future<j+1>(A,v,i+1,k);
    I a=future<j+1>(A,{kmin(v.l,h.l,s.h),kmax(v.h,h.h,s.l)},i+1,k);
    I d=future<j+1>(A,{dmin(v.h,h.l,s.l),dmax(v.l,h.h,s.h)},k+1,i);
    return mix(a>d?pmax(v.h,h.l,s.h):pmin(v.l,h.h,s.l),a,d);
 }
}

I bonus(R h[6],int j,R x){
 if(j<0){
    I q=S-pp(x.h,b.h,s.h);
    I r=Mneg(x.l,b.l,s.h,true);
    return mul(q,mul(b.l,gain(r,h[4].l,false)));
 }
 I a=bonus(h,j-1,{kmin(x.l,h[j].l,s.h),kmax(x.h,h[j].h,s.l)});
 I d=bonus(h,j-1,{dmin(x.h,h[j].l,s.l),dmax(x.l,h[j].h,s.h)});
 I p=a>d?pmin(x.l,h[j].h,s.l):pmax(x.h,h[j].l,s.h);
 return (p*a+(S-p)*d)/S;
}
I Gfloor;
I lower(const Box&A,R u,I y){
 I h[6];for(int j=0;j<5;j++)h[j]=A[j].l;h[5]=u.l;
 sort(h,h+6,greater<I>());h[0]=S;
 I m=0;
 for(int j=3;j>=0;--j){
    I a=h[j],z=mul(a,a);
    m=(z+3*m-MU(s.h,MU(m,max0(z-m))))/4;
 }
 I margin=S/2+mul(mul(b.h,b.h),m)/2-MU(b.h,max(y,MU(b.h,m)));
 if(h[4]>0&&b.l>0&&s.h<=mul(b.l,b.l)){
    I hi[6];for(int i=0;i<5;i++)hi[i]=A[i].h;hi[5]=u.h;sort(hi,hi+6,greater<I>());
    R chart[6];for(int i=0;i<6;i++)chart[i]={h[i],hi[i]};
    margin+=bonus(chart,2,{h[3]/2,(hi[3]+1)/2});
 }
 Gfloor=S/2+mul(mul(b.l,b.l),m)/2;
 return margin;
}
bool test(const Box&A,R u){
 R v{A[0].l/2,(A[0].h+1)/2};
 I d[5];I p=S,early=0,negative=0;
 for(int j=1;j<=4;j++){
    if(j==3)early=v.h;
    if(j==4)negative=S-pmax(v.h,A[j].l,s.h);
    d[j]=pmin(v.l,A[j].h,s.l);
    v={kmin(v.l,A[j].l,s.h),kmax(v.h,A[j].h,s.l)};
 }
 I margin=lower(A,u,v.h);
 if(margin<=0)return false;
 I z=S-v.l;
 for(int j=4;j>=1;j--){
    d[j]=max(d[j],S-z);z*=2;
    p=mul(p,d[j]);
 }
 I opening=0;for(int i=0;i<4;i++)opening=kmax(opening,A[i].h,s.l);
 I cost0=opening;
 if(opening<=A[4].l && A[4].l>0)cost0=up((opening+A[4].l)*opening,4*A[4].l);
 if(p*gain(MU(b.h,v.h),S,false)>b.h*cost0)return true;
 I R1=future<2>(A,{A[1].l/2,(A[1].h+1)/2},1,0);
 I R2=min(R1,future<3>(A,{A[2].l/2,(A[2].h+1)/2},1,0));
 I R3=min(R2,future<4>(A,{A[3].l/2,(A[3].h+1)/2},1,0));
 I cost=mix(d[1],mix(d[2],mix(d[3],0,R3),R2),R1);
 if(p*margin>S*cost)return true;
 if(negative>0){
   I x=(A[4].h+1)/2;
   I H4=S/2+up(MU(b.h,x)*MU(b.h,x),2*S);
   I g=MU(b.h,quota(Mpos(x,b.h,s.h),3)); // charge full mass on confirmation
   I m=Mneg(x,b.h,s.l,false);
   H4+=g+MU(MU(b.h,up(S-mul(b.l,x),2)),quota(m,3));
   margin+=mul(negative,max0(Gfloor-H4));
   if(p*margin>S*cost)return true;
 }
 I c=early;
 if(c>0&&early<=A[3].l)c=up(c*(c+A[3].l),4*A[3].l);
 I miss=future<4>(A,{A[3].l/2,(A[3].h+1)/2},1,0);
 return p*gain(MU(b.h,v.h),S,false)>b.h*c+S*miss;
}
I visits,limit=1500000,accepted,passes,attempts;
int depth,worst;
struct Retry{};
I weight[]={2,3,4,6,8};
void visit(Box A,int dep=0){
 depth=max(dep,depth);
 int cnt=0,mx=-1;
 for(int i=0;i<5;i++)if(A[i].h==S)cnt++,mx=i;
 R u=U;
 if(cnt==0){if(U.h<S)return; u.l=S;}
 if(cnt==1&&U.h<S)A[mx].l=S;
 if(++visits>limit||dep>58)throw Retry();
 if(test(A,u))return;
 int id=-1;I best=0;
 for(int i=0;i<5;i++){
   I w=weight[i]*(A[i].h-A[i].l);
   if(w>best&&A[i].h-A[i].l>1)best=w,id=i;
 }
 if(id<0)throw Retry();
 I l=A[id].l,h=A[id].h,c=(l+h)/2;
 A[id].h=c;visit(A,dep+1);
 A[id]={c,h};visit(A,dep+1);
}
using Chart=array<R,3>;
void chart(Chart W,int level=0){
 // Boundaries in thousandths. Physical s = B^2 is below beta^2.
 if(1000*W[1].l>W[0].h*W[0].h)return;
 auto ticks=[](R t){return R{t.l*S/1000,up(t.h*S,1000)};};
 b=ticks(W[0]);s=ticks(W[1]);U=ticks(W[2]);
 visits=depth=0;
 ++attempts;
 prep();
 Box A;A.fill({0,S});
 try{
    visit(A);
    accepted+=visits;++passes;worst=max(worst,depth);
 }catch(Retry){
    int id=-1;I top=0;
    for(int i=0;i<3;i++){
      I width=W[i].h-W[i].l;
      I w=width*(i==0?8:i==1?4:1);
      if(width>1&&w>top)top=w,id=i;
    }
    if(id<0||level>=22){
       printf("[FAIL] chart %lld %lld %lld %lld %lld %lld calls %lld d%d\n",W[0].l,W[0].h,W[1].l,W[1].h,W[2].l,W[2].h,visits,depth);
       exit(1);
    }
    I a=W[id].l,z=W[id].h,m=(a+z)/2;
    W[id].h=m;chart(W,level+1);
    W[id]={m,z};chart(W,level+1);
 }
}
int main(){
 int beta[]={0,500,600,640,670,690,700};
 int scales[]={0,30,70,125,200,300,400,490};
 int caps[]={0,500,700,820,900,960,1000};
 for(int i=0;i<6;i++){
   for(int j=0;j<7;j++){
     for(int k=0;k<6;k++){
       chart({R{beta[i],beta[i+1]},R{scales[j],scales[j+1]},R{caps[k],caps[k+1]}});
     }
   }
   printf("[PASS] beta %d..%d /1000 attempts %lld accepted %lld visits %lld depth %d\n",beta[i],beta[i+1],attempts,passes,accepted,worst);
   fflush(stdout);
   attempts=passes=accepted=worst=0;
 }
}
