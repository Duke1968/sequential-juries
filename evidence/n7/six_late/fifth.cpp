#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main earlier
#include "../five_positions/fifth.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
R both(R a,R b){return {min(a.l,b.l),max(a.h,b.h)};}
R clip(R a){return cut(a,0,S);}
I gainlo(I a,I u){if(a<=u)return 0;return down((a-u)*(a-u),a);}
I gainhi(I a,I u){if(a<=u)return 0;return up((a-u)*(a-u),a);}
R gain(R a,R u){return R(gainlo(a.l,u.h),gainhi(a.h,u.l));}
R mix(R p,R a,R b){return R(mixlo(p,a.l,b.l),-mixlo(p,-a.h,-b.h));}
I sec(I a,I u,bool hi){
 if(a>=u){if(!a)return S;return S-(hi?down(u*u,a):up(u*u,a));}
 return hi?up((S-u)*(S-u),S-a):down((S-u)*(S-u),S-a);
}
R L(R a,R u){return R(sec(a.l,u.h,false),sec(a.h,u.l,true));}

constexpr int N=16;
using Bound=std::array<I,N>;
struct Eff{
 R u,w,t;
 R J(R a,R b,R q){
    if(a.l>=b.h)return 0;
    R x=q*sq(a);
    return (sq(b)-sq(a))*sq(1-x)/(sq(2-x)-q*x*sq(b));
 }
 R Jw(){return R(J(right(u),left(w),right(t)).l,J(left(u),right(w),left(t)).h);}
 R prod(){
   R d=2*(1-t*sq(u));
   return d;
 }
 R diff(){
   if(w.l==0)return R(0,S/2);
   return clip(u*(2-t*(w+sq(u)))/(4*w));
 }
 I secLo(I e,I a,I b,bool high){
    if(a>b)std::swap(a,b);
    if(a>=e)return 0;
    if(b<=e)return high?up((2*e-a-b)*S,e):down((2*e-a-b)*S,e);
    return high?up(gainhi(e,a)*S,b-a):down(gainlo(e,a)*S,b-a);
 }
 // Add the normalized fifth-history contribution on each sixth-ability slab.
 void path(Bound&out,R k,R K,R m,R M,R dm,R dk,bool stable,bool plusQ=false){
    check(stable);
    R C=0-M*dk;
    // Confirmations mean both ballots support the same sign.
    if(plusQ)dm=plus(dm);
    for(int j=0;j<N;j++){
       auto at=[&](I e,bool low)->I{
         I G=gainlo(e,K.h),H=gainhi(low?(j+1)*S/N:e,k.l);
         I lo=-10*S;
         if(w.h<S){
            I z=M.l*G-m.h*H;
            lo=down(z,z>=0?S-w.l:S-w.h);
         }
         I a=dm.l>=0?gainlo(e,k.h):H;
         I b=C.l>=0?secLo(e,k.h,K.h,false):secLo(low?(j+1)*S/N:e,k.l,K.l,true);
         I sec=down(dm.l*a+C.l*b,S);
         return w.h==S?sec:max(lo,sec);
       };
       I a=j*S/N,b=(j+1)*S/N;
       out[j]=min(at(a,dk.h>0),at(b,false));
    }
 }
 // Pair the same signs across the two orders and calculate finite differences.
 void pair(int i,int j,Bound&out){
    R a=bias(u,w,t,i),b=bias(u,1,t,i);
    R p=prob(u,w,t,i),q=prob(u,1,t,i);
    R m=p*prob(a,1,t,j),k=bias(a,1,t,j);
    R Y=0,M=0;
    if(b.l<w.h){
       R B=upper(b,w.h),W=lower(w,b.l);
       Y=bias(B,W,t,j);
       M=q*prob(B,W,t,j);
    }
    if(b.h>=w.l){
       R y=j==1?lower(b,w.l):R(0),z=j==1?q:R(0);
       if(b.l>=w.h){Y=y;M=z;}
       else{Y=both(Y,y);M=both(M,z);}
    }
    bool stable=w.l>S/8;
    R dm=0,dk=0;
    if(stable&&b.h<=w.l){
       R d=prod()/(D(i*u,w,t)*D(i*u,1,t));
       dk=(k*t*j*b-1+j*d*(1-k*t*(1-j*a-j*b)))/D(j*b,w,t);
       R db=j*((2+t*(1-sq(a)-a*b-sq(b)))*d+b*((2-t*sq(b))/w-t))/4;
       dm=(0-i*diff())*prob(a,1,t,j)+q*db;
    }else if(w.h<S){
       dm=(M-m)/(1-w);dk=(Y-k)/(1-w);stable=true;
    }else{check(false);return;}
    path(out,k,Y,m,M,dm,dk,stable,j==1);
 }
 struct Answer{Bound A,B,C;};
 R base(){
    R p=prob(u,1,t,1),r=bias(u,1,t,1),s=bias(u,1,t,-1);
    R M=Jw();
    R lo(-10*S,10*S);
    check(w.h<S||w.l>=15*S/16);
    if(w.h<S)lo=(mix(p,gain(w,r),gain(w,s))-M)/(1-w);
    if(w.l>=S/2){
        R x=t*sq(u),a=left(u),b=right(t);
        R m=sq(a)+J(a,1,b);
        R Z=right(x);
        // slope average over squared abilities
        R D1=4*(1-Z)-Z*(t-Z),Dw=4*(1-Z)-Z*(t*sq(w)-Z);
        R slope=4*sq(1-Z)*(1-Z)/(D1*Dw);
        R f=0-1+m/right(w)+(1+w)*slope;
        if(r.h>w.l&&w.h<S)f=f-mix(p,gain(r,w)*r,gain(s,w)*s)/(w*(1-w));
        check(r.h<=w.l||w.h<S);
        lo=w.h==S ? f : big(lo,f);
    }
    return lo;
 }
 Answer use(){
    Answer ret;
    R q=prob(u,1,t,-1),s=bias(u,1,t,-1);
    R p=prob(u,w,t,-1),r=bias(u,w,t,-1);
    R z=L(w,u),g=gain(w,s);
    R d=prod()/(D(0-u,w,t)*D(0-u,1,t));
    R C=z+diff()*g-p*(L(w,s)+(2-r-s)*d);
    if(w.h<S)C=big(C,z+(q*g-p*gain(1,r))/(1-w));
    R M=base();
    Bound a,b,c,h;
    pair(1,-1,a);pair(-1,-1,b);
    pair(1,1,c);pair(-1,1,h);
    for(int j=0;j<N;j++){
       I f=M.l+a[j]+b[j];ret.A[j]=f+h[j];ret.B[j]=f+c[j];ret.C[j]=C.l+h[j];
    }
    return ret;
 }
 Answer copy(){
    Answer ret;
    R q=prob(u,1,t,-1),s=bias(u,1,t,-1),g=gain(w,s);
    R d=1-w;
    R m=0,b=0,B=0,n=0;
    if(s.l<w.h){
       R V=upper(s,w.h),h=lower(w,s.l);
       m=prob(V,h,t,-1);b=bias(V,h,t,-1);
       B=bias(V,h,t,1);n=1-m;
    }
    if(s.h>=w.l){
       if(s.l>=w.h){m=0;n=1;B=s;}
       else{m=both(m,0);n=both(n,1);B=both(B,s);}
    }
    for(int j=0;j<N;j++){
        R E(j*S/N,(j+1)*S/N);
        ret.A[j]=0;
        ret.B[j]=(q*(g+m*gain(E,b)-gain(E,s))/d).l;
        ret.C[j]=((gain(1,u)+q*(g+n*gain(E,B)))/d).l;
    }
    return ret;
 }
 Answer solve(){
   if(u.l>=w.h)return copy();
   if(u.h<=w.l)return use();
   auto a=Eff{upper(u,w.h),lower(w,u.l),t}.use(),b=Eff{lower(u,w.l),upper(w,u.h),t}.copy();
   for(int j=0;j<N;j++){
     a.A[j]=min(a.A[j],b.A[j]);a.B[j]=min(a.B[j],b.B[j]);a.C[j]=min(a.C[j],b.C[j]);
   }
   return a;
 }
};
using Answer=Eff::Answer;
// Sliding interval minima in a sparse table. All endpoints are closed.
template<int n> struct Table{
 using G=std::array<Answer,7*n/8>;
 R w,t;
 G data[12];
 void init(){
    constexpr I D=S/n;
    for(int i=0;i<7*n/8;i++)data[0][i]=Eff{R(i*D,(i+1)*D),w,t}.solve();
    for(int k=1;(1<<k)<=7*n/8;k++){
      int b=1<<(k-1);
      for(int i=0;i+(1<<k)<=7*n/8;i++){
         auto&a=data[k-1][i],&c=data[k-1][i+b],&d=data[k][i];
         for(int j=0;j<N;j++){d.A[j]=min(a.A[j],c.A[j]);d.B[j]=min(a.B[j],c.B[j]);d.C[j]=min(a.C[j],c.C[j]);}
      }
    }
 }
 struct Range{const Answer&a,&b;};
 Range get(R v)const{
    int i=min<I>(7*n/8-1,v.l*n/S),h=min<I>(7*n/8,max<I>(i+1,up(v.h*n,S)));
    int k=31-__builtin_clz(h-i);
    return {data[k][i],data[k][h-(1<<k)]};
 }
 bool solve(bool debug=false){
    if(w.h==S&&w.l<15*S/16)return false;
    init();
    constexpr I D=S/n;
    for(int z=0;z<n;z++){
       R h(z*D,(z+1)*D);Bound loss{},low{};
       for(int i=0;i<3*n/4;i++){
          R v(i*D,(i+1)*D);
          R p=1,r=v,s=0;
          if(i<=z){
            p=prob(v,h,t,1);r=bias(v,h,t,1);s=bias(v,h,t,-1);
            if(i==z){r=both(v,r);p=both(1,p);}
          }
          auto L=get(r),M=get(s);
          for(int j=0;j<N;j++){
             // The winning margin must pay every possible opening split up to this bin.
             if(i<n/2){
                I g=mixlo(p,min(L.a.A[j],L.b.A[j]),min(M.a.A[j],M.b.A[j]));
                loss[j]=max(loss[j],up(-v.h*g,S));low[j]=max(low[j],-g);
             }
             {
               I g=mixlo(p,min(L.a.C[j],L.b.C[j]),min(M.a.B[j],M.b.B[j]));
               if(i>=3*n/16?g*v.l<=loss[j]*S:g*(w.h<=3*S/8?1:5)<=low[j]){
                 if(debug)printf("[FAIL] r%.4f z%.4f j%d A%.7f B%.7f ",double(i)/n,double(z)/n,j,double(g)/S,double(loss[j])/max<I>(1,v.l));
                 return false;
               }
             }
          }
       }
    }
    return true;
 }
};
template<int n> bool verify(R w,R t,bool dbg=false){
 static Table<n> a;a.w=w;a.t=t;return a.solve(dbg);
}
void sweep(R w,R t,int dep=0){
   ++nodes;
   bool ok=dep<8?verify<32>(w,t):dep<11?verify<64>(w,t):dep<15?verify<128>(w,t):dep<18?verify<256>(w,t):verify<512>(w,t);
   if(ok){leaves++;deep=max<I>(deep,dep);return;}
   if(dep>=21||nodes>35000){
      (void)verify<512>(w,t,true);
      printf("[FAIL] nodes%lld depth%d w%.7g..%.7g t%.7g..%.7g\n",nodes,dep,double(w.l)/S,double(w.h)/S,double(t.l)/S,double(t.h)/S);exit(1);
   }
   if(4*(w.h-w.l)>t.h-t.l){
      I m=(w.h+w.l)/2;sweep(R(w.l,m),t,dep+1);sweep(R(m,w.h),t,dep+1);
   }else{
      I m=(t.h+t.l)/2;sweep(w,R(t.l,m),dep+1);sweep(w,R(m,t.h),dep+1);
   }
}
int main(){
 for(int j=0;j<8;j++){sweep(R(j*S/8,(j+1)*S/8),R(0,S),3);
 printf("[PASS] slice%d leaves %lld depth %lld\n",j,leaves,deep);fflush(stdout);}
 printf("[PASS] leaves %lld depth %lld\n",leaves,deep);
}
