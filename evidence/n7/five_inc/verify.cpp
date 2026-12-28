#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main earlier_fifth
#include "../five_positions/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
constexpr int n=64;
struct Estimates { I low=10*S,high=-S,phi=-S,curve=10*S; };
// Enclose H'(y)/y and H''(y) on every feasible smooth piece.
Estimates values(R y,R t,R e){
 R r=bias(y,1,t,1),s=bias(y,1,t,-1);
 Estimates v;
 auto add=[&](R f,R g){
     v.low=min({v.low,f.l,g.l});v.high=max({v.high,f.h,g.h});
     v.phi=max(v.phi,f.h);v.curve=min(v.curve,g.l);
 };
 // For 0<y, always s<1/2<r, even on the t=1 closure.
 if(e.l<S/2 && e.l<=s.h)add(1,1);
 if(e.h>S/2 && e.h>=r.l){
    R E=lower(e,r.l);
    R u=t*sq(y),k=cut(t*(1-sq(y))/(1-u),0,S);
    R A=4-k*u;
    R m=1-(1-u)*(1+k)/A+k*(1-u)*(k-u)/sq(A);
    m=big(m,(12-4*t+sq(t))/16);
    m=cap(m,(3+u)/4);
    R h=2*(sq(k)*k+16-8*k+4*u*(1-k))/(sq(A)*A);
    add(m/E,(m+2*u*h)/E);
 }
 if(e.h>=s.l&&e.l<=r.h){
    R E=cut(e,s.l,r.h);
    R D=2-t*y*(1+y);
    R b=plus(2-t*(1+2*y-sq(y)));
    R gap=cap(plus(E-s),y);
    R p=(2+t*(1-3*sq(y)))/4;
    R c=(1-y)*b/(4*D);
    R k=R(0,E.h<=S/2?S:2*S);
    if(y.l>0)k=cap(k,gap/(E*y));
    R f=1+k*(c-p*gap/2);
    R g=1-gap*(1-3*t*y*(E+s)/2)/(2*E)+(1-y)*sq(b)/(4*sq(D)*D*E);
    add(f,g);
 }
 check(v.low<10*S);
 return v;
}
bool certificate(R t,R e){
 Estimates v[3*n/4];
 I lower=10*S;
 for(int i=0;i<3*n/4;i++){
   R y(i*S/n,(i+1)*S/n);
   v[i]=values(y,t,e);
   // Prefix minimum of all earlier curvatures versus current quotient.
   if(i<n/2){
     lower=min(lower,v[i].curve);
     if(10*lower<=7*v[i].phi)return false;
   }
 }
 // First cover z <= 1/2, then one closed z-cell at a time.
 for(int j=n/2-1;j<n;j+=1){
    I l=j<n/2?0:K(R(-S/2,-S/2),R(j*S/n,j*S/n),left(t)).l;
    I h=j<n/2?S/2:K(R(S/2,S/2),R((j+1)*S/n,(j+1)*S/n),left(t)).h;
    check(0<=l&&l<h&&h<=3*S/4);
    I lo=10*S,hi=0;
    for(int i=l*n/S;i<(h*n+S-1)/S;i++){
       lo=min(lo,v[i].low);hi=max(hi,v[i].high);
    }
    if(hi>=2*lo)return false;
 }
 return true;
}
void explore(R t,R e,int depth=0){
 if(certificate(t,e)){leaves++;deep=max(deep,I(depth));return;}
 if(++nodes>200000||depth>=30){
    std::printf("[FAIL] unresolved after %lld boxes depth %d at t %.7g..%.7g e %.7g..%.7g\n",nodes,depth,double(t.l)/S,double(t.h)/S,double(e.l)/S,double(e.h)/S);std::exit(1);
 }
 if(t.h-t.l > 3*(e.h-e.l)){
    I c=(t.l+t.h)/2; explore(R(t.l,c),e,depth+1);explore(R(c,t.h),e,depth+1);
 }else{
    I c=(e.l+e.h)/2; explore(t,R(e.l,c),depth+1);explore(t,R(c,e.h),depth+1);
 }
}
int main(){
 explore(R(0,S),R(0,S));
 std::printf("[PASS] curvature %lld boxes depth %lld\n",leaves,deep);
 return 0;
}
