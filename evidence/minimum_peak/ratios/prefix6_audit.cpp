// Independent grid in decimal units. Compile with -ftrapv.
#include <algorithm>
#include <cstdio>
#include <array>
#include <cstdlib>
#include <functional>
using namespace std;
using Z=long long;
using Big=__int128;
constexpr Z D=1000000;
constexpr int N=500;
constexpr Z W=D/N;
struct I { Z a,b; };
using List=array<I,5>;
I beta,t,tail;
Z calls,leaves,cuts;
inline Z quot(Big p,Big q,bool upper=false){return (p+(upper?q-1:0))/q;}
inline Z floorP(Z a,Z b){return a*b/D;}
inline Z ceilP(Z a,Z b){return (a*b+D-1)/D;}
inline Z expect(I p,Z a,Z b,bool high=true){
 Z r=(a>b)==high?p.b:p.a;
 return (r*a+(D-r)*b+(high?D-1:0))/D;
}
inline Z prob(Z x,Z a,Z s,bool high){
 if(x>=a)return D;
 return quot(Big(2)*D*D*D*(a+x)+Big(s)*x*(a-x)*(a+x),4*D*D*a,high);
}
inline Z output(Z x,Z a,Z s,bool high){
 if(x>=a)return x;
 if(x<=-a)return 0;
 return quot(Big(x+a)*D*D*D,2*D*D*D+s*x*(a-x),high);
}
inline I agree(I x,I h){
 return {prob(x.a,h.b,t.a,false),prob(x.b,h.a,t.b,true)};
}
inline I nextval(I x,I h,int dir){
 if(dir<0)x={-x.b,-x.a};
 return {output(x.a,h.a,dir>0?t.b:t.a,false),
         output(x.b,h.b,dir>0?t.a:t.b,true)};
}
inline Z peak(Z signed_x,Z b,Z s,bool high){
 auto numerator=Big(D*D+signed_x*b)*D*D*D;
 auto denom=Big(2*b)*D*D*D+Big(s)*signed_x*(D*D-signed_x*b);
 return min(D,quot(numerator,denom,high));
}
inline Z peak_yes(Z x){
 auto b=beta.b;
 return min(D,quot(Big(D*D+x*b)*(2*b*D*D*Big(D)+Big(t.b)*x*(D*D-x*b)),4*Big(b)*D*D*D*D,true));
}
inline Z quad(Z x,Z h,bool up){
 return x>=h?0:quot((h-x)*(h-x),2*h,up);
}
Z residual(Z x,int r){
 if(x>=tail.b)return 0;
 Z n=tail.b;
 return quot(Big(n-x)*(r==2?5*n-3*x:23*n-9*x),(r==2?8:32)*n,true);
}
using Row=array<Z,N+1>;
Row reward[5][5];
void precompute(){
 Z h=tail.b;
 Row stop{},ahead{},behind{};
 for(int j=N-1;j>=0;--j){
    Z x=j*W,y=x+W;
    if(x>=h)continue;
    stop[j]=residual(x,2);
    ahead[j]=max(ahead[j+1],ceilP(prob(y,h,t.b,true),quad(output(x,h,t.b,false),h,true)));
    behind[j]=max(behind[j+1],quot(Big(h-x)*(h+y)*(h+y),16*h*h,true));
 }
 Row R[6][6]{};
 for(int j=N-1;j>=0;--j){
    Z x=j*W;
    if(x>=h)continue;
    R[5][0][j]=residual(x,3);
    for(int a=1;a<=4;++a)for(int b=0;b+a<=5;++b){
       if(a+b<3||max(a,b)<3)continue;
       Z copied=a==4?stop[j]:a==3?ahead[j]:b==4?behind[j]:0;
       R[a][b][j]=max(copied,R[a][b][j+1]);
    }
    for(Z v=x;v<h;v+=W){
       I before{x,x+W},ability{v,min(v+W,h)};
       auto p=agree(before,ability);
       int c=nextval(before,ability,1).a/W,d=nextval(before,ability,-1).a/W;
       for(int a=1;a<=4;a++)for(int b=0;a+b<=5;b++){
          if(a+b<3||max(a,b)<3)continue;
          Z yes=a==4?stop[c]:a==3?ahead[c]:b==4?behind[c]:0;
          Z no=b==4?stop[d]:b==3?ahead[d]:a==4?behind[d]:0;
          R[a][b][j]=max(R[a][b][j],expect(p,yes,no));
       }
    }
 }
 for(int a=1;a<=4;a++)for(int b=0;b+a<=4;b++){
    if(a+b<2)continue;
    auto &same=R[a+1][b],&opp=R[b+1][a];
    Row excess{};
    for(int j=N-1;j>=0;j--)excess[j]=max(excess[j+1],ceilP((j+1)*W,opp[j]));
    for(int j=0;j<N;j++){
       Z x=j*W,y=x+W;
       int r=peak(x,beta.b,t.b,false)/W;
       int v=peak(-y,beta.b,t.a,false)/W;
       Z a1=ceilP(peak_yes(y),same[r]);
       Z scale=D-quot(Big(t.a)*x*(D*D+x*beta.b),2*beta.b*D*D);
       Z a2=ceilP(ceilP(ceilP(scale,scale),beta.b),excess[v]);
       Z a3=ceilP(D/2-floorP(beta.a,x)/2,opp[v]);
       reward[a][b][j]=ceilP(beta.b,a1+min(a2,a3));
    }
 }
}
inline I half(I h){return {h.a/2,(h.b+1)/2};}
Z fresh(const List& v,int j,int positive,int negative,int sign,I x){
 if(j==5){
    const auto &r=reward[sign==1?positive:negative][sign==1?negative:positive];
    return *max_element(r.begin()+min<Z>(N-1,x.a/W),r.begin()+min<Z>(N-1,x.b/W)+1);
 }
 auto sub=[&](int dir){
    int z=dir*sign;
    return fresh(v,j+1,positive+(z==1),negative+(z==-1),z,nextval(x,v[j],dir));
 };
 return x.a>=v[j].b?sub(1):expect(agree(x,v[j]),sub(1),sub(-1));
}
Z extra(I* h,I x,int j){
 if(j==4){
    Z rev=peak(-x.a,beta.a,t.b,true);
    return floorP(floorP(beta.a,D-peak_yes(x.b)),quad(rev,h[4].a,false));
 }
 return expect(agree(x,h[j]),extra(h,nextval(x,h[j],1),j+1),
                        extra(h,nextval(x,h[j],-1),j+1),false);
}
bool enough(List v,I cap){
 I votes[5]{},out[5];out[0]=half(v[0]);
 Z p=D;
 for(int j=1;j<5;j++){
    votes[j]=agree(out[j-1],v[j]);
    out[j]=nextval(out[j-1],v[j],1);
    p=floorP(p,votes[j].a);
 }
 Z y=out[4].b;
 auto opening=[&](int j,Z loss){
    Z x=out[j-1].b,h=v[j].a;
    if(h>0&&x<=h)x=quot(x*(h+x),4*h,true);
    return Big(p)*quad(ceilP(beta.b,y),D,false)>beta.b*x+D*loss;
 };
 if(opening(4,0))return true;
 array<Z,6> lo,hi;
 for(int j=0;j<5;j++)lo[j]=v[j].a,hi[j]=v[j].b;
 lo[5]=cap.a;hi[5]=cap.b;
 sort(lo.begin(),lo.end());sort(hi.begin(),hi.end());
 I h[5];Z m=0;
 for(int j=0;j<4;j++){
    h[j]={lo[j+2],hi[j+2]};
    if(j==3)h[j]={D,D};
    Z z=h[j].a*h[j].a;
    m+=quot(Big(z-D*m)*(D*D-t.b*m),4*Big(D)*D*D);
 }
 h[4]={lo[1],hi[1]};
 Z lower=quot(Big(beta.a)*beta.a*m,2*D*D)+D/2;
 Z gap=quot(Big(beta.b)*beta.b*m,2*D*D)+D/2-ceilP(beta.b,max(y,ceilP(beta.b,m)));
 Z z=half(v[4]).b;
 Z upper=D/2+quot(Big(z)*z*beta.b*beta.b,2*Big(D)*D*D,true);
 upper+=ceilP(beta.b,residual(peak(z,beta.b,t.b,false),3));
 upper+=ceilP(ceilP(beta.b,D/2-floorP(beta.a,z)/2),residual(peak(-z,beta.b,t.a,false),3));
 gap+=floorP(D-votes[4].b,max(0LL,lower-upper));
 if(beta.a>0&&t.b<=floorP(beta.a,beta.a)&&h[4].a>0)
    gap+=extra(h,half(h[0]),1);
 Z three=fresh(v,4,1,0,1,half(v[3]));
 if(opening(3,three))return true;
 if(gap<=0)return false;
 Z charge=D;
 // Divide each first-dissent contribution by the original unanimity probability.
 for(int j=1;j<=3;j++){
    charge=min(charge,j==3?three:fresh(v,j+1,1,0,1,half(v[j])));
    Z c=D;
    for(int i=j;i<5;i++)c=floorP(c,votes[i].a);
    gap-=quot((D-votes[j].a)*charge,c,true);
    if(gap<=0)return false;
 }
 return true;
}
bool walk(List v,int depth){
 if(depth>60||++calls>2000000)return false;
 I cap=tail;
 int count=0,last=0;
 for(int j=0;j<5;j++)if(v[j].b==D)++count,last=j;
 if(count==0&&tail.b!=D)return true;
 if(count==0)cap.a=D;
 if(count==1&&tail.b!=D)v[last].a=D;
 if(enough(v,cap))return true;
 int p=-1;Z best=0;
 for(int i=4;i>=0;i--){
    Z w=v[i].b-v[i].a;
    Z amount=w*(i*i+6);
    if(w>1&&amount>best)p=i,best=amount;
 }
 if(p<0)return false;
 I old=v[p];
 v[p].a=(old.a+old.b)/2;
 if(!walk(v,depth+1))return false;
 v[p]={old.a,v[p].a};
 return walk(v,depth+1);
}
void region(array<I,3> v){
 beta=v[0];t=v[1];tail=v[2];
 if(t.a>ceilP(beta.b,beta.b))return;
 precompute();
 List x;x.fill({0,D});calls=0;
 if(walk(x,0)){leaves+=calls;++cuts;return;}
 int k=-1;Z best=0;
 for(int j=2;j>=0;j--){
    Z size=(v[j].b-v[j].a)*(j==0?8:j==1?3:1);
    if(size>best&&v[j].b-v[j].a>=2000)best=size,k=j;
 }
 if(k<0){
   printf("[FAIL] bound at %lld %lld %lld\n",beta.a,t.a,tail.a);exit(1);
 }
 I prev=v[k];v[k].b=(prev.b+prev.a)/2;
 region(v);v[k]={v[k].b,prev.b};region(v);
}
int main(){
 Z b[]={0,570000,650000,680000,694000,700000};
 Z s[]={0,20000,60000,120000,210000,320000,410000,490000};
 Z h[]={0,550000,740000,860000,940000,1000000};
 for(int i=0;i<5;i++){
    for(int j=0;j<7;j++)for(int k=0;k<5;k++)
       region({I{b[i],b[i+1]},I{s[j],s[j+1]},I{h[k],h[k+1]}});
    printf("[PASS] end %lld regions %lld nodes %lld\n",b[i+1],cuts,leaves);
    fflush(stdout);
    cuts=leaves=0;
 }
}
