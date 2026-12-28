// Closing the 13/8 to 7/4 interval for the second–sixth exchange.
#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main previous_main
#include "../second_d_below/verify.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

constexpr I lowy=15*S/32;
bool test(Box p){
 R w=p[0],y=p[1],d=p[2],t=p[3],C=p[4],c=p[5];
 R L=rational(34,100),T=t*sq(y);
 // Unit-voter moment lower derivative, minus L(y-d).
 R target=((12-4*t+sq(t))*(1-T*sq(w))/32-L)*y+L*d;
 R a=0;
 for(int i:{1,-1}){
    R r=y*bias(w,1,T,i),P0=prob(w,1,T,i);
    R h=kb(w,1,T,i),dp=pb(w,1,T,i)/y;
    if(i==1)r.h=min(r.h,3*S/4);
    for(int j:{1,-1})for(int cs:{-1,1}) a=a+branch(r,P0,h,dp,d,c,C,t,i==1,j,cs);
 }
 return target.l>a.h;
}
void rec(Box p,int depth=0){
 ++nodes;
 p[3].h=min(p[3].h,(1/sq(p[4])).h);
 if(p[3].h<p[3].l)return;
 I lo=max<I>(lowy,2*p[0].l*p[1].l/S);
 p[5].h=min(p[5].h,p[1].h+p[2].h-lo);
 p[1].l=max(p[1].l,lo+p[5].l-p[2].h);
 p[2].l=max(p[2].l,max(lo,lo+p[5].l-p[1].h));
 p[0].h=min(p[0].h,up(S*p[2].h,2*p[1].l));
 for(auto a:p)if(a.l>a.h)return;
 if(test(p)){++leaves;deep=max<I>(deep,depth);return;}
 if(depth>=120||nodes>8000000){
  std::puts("[FAIL] second-d-close unresolved box");std::exit(1);
 }
 I wt[]={4,4,7,8,4,7};int j=0;I span=0;
 for(int i=0;i<6;i++){
  I v=wt[i]*(p[i].h-p[i].l);
  if(v>span){span=v;j=i;}
 }
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 rec(p,depth+1);rec(r,depth+1);
}
int main(){
 rec({R(0,S/2),R(lowy,S),R(lowy,S),R(0,up(64*S,169)),R(13*S/8,7*S/4),R(3*S/8,S)});
 check(leaves>0);
 std::printf("[PASS] second-d-close %lld nodes %lld leaves depth %lld\n",nodes,leaves,deep);
}
