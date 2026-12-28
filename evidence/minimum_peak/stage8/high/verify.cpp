#include <cstdio>
#include <algorithm>
#include <array>
#include <cstdlib>
#include <cstdint>
using namespace std;
using I=int64_t;
constexpr I S=1<<18;
struct R{I l,h;};
using Box=array<R,7>;
inline R big(R a,R b){return {max(a.l,b.l),max(a.h,b.h)};}
inline R small(R a,R b){return {min(a.l,b.l),min(a.h,b.h)};}
inline I divup(I n,I d){return (n+d-1)/d;}
inline I gain(I x,I a,bool hi){
 if(x>=a)return 0;
 return ((a-x)*(a-x)+(hi?2*a-1:0))/(2*a);
}
inline I avg(R p,I A,I B,bool hi){
 if(!hi){if(A<B)swap(A,B),p={S-p.h,S-p.l};return (p.l*A+(S-p.l)*B)/S;}
 if(A<B)swap(A,B),p={S-p.h,S-p.l};
 return divup(p.h*A+(S-p.h)*B,S);
}
struct Step{R p,r,s;};
inline Step update(R x,R a,R t){
 I b=x.l,d=min(x.h,a.l),e=min(x.h,a.h);
 I pn=(a.h+b)*(2*S*S+t.l*b*(a.h-b)/S);
 I qn=(a.l+d)*(2*S*S+divup(t.h*d*(a.l-d),S));
 I pl=pn/(4*a.h*S),ph=d==a.l?S:divup(qn,4*a.l*S);
 I rl=x.l>=a.l?x.l:(x.l+a.l)*(S*S)/(2*S*S+divup(t.h*x.l*(a.l-x.l),S));
 I rh=max(x.h,divup((e+a.h)*(S*S),2*S*S-t.l*e*(e-a.h)/S));
 I sl=(a.l-d)*(S*S)/(2*S*S-t.l*d*(a.l+d)/S);
 I sh=divup((a.h-b)*(S*S),2*S*S-divup(t.h*b*(a.h+b),S));
 return {{pl,ph},{rl,rh},{sl,sh}};
}


inline R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
inline R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
inline I down(I x,I y){return x/y-(x%y<0);}
inline R operator*(R a,R b){
 I lo=min({a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h}),hi=max({a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h});
 return {down(lo,S),-down(-hi,S)};
}
inline R operator/(R a,R b){
 if(b.l<=0)exit(3);
 return {down(a.l*S,a.l>=0?b.h:b.l),-down(-a.h*S,a.h>=0?b.l:b.h)};
}
inline R K(I n){return {n*S,n*S};}
inline R sq(R v){return v*v;}
inline R mixR(R p,R a,R b){return {avg(p,a.l,b.l,false),avg(p,a.h,b.h,true)};}
inline R sqgap(R x,R h){return {gain(x.h,h.l,false),gain(x.l,h.h,true)};}
inline R slope(R x,R h){return {x.h>=h.l?0:S-divup(S*x.h,h.l),x.l>=h.h?0:S-S*x.l/h.h};}

