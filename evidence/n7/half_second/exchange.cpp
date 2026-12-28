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
R branchH(R r,R p,R h,R dp,R d,R c,R h3,R t,int initial,int sign){
 const int cs=-1;
 R C=1;
 int ag=initial,live=sign;
 R u=bias(r,h3,t,sign);
 R k=bias(u,C,t,cs);
 if(k.l>=S/2)return 0;
 k.h=min(k.h,S/2);
 R f=prob(r,h3,t,sign);
 R alpha=signedval(h*kv(r,h3,t,sign),sign);
 R P0=p*f, derivative=dp*f+signedval(p*h*pv(r,h3,t),sign);
 R W=(C+signedval(u,cs))*D(signedval(u,cs),C,t);
 R B=P0*W;
 R A=P0*signedval(alpha,-cs)*(2+t*(sq(C)-3*sq(u)))-derivative*W;
 R s=signedval(alpha,-cs)*cut(kv(u,C,t,cs),0,S);
 R result=0;
 // c copies
 if(k.h>=c.l && (!ag||live>0)){
    R w=lower(k,c.l);
    result=last(w,s,A,B,cap(c,w),d,t,ag);
 }
 if(k.l>=c.h)return result;
 bool herd=k.h>=c.l;
 k.h=min(c.h,k.h);c.l=max(c.l,k.l);
 R gap=plus(c-k);
 R cost=gap/(2*c)*(A*gap/2-B*s);
 for(int j:{1,-1}){
    if(ag && live!=j)continue;
    R x=bias(k,c,t,j),pr=prob(k,c,t,j);
    R v=signedval(s*kv(k,c,t,j),j);
    R a=A*pr+signedval(B*s*pv(k,c,t),j);
    cost=cost+last(x,v,a,B*pr,c,d,t,ag);
 }
 return herd?big(cost,result):cost;
}

bool testH(Box p){
 R w=p[0],y=p[1],d=p[2],t=p[3],H=p[4],b=p[5],s=t*sq(H);
 R L=rational(5,16),T=t*sq(y);
 R target=((12-4*s+sq(s))*(1-T*sq(w))/32-L)*y+L*d;
 R a=0;
 for(int i:{1,-1}){
    R r=y*bias(w,1,T,i),P0=prob(w,1,T,i);
    R h=kb(w,1,T,i),dp=pb(w,1,T,i)/y;
    if(i==1)r.h=min(r.h,3*S/8);
    for(int j:{1,-1}) a=a+branchH(r,P0,h,dp,d,b,H,t,i==1,j);
 }
 return target.l>a.h;
}
constexpr I limit=6000000;
constexpr I small=S/8;
void rec(Box p,int dep=0){
 auto&[w,y,d,t,H,b]=p;
 I lo=max<I>(small,2*w.l*y.l/S);
 b.h=min(b.h,y.h+d.h-lo);
 b.l=max(b.l,S/2-up(H.h,4)-up(min(y.h,d.h),8));
 y.l=max(y.l,lo+b.l-d.h);
 d.l=max(d.l,max(lo,lo+b.l-y.h));
 w.h=min(w.h,up(S*d.h,2*y.l));
 for(auto a:p)if(a.l>a.h)return;
 if(++nodes>limit||dep>=64){
   printf("[FAIL] visits%lld depth%d",nodes,dep);for(auto a:p)printf(" %.6f:%.6f",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(testH(p)){++leaves;deep=max<I>(deep,dep);return;}
 int wt[]={2,5,6,1,3,6};int j=0;I span=0;
 for(int i=0;i<6;i++)if(wt[i]*(p[i].h-p[i].l)>span){span=wt[i]*(p[i].h-p[i].l);j=i;}
 I mid=(p[j].h+p[j].l)/2;
 check(mid>p[j].l);Box r=p;
 p[j].h=mid;r[j].l=mid;
 rec(p,dep+1);rec(r,dep+1);
}
int main(){
 for(int j=9;j<=15;j++){
   nodes=leaves=deep=0;
   R H(max(8*S/13,j*S/16),(j+1)*S/16);
   rec({R(0,S/2),R(small,S/2),R(small,S/2),R(0,S),H,R(3*S/16,S/2)});
   printf("[PASS] exchange slab%d visits%lld leaves%lld depth%lld\n",j,nodes,leaves,deep);
   fflush(stdout);
 }
}
