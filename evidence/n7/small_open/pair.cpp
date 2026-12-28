// Fixed-point certificate for the small opening pair exclusion. See pair.md.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using I=long long;
using std::min;
using std::max;
constexpr I S=I(1)<<24;
I cut=17*S/32;
void check(bool ok){
 if(!ok){std::puts("[FAIL] small pair arithmetic or unresolved box");std::exit(1);}
}
I dn(I n,I d){check(n>=0 && d>0);return n/d;}
I up(I n,I d){check(n>=0 && d>0);return (n+d-1)/d;}
I low(I x,I y){return dn(x*y,S);}
I high(I x,I y){return up(x*y,S);}
I sq(I x){return low(x,x);}
I sqhi(I x){return high(x,x);}

// Confirmation probability, confirmation and dissent magnitudes, one-vote gain.
I p(I v,I w,I t,bool hi){
 if(v>=w)return S;
 if(hi)return min(S,up((w+v)*(2*S+high(t,high(v,w-v))),4*w));
 return dn((w+v)*(2*S+low(t,low(v,w-v))),4*w);
}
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
I gain(I w,I v,bool hi){
 if(v>=w)return 0;
 return hi?up((w-v)*(w-v),4*w):dn((w-v)*(w-v),4*w);
}
I mix(I l,I h,I x,I y){
 I a=x>=y?h:l;
 return up(a*x+(S-a)*y,S);
}
// Expected squared magnitude after voter 1 at fixed input. Round v^2 first.
I moment(I v,I t,bool hi){
 I z=hi?sqhi(v):sq(v);
 if(z>=S)return z;
 if(hi){
   I d=2*S-high(t,z),r=S-low(t,z);
   return z+up((S-z)*sqhi(r),sq(d)-high(sqhi(t),z));
 }
 I d=2*S-low(t,z),r=S-high(t,z);
 return z+dn((S-z)*sq(r),sqhi(d)-low(sq(t),z));
}

// Lower comparator h,b,1,C,l through vote five. Lower case = lower endpoints.
// s and t are the lower and upper endpoints of the squared physical scale.
I basis(I h,I b,I t){
 I r=k(h/2,b,t,false),v=m(up(h,2),b,t,false),a=p(h/2,b,t,false);
 return low(a,moment(r,t,false))+low(S-a,moment(v,t,false));
}
I extra(I h,I H,I b,I B,I l,I c,I C,I s,I t){
 I total=0;
 for(int i:{1,-1}){
   I a=i==1?p(h/2,B,s,false):S-p(up(H,2),b,t,true);
   I u=i==1?k(h/2,b,t,false):m(up(H,2),b,s,false);
   I U=i==1?k(up(H,2),B,s,true):m(h/2,B,t,true);
   for(int j:{1,-1}){
     I d=j==1?p(u,S,s,false):S-p(U,S,t,true);
     I v=j==1?k(u,S,t,false):m(U,S,s,false);
     I V=j==1?k(U,S,s,true):m(u,S,t,true);
     I w=low(c-V,2*S-high(t,high(V,C+V)));
     total+=low(low(a,d),low(w,gain(l,m(v,C,t,true),false)));
   }
 }
 return total;
}

// Upper unrestricted increase in half magnitude for a given tail order.
I tail(I v,I t,I a,I b,I d){
 auto pair=[&](I u){
   if(u>=b)return gain(d,u,true);
   return gain(b,u,true)+mix(p(u,b,t,false),p(u,b,t,true),
        gain(d,k(u,b,t,false),true),gain(d,m(u,b,t,false),true));
 };
 if(v>=a)return pair(v);
 return gain(a,v,true)+mix(p(v,a,t,false),p(v,a,t,true),
        pair(k(v,a,t,false)),pair(m(v,a,t,false)));
}
#ifndef N7_SMALL_OPEN_HELPERS_ONLY
I rival(I x,I b,I h,I l,I c,I C,I s){
 auto after_three=[&](I u,I U){
   I i=m(U,c,s,false),j=k(u,c,s,false);
   check(i>=S/2 && j>=S/2 && 2*U<=C);
   I D=2*S-low(s,low(u,c+u)),E=2*S+high(s,high(U,C-U));
   auto f=[&](I v){
      return max({tail(v,s,b,h,l),tail(v,s,h,b,l),tail(v,s,l,b,h)});
   };
   return high(high(i,sqhi(D)),f(i))+high(high(j,sqhi(E)),f(j));
 };
 auto third=[&](I v){
   I r=k(v,S,s,false),R=k(v,S,s,true),d=m(v,S,s,false),D=m(v,S,s,true);
   return moment(v,s,true)+mix(p(v,S,s,false),p(v,S,s,true),
                    after_three(r,R),after_three(d,D));
 };
 return mix(p(x/2,x,s,false),p(up(x,2),x,s,true),
            third(k(up(x,2),x,s,true)),third(m(x/2,x,s,true)));
}

// b,h,l,C,t. Tighten only by necessary conditions. Strict separation required.
using Box=std::array<I,5>;
I leaves=0,depth=0;
void visit(Box a,Box b,I dep=0){
 for(int i=1;i<=2;i++)b[i]=min(b[i],b[i-1]);
 for(int i=1;i>=0;i--)a[i]=max(a[i],a[i+1]);
 b[4]=min(b[4],up(S*S,sq(a[3])));
 if(cut==S/2){
   // Outside the sharp uniform six-tie region, b=H and h=Q.
   b[3]=min(b[3],up(4*S+2*b[0]+17*b[1],8));
   a[1]=max(a[1],dn(8*a[3]-4*S-2*b[0],17));
 }else{
   b[3]=min(b[3],2*b[0]);a[0]=max(a[0],a[3]/2);
 }
 for(int i=0;i<=4;i++)if(a[i]>b[i])return;
 I lhs=basis(a[1],a[0],b[4])+extra(a[1],b[1],a[0],b[0],a[2],a[3],b[3],a[4],b[4]);
 I rhs=rival(min(cut,b[1]),b[0],b[1],b[2],a[3],b[3],a[4]);
 if(lhs>rhs){++leaves;depth=max(depth,dep);return;}
 int i=0;
 for(int j=1;j<=4;j++)if(b[j]-a[j]>b[i]-a[i])i=j;
 I mid=(a[i]+b[i])/2;
 check(a[i]<mid && mid<b[i]);
 Box u=b;u[i]=mid;visit(a,u,dep+1);
 a[i]=mid;visit(a,b,dep+1);
}
int main(){
 visit({7*S/8,0,0,7*S/4,0},{S,S,S,2*S,up(16*S,49)});
 std::printf("[PASS] small pair 17/32, %lld leaves, depth %lld\n",leaves,depth);
 leaves=depth=0;
 cut=S/2;
 visit({10*S/19,8*S/17,0,7*S/4,0},{S,S,S,2*S,up(16*S,49)});
 std::printf("[PASS] second voter above one half, %lld leaves, depth %lld\n",leaves,depth);
}
#endif
