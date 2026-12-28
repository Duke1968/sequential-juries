// The cases and common envelopes are proved in README.md.
#define N7_SMALL_OPEN_HELPERS_ONLY
#include "../small_open/pair.cpp"
using Box=std::array<I,5>;
constexpr I lim=5*S/8;
enum Case{Triple,Third,Low,High,Sharp,Stopped,Outside,Asymmetric};
I leaves,depth,smallest;
I anytime(I v,I s,I c,I C,I a,I b,I d){
 I plus=k(v,c,s,false),minus=m(v,c,s,false);
 check(plus>=S/2 && minus>0 && 2*v<=c);
 I dp=2*S+high(s,high(v,C-v));
 I dm=2*S-low(s,low(v,c+v));
 auto term=[&](I h,I D){
    I weight=h<S/2 ? up(S*S,4*(S-h)) : h;
    return high(sqhi(D),high(weight,tail(h,s,a,b,d)));
 };
 return sqhi(v)+term(plus,dp)+term(minus,dm);
}
I upper3(I x,I y,I z,I s,I c,I C,I a,I b,I d){
 auto H=[&](I v){return anytime(v,s,c,C,a,b,d);};
 auto G=[&](I v){
    if(v>=z)return H(v);
    return mix(p(v,z,s,false),p(v,z,s,true),H(k(v,z,s,true)),H(m(v,z,s,true)));
 };
 I v=up(x,2);
 if(v>=y)return G(v);
 return mix(p(v,y,s,false),p(v,y,s,true),G(k(v,y,s,true)),G(m(v,y,s,true)));
}
I triple(I H,I R,I L,I s,I c,I C){
 I best=0;
 for(int mask=0;mask<4;mask++){
    I x=(mask&1)?H:L,y=(mask&2)?R:L,b=(mask&1)?L:H,d=(mask&2)?L:R;
    std::array<I,3> arr{min(L,lim),min(y,lim),min(x,lim)};
    std::sort(arr.begin(),arr.end());
    if(b<d)std::swap(b,d);
    do{
       auto take=[&](I u,I v,I w){
         best=max(best,upper3(arr[0],arr[1],arr[2],s,c,C,u,v,w));
       };
       take(S,b,d);take(b,S,d);take(d,S,b);
    }while(std::next_permutation(arr.begin(),arr.end()));
 }
 return best;
}
// Suppressed gains on unanimity, dissent by C, dissent by the unit voter.
I omission(I X,I c,I C,I s,I t,I D,I z0,I d0,I E){
 if(!X)return 0;
 I a=k(X/2,X,t,false),b=k(a,z0,t,false);
 I U=k(k(5*S/16,5*S/8,s,true),S,s,true);
 I j=m(U,c,s,false),J=m(b,C,t,true);
 if(J>=S)return 0;
 I mass=low(p(X/2,5*S/8,s,false),p(a,S,s,false));
 I W=low(c-U,2*S-high(t,high(U,C+U)));
 I v=m(j,S,t,true),V=m(J,S,s,false);
 I extra=low(S-p(v,d0,t,true),gain(E,m(V,D,t,true),false));
 return low(low(mass,W),low(S-p(J,S,t,true),gain(d0,v,false)+extra));
}
I stopped(Box lo,Box hi){
 I h=lo[0],r=lo[1],l=lo[2],c=lo[3],s=lo[4];
 I H=hi[0],R=hi[1],L=hi[2],C=hi[3],t=hi[4];
 I best=0;
 I cuts[]={0,S/2,19*S/32,5*S/8};
 for(int i=0;i<3;i++){
    I x=min(cuts[i+1],L),y=min(5*S/8,L);
    if(y<cuts[i])continue;
    auto consider=[&](I z,I d,I e,I z0,I d0){
       if(z<9*S/10||d<7*S/10)return;
       I ub=max(upper3(x,y,z,s,c,C,S,d,e),upper3(y,x,z,s,c,C,S,d,e));
       I loss=omission(cuts[i],c,C,s,t,d,max(z0,9*S/10),max(d0,7*S/10),e);
       best=max(best,ub-loss);
    };
    consider(H,R,L,h,r);
    consider(R,H,L,r,h);
    consider(L,H,R,l,h);
 }
 return best;
}
I bound(Case test,I H,I R,I L,I s,I c,I C){
 if(test==Triple)return triple(H,R,L,s,c,C);
 if(test==Asymmetric){
    I x=min(3*S/8,L),y=min(up(7*S,10),L);
    auto f=[&](I z,I d,I e){
       if(z<9*S/10 || d<7*S/10)return I(0);
       return max(upper3(x,y,z,s,c,C,S,d,e),upper3(y,x,z,s,c,C,S,d,e));
    };
    return max({f(H,R,L),f(R,H,L),f(L,H,R)});
 }
 if(test==Third || test==Outside){
    I x=min(test==Third?7*S/16:15*S/32,R);
    return max({upper3(x,x,S,s,c,C,H,R,L),upper3(x,x,S,s,c,C,R,H,L),
                upper3(x,x,S,s,c,C,L,H,R)});
 }
 I cut0=(test==Low?15*S/32:test==High?5*S/8:3*S/4);
 I x=min(cut0,R),y=min(cut0,L);
 I best=upper3(y,y,H,s,c,C,S,R,L);
 if(test!=Sharp){
    best=max({best,upper3(x,y,H,s,c,C,S,L,L),upper3(y,x,H,s,c,C,S,L,L)});
 }
 if(test!=Sharp || R>=19*S/20)best=max(best,upper3(y,y,R,s,c,C,S,H,L));
 if(test!=Sharp || L>=19*S/20)best=max(best,upper3(y,y,L,s,c,C,S,H,R));
 return best;
}
void certify(Case test,Box lo, Box hi,int lev=0){
 check(lev<90 && leaves<5000000);
 if(test==Third){
    lo[0]=max(lo[0],lo[3]/2);hi[3]=min(hi[3],2*hi[0]);
 }
 if(test==Outside){
    lo[0]=max(lo[0],9*S/19);
    lo[1]=max(lo[1],(8*lo[3]-4*S-2*hi[0])/17);
    hi[3]=min(hi[3],up(4*S+2*hi[0]+17*hi[1],8));
 }
 for(int j=1;j>=0;--j)lo[j]=max(lo[j],lo[j+1]);
 for(int j=1;j<=2;++j)hi[j]=min(hi[j],hi[j-1]);
 hi[4]=min(hi[4],up(S*S,sq(lo[3])));
 for(int j=0;j<5;j++)if(lo[j]>hi[j])return;
 auto [h,r,l,c,s]=lo;
 auto [H,R,L,C,t]=hi;
 I lb=basis(r,h,t)+extra(r,R,h,H,l,c,C,s,t);
 if(test==Sharp)lb+=S/640;
 I ub=test==Stopped?stopped(lo,hi):bound(test,H,R,L,s,c,C);
 if(lb>ub){
    ++leaves;depth=max<I>(depth,lev);smallest=min(smallest,lb-ub);return;
 }
 int w[5]={6,6,4,5,4},j=0;
 for(int i=1;i<5;i++)if(w[i]*(hi[i]-lo[i])>w[j]*(hi[j]-lo[j]))j=i;
 I mid=(hi[j]+lo[j])/2;
 check(mid>lo[j] && mid<hi[j]);
 Box a=hi,b=lo;
 a[j]=b[j]=mid;
 certify(test,lo,a,lev+1);certify(test,b,hi,lev+1);
}
// Larger gap in the three-ratio tie theorem.
void compare(I q,I r,I h,I H,I s,I t,int depth0){
 h=max({h,low(17*S/16,q),9*S/16-high(3*S/16,r)});
 I c=max(13*S/8,(4*S+2*h+17*q)/8);
 t=min(t,up(S*S,sq(c)));
 if(h>H || t<s || c>7*S/4)return;
 I lb=basis(q,h,t);
 I ub=upper3(r,r,S,s,c,7*S/4,H,r,r);
 if(lb>ub){
    ++leaves;depth=max<I>(depth,depth0);smallest=min(smallest,lb-ub);return;
 }
 check(depth0<60 && leaves<2000000);
 int dep=depth0+1;
 if(2*(r-q)>=max(H-h,t-s)){
  I m=(q+r)/2; check(q<m && m<r);compare(q,m,h,H,s,t,dep);compare(m,r,h,H,s,t,dep);
 }else if(H-h>=t-s){
  I m=(h+H)/2; check(h<m && m<H);compare(q,r,h,m,s,t,dep);compare(q,r,m,H,s,t,dep);
 }else{
  I m=(s+t)/2; check(s<m && m<t);compare(q,r,h,H,s,m,dep);compare(q,r,h,H,m,t,dep);
 }
}
#ifndef N7_SMALL_CLOSE_HELPERS_ONLY
int main(){
 smallest=10*S;
 compare(0,up(10*S,19),0,S,0,up(64*S,169),0);
 check(leaves && smallest>0);
 std::printf("[PASS] joint tie theorem %lld boxes depth %lld slack %lld\n",leaves,depth,smallest);
 for(Case test:{Triple,Third,Low,High,Sharp,Stopped,Outside,Asymmetric}){
    leaves=depth=0;smallest=10*S;
    Box lo={0,0,0,13*S/8,0};
    if(test==Low || test==High) lo[0]=5*S/8;
    if(test==High)lo[4]=S/5;
    if(test==Sharp)lo={19*S/20,4*S/5,0,13*S/8,3*S/10};
    if(test==Stopped || test==Asymmetric)lo={9*S/10,7*S/10,0,13*S/8,0};
    certify(test,lo,{S,S,S,7*S/4,test==Stopped?up(S,5):up(64*S,169)});
    check(leaves && smallest>0);
    std::printf("[PASS] small opening %d, %lld boxes depth %lld slack %lld\n",int(test),leaves,depth,smallest);
 }
}
#endif
