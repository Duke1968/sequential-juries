// All endpoints are multiples of 1/S. Compile with signed-overflow traps.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
void test(bool ok){if(!ok){std::puts("[FAIL] copying arithmetic");std::exit(1);}}
I dn(I n,I d){test(n>=0&&d>0);return n/d;}
I up(I n,I d){test(n>=0&&d>0);return (n+d-1)/d;}
I low(I x,I y){return dn(x*y,S);}
I high(I x,I y){return up(x*y,S);}
I sq(I x){return low(x,x);}
I sqhi(I x){return high(x,x);}
I pos(I x){return max<I>(x,0);}
I p(I v,I w,I t,bool hi){
 if(v>=w)return S;
 if(hi)return min(S,up((w+v)*(2*S+high(t,high(v,w-v))),4*w));
 return dn((w+v)*(2*S+low(t,low(v,w-v))),4*w);
}
I g(I w,I v){return v<w?dn((w-v)*(w-v),4*w):0;}
I G(I w,I v){return v<w?up((w-v)*(w-v),4*w):0;}
I k(I v,I w,I t,bool hi){
 if(v>=w)return v;
 if(hi)return up((w+v)*S,2*S+low(t,low(v,w-v)));
 return dn((w+v)*S,2*S+high(t,high(v,w-v)));
}
I m(I v,I w,I t,bool hi){
 if(v>=w)return 0;
 if(hi)return up((w-v)*S,2*S-high(t,high(v,w+v)));
 return dn((w-v)*S,2*S-low(t,low(v,w+v)));
}
I mix(I l,I h,I x,I y){
 I a=x>=y?h:l;
 return up(a*x+(S-a)*y,S);
}
// Squared posterior moment at a fixed input, upper or lower.
I H(I v,I w,I t,bool hi){
 I z=hi?sqhi(v):sq(v),a=hi?sqhi(w):sq(w);
 if(z>=a)return z;
 if(hi){
    I d=2*S-high(t,z),r=S-low(t,z);
    return z+up((a-z)*sqhi(r),sq(d)-high(sqhi(t),high(z,a)));
 }
 I d=2*S-low(t,z),r=S-high(t,z);
 return z+dn((a-z)*sq(r),sqhi(d)-low(sq(t),low(z,a)));
}
I basis(I x,I y,I t){
 I r=k(x/2,y,t,false),s=m(up(x,2),y,t,false),a=p(x/2,y,t,false);
 return low(a,H(r,S,t,false))+low(S-a,H(s,S,t,false));
}
// Lower bound on vote-five gain in ADO, discarding all C-confirmation gains.
I extra(I x,I X,I y,I Y,I z,I c,I C,I s,I t){
 if(!z)return 0;
 I total=0;
 for(int i:{1,-1}){
    I a=i==1?p(x/2,Y,s,false):S-p(up(X,2),y,t,true);
    I u=i==1?k(x/2,y,t,false):m(up(X,2),y,s,false);
    I U=i==1?k(up(X,2),Y,s,true):m(x/2,Y,t,true);
    for(int j:{1,-1}){
       I b=j==1?p(u,S,s,false):S-p(U,S,t,true);
       I v=j==1?k(u,S,t,false):m(U,S,s,false);
       I V=j==1?k(U,S,s,true):m(u,S,t,true);
       I w=low(c-V,2*S-high(t,high(V,C+V)));
       total+=low(low(a,b),low(w,g(z,m(v,C,t,true))));
    }
 }
 return total;
}
I unrestricted(I v,I t,I b,I h,I l){
 I r=v,s=v,a=S,score=0;
 if(v<b){
    score=G(b,v);r=k(v,b,t,false);s=m(v,b,t,false);a=p(v,b,t,false);
 }
 auto pair=[&](I u){
    if(u>=h)return G(l,u);
    return G(h,u)+mix(p(u,h,t,false),p(u,h,t,true),G(l,k(u,h,t,false)),G(l,m(u,h,t,false)));
 };
 return score+mix(a,p(v,b,t,true),pair(r),pair(s));
}
I whole(I v,I t,I b,I h){
 if(v>=b)return 0;
 return max({unrestricted(v,t,b,h,h),unrestricted(v,t,h,b,h),unrestricted(v,t,h,h,b)});
}
// On an opening split enlarge the prior, z and the tail abilities,
// and take the lower t endpoint in the entire unrestricted continuation.
I split(I v,I z,I c,I C,I s,I b,I h){
 auto tail=[&](I u,I U){
    I i=m(U,c,s,false),j=k(u,c,s,false);
    test(i>=S/2&&j>=S/2);
    I D=2*S-low(s,low(u,c+u)),E=2*S+high(s,high(U,C-U));
    return high(high(i,sqhi(D)),whole(i,s,b,h))+high(high(j,sqhi(E)),whole(j,s,b,h));
 };
 I r=k(v,z,s,false),R=k(v,z,s,true),l=m(v,z,s,false),L=m(v,z,s,true);
 return H(v,z,s,true)+mix(p(v,z,s,false),p(v,z,s,true),tail(r,R),tail(l,L));
}
// On unanimity use descending-tail dominance. Only confirmations keep
// this tally live after C dissents.
I unanimous(I u,I U,I c,I C,I s,I t,I b,I B,I h,I H0){
 I v=m(U,c,s,false),V=m(u,C,t,true);
 if(v>=B)return 0;
 V=min(V,B);
 I r=k(v,b,t,false),R=k(V,B,s,true);
 I a=p(V,b,t,true),d=p(R,h,t,true);
 I future=G(B,v)+high(a,G(H0,r)+high(d,G(H0,k(r,h,t,false))));
 return high(high(C-u,2*S-low(s,low(u,c+u))),future);
}
// x,y,z,b,h,C,t. Remaining abilities have maximum b, second largest h.
using Box=std::array<I,7>;
bool prove(Box a,Box b){
 I x=a[0],X=b[0],y=a[1],Y=b[1],Z=b[2];
 I d=a[3],D=b[3],h=a[4],H0=b[4],c=a[5],C=b[5],s=a[6],t=b[6];
 I u=k(x/2,y,t,false),U=k(up(X,2),Y,s,true);
 if(m(U,c,s,false)>=D)return true;
 I v=min(S/2,m(x/2,Y,t,true));
 I A=sqhi(U)+unanimous(u,U,c,C,s,t,d,D,h,H0);
 I B=split(v,Z,c,C,s,D,H0);
 I rival=mix(p(x/2,Y,s,false),p(up(X,2),y,t,true),A,B);
 std::sort(a.begin(),a.begin()+5);std::sort(b.begin(),b.begin()+5);
 I bound=basis(a[2],a[3],t)+extra(a[2],b[2],a[3],b[3],a[1],c,C,s,t);
 return rival<bound;
}
I nodes=0,leaves=0,deep=0;
bool reverse_openers=false;
void visit(Box a,Box b,int dep=0){
 ++nodes;
 b[6]=min(b[6],up(S*S,sq(a[5])));
 int low=reverse_openers?1:0, high=1-low;
 b[low]=min(b[low],b[high]);a[high]=max(a[high],a[low]);
 b[4]=min(b[4],b[3]);a[3]=max(a[3],a[4]);
 b[2]=min(b[2],k(up(b[0],2),b[1],a[6],true));
 for(int j=0;j<7;++j)if(a[j]>b[j])return;
 if(prove(a,b)){++leaves;deep=max<I>(deep,dep);return;}
 int wt[7]={8,10,6,8,4,6,7};
 int pick=0;I span=0;
 for(int i=0;i<7;i++){
    I w=(b[i]-a[i])*wt[i];
    if(w>span){span=w;pick=i;}
 }
 if(dep>=110||nodes>30000000||span<10){
    std::printf("[FAIL] unresolved copy depth %d, %lld visits",dep,nodes);
    for(auto i:a)std::printf(" %.4g",double(i)/S);
    std::puts("");std::exit(1);
 }
 I mid=(a[pick]+b[pick])/2;test(a[pick]<mid);
 Box l=b,r=a;l[pick]=mid;r[pick]=mid;
 visit(a,l,dep+1);visit(r,b,dep+1);
}
int main(){
 for(bool reverse:{false,true}){
   reverse_openers=reverse;
   nodes=leaves=deep=0;
   int high=reverse?0:1;
   for(int i:{high,3}){
    Box a={0,0,0,7*S/16,0,13*S/8,0},b={S,S,3*S/4,S,S,7*S/4,up(64*S,169)};
    a[high]=0;
    a[i]=S;visit(a,b);
    std::printf("[PASS] copying case %d, reversed=%d, cumulative %lld leaves, depth %lld\n",i,int(reverse),leaves,deep);std::fflush(stdout);
   }
 }
}