using Box7=array<R,7>;
inline R span(R x,R y){return {min(x.l,y.l),max(x.h,y.h)};}
struct Result{R v,dx,df;};
struct Check{
  R t,h[5];
  Result run(int k,int m,R v){
    R theta=K(1)-v;
    if(k+abs(m)>=10)return {K(0)-sqgap(v,K(1)),theta,K(0)};
    R a=h[k-4];
    if(k==8){
       R val={gain(v.l,a.l,false)-gain(v.l,S,true),gain(v.h,a.h,true)-gain(v.h,S,false)};
       R sl={min(S-v.h,a.h?v.l*(S-a.h)/a.h:S),min(S-v.l,a.l?divup(v.h*(S-a.l),a.l):S)};
       return {val,sl,K(0)};
    }
    if(v.l>=a.h){
       auto A=run(k+1,m+1,v);
       if(k==7)A.df=K(0);
       return A;
    }
    auto u=update(v,a,t);
    auto A=run(k+1,m+1,u.r),B=run(k+1,1-m,u.s);
    bool cross=v.h>a.l;
    R x=small(v,a); // clipped active input
    a.l=max(a.l,v.l);
    R va=sq(a),vx=sq(x),delta=A.v-B.v;
    R y=t*vx,w=K(1)-y,r=va-vx;r.l=max<I>(0,r.l);
    R z=t*r/w;z.h=min(S,z.h);
    R D=K(4)-y*z;
    R val=r*w/(K(2)*D)+mixR(u.p,A.v,B.v),dx{},df{};
    if(k==4||k==7){
      R ha=K(4)*a*w/sq(D),p=x*(K(2)-t*(va+vx))/(K(4)*va),f=(K(1)-t*vx)/(K(2)*a);
      ha.l=max<I>(ha.l,0);p.l=max<I>(p.l,0);
      df=ha-p*delta+f*(u.r*A.dx+u.s*B.dx);
      if(cross)df=span(df,K(0));
      if(k==4)df=df-mixR(u.p,A.df,B.df);
    }else df=mixR(u.p,A.df,B.df);
    if(k!=4){
       R p=(K(2)+t*(va-K(3)*vx))/(K(4)*a);
       R wp=u.r*(K(2)+t*(sq(a+x)-K(2)*va))/(K(4)*a);
       R wm=u.s*(K(2)+t*(sq(a-x)-K(2)*va))/(K(4)*a);
       p.l=max<I>(0,p.l);wp.l=max<I>(0,wp.l);wm.l=max<I>(0,wm.l);
       R F=K(4)+z*(K(4)-z*(K(1)+y));
       dx=p*delta+wp*A.dx-wm*B.dx-x*w*F/sq(D);
       if(cross)dx=span(dx,A.dx);
    }
    return {val,dx,df};
  }
  bool test(Box7 b,int m,I H,I J){
    t=b[6];for(int i=0;i<5;i++)h[i]=b[i+1];
    if(m==4){
      I p=max<I>(S/2,b[0].l);
      H=divup((S-p)*J+S*H,p);
    }else if(m==-2)H=-J;
    else if(m==0)H=-H;
    return run(4,m,b[0]).df.l>H;
  }
};
I calls,limit,bound;int depth=0;
int weights[]={8,5,4,4,5,2,7};
void visit(Box7 b,int m,I H,I J,int dep=0){
 if(b[1].h+b[4].h<S+bound)return;
 b[1].l=max(b[1].l,S+bound-b[4].h);b[4].l=max(b[4].l,S+bound-b[1].h);
 depth=max(depth,dep);
 if(++calls>limit||dep>80){
    printf("[FAIL] interval guard m%d depth%d calls%lld",m,dep,(long long)calls);
    for(R x:b)printf(" %.5g..%.5g",double(x.l)/S,double(x.h)/S);puts("");exit(1);
 }
 if(Check{}.test(b,m,H,J))return;
 int id=-1;I best=0;
 for(int i=0;i<7;i++){
   I w=(b[i].h-b[i].l)*weights[i];
   if(w>best)best=w,id=i;
 }
 if(id<0||b[id].h-b[id].l<2)exit(2);
 I l=b[id].l,u=b[id].h,c=(l+u)/2;
 b[id].h=c;visit(b,m,H,J,dep+1);
 b[id].l=c;b[id].h=u;visit(b,m,H,J,dep+1);
}

void check(int chart,int mode,int B,int C,int H,int J,int lo,int hi,int dmin,int dmax){
  calls=0;depth=0;limit=25000000;bound=B*S/256;
  Box7 b{{{lo*S/256,hi*S/256},{bound,S},{C*S/256,S},{dmin*S/256,dmax*S/256},{bound,S},{0,S},{0,S}}};
  visit(b,mode,H*S/4096,J*S/4096);
  printf("[PASS] chart%d m%d H%d J%d boxes%lld depth%d\n",chart,mode,H,J,(long long)calls,depth);fflush(stdout);
}
int main(int argc,char**argv){
  for(int i=0;i<3;i++){
    if(argc==2&&i!=atoi(argv[1]))continue;
    int b=i==0?240:i==1?248:252,c=i==0?240:i==1?160:96;
    int H=i==0?40:48,J=i==0?590:i==1?640:600;
    check(i,0,b,c,H,J,0,192,c,256);check(i,2,b,c,H,J,0,224,c,256);
    check(i,-2,b,c,H,J,0,i==2?64:128,c,256);check(i,4,b,c,H,J,0,i==2?64:240,c,256);
    if(i==2){
       check(i,-2,b,c,H,740,0,128,c,192);
       check(i,4,b,c,H,740,64,240,c,192);
       check(i,-2,b,c,H,820,0,128,192,256);
       check(i,4,b,c,H,820,64,240,192,256);
    }
  }
}
