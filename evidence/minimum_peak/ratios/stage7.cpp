// Position seven in a nine-voter jury. Compile with -ftrapv.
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
using Box=array<R,6>;
R s,b,U;
inline I mix(I p,I a,I d){return up(p*a+(S-p)*d,S);}
inline I mix(R p,I a,I d){return mix(a>d?p.h:p.l,a,d);}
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
Grid T2;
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
 for(int i=1;i<=4;i++)for(int k=0;k<=4-i;k++){
   if(i+k<2)continue;
   auto &Y=T2[i+1][k];auto &D=T2[k+1][i];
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
 if constexpr(j==6)return lookup(i,k,v);
 else {
    R h=A[j];
    if(v.l>=h.h)return future<j+1>(A,v,i+1,k);
    I a=future<j+1>(A,{kmin(v.l,h.l,s.h),kmax(v.h,h.h,s.l)},i+1,k);
    I d=future<j+1>(A,{dmin(v.h,h.l,s.l),dmax(v.l,h.h,s.h)},k+1,i);
    return mix(a>d?pmax(v.h,h.l,s.h):pmin(v.l,h.h,s.l),a,d);
 }
}

I bonus(R h[7],int j,R x){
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
 I h[7];for(int j=0;j<6;j++)h[j]=A[j].l;h[6]=u.l;
 sort(h,h+7,greater<I>());h[0]=S;
 I m=0,x=0,p=S;
 for(int j=3;j>=0;--j){
    I a=h[j],z=mul(a,a);
    m=(z+3*m-MU(s.h,MU(m,max0(z-m))))/4;
    // Confirmation probability at the actual input, strength <= 1.
    p=mul(p,pmin(x,S,s.l));x=kmin(x,a,s.h);
 }
 I margin=S/2+mul(mul(b.h,b.h),m)/2-MU(b.h,max(y,MU(b.h,m)));
 I mb=0;if(h[4]>0){

    R chart[7];for(int i=0;i<7;i++)chart[i]={h[i],h[i]};
    margin+=mb=bonus(chart,2,{h[3]/2,(h[3]+1)/2});
 }
 Gfloor=mb+S/2+mul(mul(b.l,b.l),m)/2;
 return margin;
}
int mode;
I tail(I v){
 // upper at t=0, normalized score.
 I a=MU(b.h,v),d=(S-a)/2,m=(S+a)/2;
 I z=up(S*S+a*a,2*S);
 I x=m*S/b.h,y=d*S/b.h;
 return z+MU(b.h,MU(S-d,quota(x,2))+MU(S-m,quota(y,2)));
}
R half(R x){return {x.l/2,up(x.h,2)};}
R pos(R x,R a){return {kmin(x.l,a.l,s.h),kmax(x.h,a.h,s.l)};}
R neg(R x,R a){return {dmin(x.h,a.l,s.l),dmax(x.l,a.h,s.h)};}
R prob(R x,R a){return {pmin(x.l,a.h,s.l),pmax(x.h,a.l,s.h)};}
I Mup(I x){
 I d=2*b.l*S+s.l*x*(S-MU(b.l,x))/S;
 return up((S*S+b.l*x)*S,d);
}
I nextBonus(R* h,I y,int i,bool main){
 if(i>=5)return 0;
 R D=h[4];I e=h[5].l;
 I p0=pmin(0,D.h,s.l);
 I A=i<=3?gain(kmax(y,D.h,s.l),e,false):0;
 I C=i>=2?gain(up(D.h,2),e,false):0;
 I p=A>C?p0:pmax(y,D.l,s.h);
 return (main?gain(y,D.l,false):0)+(p*A+(S-p)*C)/S;
}
I extraGain(R* h,int j,R x,int r){
 if(j<0){
   I z=nextBonus(h,Mup(x.h),r+1,true);
   I w=nextBonus(h,Mneg(x.l,b.l,s.h,true),5-r,false);
   I p=z>w?(S+mul(b.l,x.l))/2:pp(x.h,b.h,s.h);
   return mul(b.l,(p*z+(S-p)*w)/S);
 }
 I a=extraGain(h,j-1,pos(x,h[j]),r+1);
 I d=extraGain(h,j-1,neg(x,h[j]),4-j-r);
 R p=prob(x,h[j]);I pp=a>d?p.l:p.h;
 return (pp*a+(S-pp)*d)/S;
}
I additional(const Box&A,R u){
 I a[7],c[7];
 for(int i=0;i<6;i++){a[i]=A[i].l;c[i]=A[i].h;}
 a[6]=u.l;c[6]=u.h;
 sort(a,a+7,greater<I>());sort(c,c+7,greater<I>());
 R h[7];for(int i=0;i<7;i++)h[i]={a[i],c[i]};h[0]={S,S};
 return extraGain(h,2,half(h[3]),1);
}
template<int J> I fresh(const Box&A,I x){
 if constexpr(J==6)return tail(x);
 else {
   I h=A[J].h;
   if(x>=h)return fresh<J+1>(A,x);
   I C=fresh<J+1>(A,up(h+x,2)),D=fresh<J+1>(A,up(h-x,2));
   return up((h+x)*C+(h-x)*D,2*h);
 }
}
bool test(const Box&A,R u){
 R v=half(A[0]);
 if(mode==4){
    if(v.l>=A[1].h)return true;
    v=neg(v,A[1]);
 }else v=pos(v,A[1]);
 R d[6];I out[6];
 for(int j=2;j<mode+2;j++){
   out[j]=neg(v,A[j]).h;
   d[j]=prob(v,A[j]);
   v=pos(v,A[j]);
 }
 I margin=lower(A,u,v.h);
 I z=S-v.l,p=S;
 for(int j=mode+1;j>=2;j--){
   d[j].l=max(d[j].l,S-z);z*=2;
   p=mul(p,d[j].l);
 }

 I R1=future<3>(A,half(A[2]),1,0);
 I R2=min(R1,future<4>(A,half(A[3]),1,0));
 I pen=mode==4?S/64:0;
 I cost=mix(d[2],mix(d[3].l,0,R2),R1-pen);
 if(margin>0&&p*margin>S*cost)return true;
 I extra=additional(A,u);
 margin+=extra;Gfloor+=extra;
 I diff=-margin;
 for(int j=mode+1;j>=2;j--){
   I bound=(j==2?R1:(j==3?R2:0));
   if(d[j].l<S){
     I f=j==2?fresh<3>(A,out[j]):j==3?fresh<4>(A,out[j]):j==4?fresh<5>(A,out[j]):tail(out[j]);
     bound=min(bound,f-Gfloor);
   }
   diff=mix(d[j],diff,bound-(j==2?pen:0));
 }
 return diff<0;
}
I visits,limit=1500000,accepted,passes,attempts;
int depth,worst;
struct Retry{};
I weight[]={3,4,5,6,8,4};
void visit(Box A,int dep=0){
 depth=max(dep,depth);
 int cnt=0,mx=-1;
 for(int i=0;i<6;i++)if(A[i].h==S)cnt++,mx=i;
 R u=U;
 if(cnt==0){if(U.h<S)return; u.l=S;}
 if(cnt==1&&U.h<S)A[mx].l=S;
 if(++visits>limit||dep>78)throw Retry();
 if(test(A,u))return;
 int id=-1;I best=0;
 for(int i=0;i<6;i++){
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
 const int cuts[]={666,680,690,700,710,720,730,740,750};
 const int scales[]={0,50,125,250,375,500,600};
 const int caps[]={0,500,750,900,1000};
 for(int i=0;i<8;i++){
   for(mode=3;mode<=4;mode++){
     attempts=passes=accepted=worst=0;
     for(int j=0;j<6;j++)for(int k=0;k<4;k++){
       chart({R{cuts[i],cuts[i+1]},R{scales[j],scales[j+1]},R{caps[k],caps[k+1]}});
     }
     printf("[PASS] m=%d beta=%d..%d attempts=%lld charts=%lld visits=%lld depth=%d\n",
          mode,cuts[i],cuts[i+1],attempts,passes,accepted,worst);
     fflush(stdout);
   }
 }
}
