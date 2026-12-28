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
inline I mix(I p,I A,I B){return (p*A+(S-p)*B)/S;}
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
struct Eval{
 R t;R old[5],now[5];
 template<bool hi> I run(R v,int k,int m,R *a){
   if(k+abs(m)>=10)return 0;
   R h=a[k-4];I g=hi?gain(v.l,h.h,true):gain(v.h,h.l,false);
   if(k==8)return g;
   if(v.l>=h.h)return run<hi>(v,k+1,m+1,a);
   Step s=update(v,h,t);
   I A=run<hi>(s.r,k+1,m+1,a),B=run<hi>(s.s,k+1,1-m,a);
   return g+avg(s.p,A,B,hi);
 }
 I pay(R v,int k,int m){
   if(k+abs(m)>=10)return v.h;
   if(k==7){
      auto s=update(v,{S,S},t);
      I f=v.h+gain(v.h,S,true);
      I p=m==1?S-s.p.l:s.p.h;
      I w=m==1?s.s.l:s.r.l;
      return f+divup(p*gain(w,old[4].h,true),S);
   }
   R h=old[k-4];
   if(v.l>=h.h)return pay(v,k+1,m+1);
   Step s=update(v,h,t);
   I A=pay(s.r,k+1,m+1),B=pay(s.s,k+1,1-m);
   return avg(s.p,A,B,true);
 }
 I delta(R v,int m){
    auto s=update(v,{S,S},t);
    I A=run<false>(s.r,5,m+1,now),B=run<false>(s.s,5,1-m,now);
    return v.l+gain(v.l,S,false)+avg(s.p,A,B,false)-pay(v,4,m);
 }
 bool test(Box a,int m,I h){
   auto [v,z,b,c,d,e,T]=a;t=T;
   old[0]=b;old[1]=c;old[2]=d;old[3]={S,S};old[4]=e;
   now[0]={S,S};now[1]=c;now[2]=d;now[3]=big(b,e);now[4]=small(b,e);
   if((m==2&&v.l>=max(b.h,c.h))||(m==3&&v.l>=max(z.h,b.h)))return gain(v.h,S,false)>h;
   if(m!=3)return delta(v,m)>(m==0?-h:h);
   if(v.l>=z.h)return delta(v,4)>h;
   auto s=update(v,z,t);
   I A=delta(s.r,4),B=delta(s.s,-2);
   return ((A>B?s.p.l:s.p.h)*(A-B)+S*B)>S*h;
 }
};
I calls=0,limit;int depth=0;
int weights[]={10,8,8,6,4,4,1};
void visit(Box b,int m,I h,int dep=0){
 depth=max(depth,dep);
 if(++calls>limit||dep>72){
    printf("[FAIL] guard only m%d d%d calls%lld",m,dep,(long long)calls);
    for(R x:b)printf(" %.5g..%.5g",double(x.l)/S,double(x.h)/S);puts("");exit(1);
 }
 if(Eval{}.test(b,m,h))return;
 int id=-1;I best=0;
 for(int i=0;i<7;i++){
   I w=(b[i].h-b[i].l)*weights[i];
   if(w>best)best=w,id=i;
 }
 if(id<0)exit(2);
 I l=b[id].l,u=b[id].h,c=(l+u)/2;
 b[id].h=c;visit(b,m,h,dep+1);
 b[id].l=c;b[id].h=u;visit(b,m,h,dep+1);
}
int main(int argc,char**argv){
 int m=atoi(argv[1]);I B=atoi(argv[2])*S/256,h=atoi(argv[3])*S/4096;limit=atoll(argv[4]);
 Box b{{{0,m==3?7*B/8:m==2?7*B/8:7*B/8},{0,m==3?B:0},{0,B},{0,B},{0,B},{0,B},{0,S}}};
 b[0].h=3*S/4;
 if(m==3)b[1].h=3*S/4;
 if(argc>=7)b[2]={atoi(argv[5])*S/256,atoi(argv[6])*S/256};
 if(m==3 && argc==8 && atoi(argv[7])==80)b[1]={3*S/4,(4*S+4)/5};
 visit(b,m,h);
 printf("[PASS] m%d B%d h%d calls%lld depth%d\n",m,int(B*256/S),int(h*4096/S),(long long)calls,depth);
}
