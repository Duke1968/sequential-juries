#define THIRD_DIRECT_PROBE
#include "../q4thirddirect/verify.cpp"
namespace trial {
using namespace third_direct;
bool trim(B &b){
 auto &[x,y,w,c,d,e,t]=b;
 if(max({y.h,w.h,d.h})<=2*S/3)return false;
 d.l=max(d.l,e.l);
 e.h=min(d.h,e.h);
 e.h=min(e.h,up(7*c.h+8*d.h,15));
 d.l=max(d.l,(15*e.l-7*c.h)/8);
 c.l=max(c.l,(15*e.l-8*d.h)/7);
 for(auto r:b)if(r.l>r.h)return false;
 return true;
}
I mu(R y,R t){
 I T=mulup(t.h,upp(y.h));
 return (12*S-4*T+dip(T))/16;
}
R pt(I x){return R(x,x);}
bool test(B b){
 auto [x,y,w,c,d,e,t]=b;
 R q=half(x),s(min(y.l,w.l),min(y.h,w.h)),h(max(y.l,w.l),max(y.h,w.h));
 I base=lead(q,y,w,s,h,t);
 if(y.l>=w.h)base=max(base,insert(q,y,w,t));
 R U=c,V=d;
 I old=tail(q,y,1,w,U,V,pt(e.h),t,true);
 if(base>old)return true;
 R D=d,C=e;
 R r(max(x.l,c.l),max(x.h,c.h)),l(min(x.l,c.l),min(x.h,c.h));
 I boost=mul(mul(mu(s,t),mu(h,t)),max<I>(0,dip(D.l)-upp(x.h)))/16;
 if(base+boost>old)return true;
 if(base+boost+tail(half(D),s,h,1,pt(C.l),pt(r.l),pt(l.l),t,false)>old)return true;
 if(base+tail(q,s,h,1,pt(D.l),pt(C.l),pt(c.l),t,false)>old)return true;
 if(tail(q,y,1,w,pt(D.l),pt(C.l),pt(c.l),t,false)>old)return true;
 R seq[]={y,1,w,U,V,pt(e.h)};
 I u[]={y.h,S,w.h,c.h,d.h,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 B a=sorted7(b);
 A best={a[3],a[4],a[5],1,a[2],a[1]};
 I low=lower(best,t,4);
 if(low>val)return true;
 val-=loss(half(x),1,0,seq,t);
 if(low>val||lower(best,t)>val)return true;
 return lower({a[2],a[4],a[5],1,a[3],a[1]},t)>val||lower({a[2],a[3],a[5],1,a[4],a[1]},t)>val||lower({a[3],a[4],1,a[5],a[2],a[1]},t)>val;
}
I cnt=0,highest=0;
void visitLow(B b,I d=0){
 if(!trim(b))return;
 if(++cnt>35000000||d>65){
  printf("[FAIL] q2last visits %lld depth %lld",cnt,d);
  for(auto u:b)printf(" %lld..%lld",u.l,u.h);
  puts("");std::exit(1);
 }
 highest=max(highest,d);
 if(d>=6&&test(b))return;
 const int wt[]={9,9,8,5,4,1,2};
 int k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;
 check(mid>b[k].l&&mid<b[k].h);
 B a=b;a[k].h=b[k].l=mid;
 visitLow(a,d+1);visitLow(b,d+1);
}
void panel(int j){
 cnt=highest=0;
 R hi(S/2,S),lo(0,S/2);
 visitLow(B{lo,hi,R(j*S/16,(j+1)*S/16),lo,hi,hi,R(0,S)});
 printf("[PASS] q2last %d visits %lld depth %lld\n",j,cnt,highest);
 fflush(stdout);
}
}
#ifndef Q2LAST_PROBE
int main(int argc,char**argv){
 check(argc<=2);
 int j=argc==2?std::atoi(argv[1]):13;
 check(8<=j&&j<=13);
 for(int i=j;i>=(argc==2?j:8);--i)trial::panel(i);
}
#endif
