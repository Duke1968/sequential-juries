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

I offset=0;
struct Check{
 R t,c,e,s,r;
 I finish(R v,R a,R d,bool lead,bool hi){
   I g=hi?gain(v.l,a.h,true):gain(v.h,a.l,false);
   if(v.l>=a.h)return g+(lead?0:hi?gain(v.l,d.h,true):gain(v.h,d.l,false));
   auto h=update(v,a,t);
   R w=lead?h.s:h.r;
   I l=hi?gain(w.l,d.h,true):gain(w.h,d.l,false);
   I p=lead?(hi?S-h.p.l:S-h.p.h):(hi?h.p.h:h.p.l);
   return g+(hi?divup(p*l,S):p*l/S);
 }
 I extra(R v){
   auto q=update(v,{S,S},t);
   return divup((S-q.p.l)*gain(q.s.l,e.h,true),S);
 }
 I tie(R v){
   if(v.l>=c.h)return 0;
   auto a=update(v,c,t),u=update(v,{S,S},t);
   I f=S-3*t.l*v.l*v.l/(4*S*S);
   I loss=divup((c.h*c.h-v.l*v.l)*f,8*S*S)+avg(a.p,extra(a.r),extra(a.s),true);
   I good=avg(u.p,finish(u.r,s,r,true,false),finish(u.s,s,r,true,false),false);
   return good-loss;
 }
 I lead(R v){
   I first=gain(v.h,S,false)-gain(v.h,c.h,true);
   auto w=update(v,{S,S},t);
   I good=(S-w.p.h)*finish(w.s,s,r,false,false)/S;
   if(v.l>=c.h)return first+good;
   auto a=update(v,c,t);
   I loss=divup((S-a.p.l)*finish(a.s,{S,S},e,false,true),S);
   return max<I>(0,first+good-loss);
 }
 bool test(array<R,5>a,int m){
    auto [v,b,C,E,T]=a;
    if(m<0&&b.h<C.l+offset)return true;
    if(m<0){C.h=min(C.h,b.h-offset);b.l=max(b.l,C.l+offset);}
    c=C;e=E;t=T;s=big(c,e);r=small(c,e);
    if(m==0){
       I f=divup(c.h*(S+c.h),8*S)+divup(S,27);
       return lead(v)*(S*S-c.h*c.h)>f*(S*S+c.h*c.h);
    }
    if(v.l>=b.h)return m>0||v.l>=c.h;
    auto h=update(v,b,t);
    if((m>0?h.s.l:h.r.l)>=c.h)return true;
    I G=tie(m>0?h.s:h.r);
    if(G>=0)return true;
    I Q=lead(m>0?h.r:h.s);
    I p=m>0?h.p.l:S-h.p.h;
    return p*Q+(S-p)*G>0;
 }
};
I calls,limit;int depth=0;
int weights[]={6,5,7,4,1};
void visit(array<R,5>b,int m,int dep=0){
 depth=max(depth,dep);
 if(++calls>limit||dep>74){
    printf("[FAIL] interval guard m%d depth%d calls%lld",m,dep,(long long)calls);
    for(R x:b)printf(" %.5g..%.5g",double(x.l)/S,double(x.h)/S);puts("");exit(1);
 }
 if(Check{}.test(b,m))return;
 int id=-1;I best=0;
 for(int i=0;i<5;i++){
   I w=(b[i].h-b[i].l)*weights[i];
   if(w>best)best=w,id=i;
 }
 if(id<0||b[id].h-b[id].l<2)exit(2);
 I l=b[id].l,u=b[id].h,c=(l+u)/2;
 b[id].h=c;visit(b,m,dep+1);
 b[id].l=c;b[id].h=u;visit(b,m,dep+1);
}
int main(int argc,char**argv){
 int m=atoi(argv[1]);limit=atoll(argv[2]);I V=atoi(argv[3])*S/256,L=atoi(argv[4])*S/256,H=atoi(argv[5])*S/256,C=atoi(argv[6])*S/256;
 array<R,5>b{{{0,V},{L,H},{0,C},{0,S},{0,S}}};
 if(argc>7)offset=atoll(argv[7])*S/256;visit(b,m);
 printf("[PASS] m%d calls%lld depth%d\n",m,(long long)calls,depth);
}
