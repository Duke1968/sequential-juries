#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main old_main
#include "../low_b_below/open.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

// Thresholds and affine coefficients in thousandths.
struct Params {
  int B,rmax,p,p1,q,q1,flat,gap,slope,dr;
};
Params cases[]={
 {0,850,670,450,430,280,20,52,180,78},
 {800,850,620,500,400,300,25,71,180,0},
 {830,790,600,500,390,300,0,77,180,89},
 {830,760,590,500,390,300,0,81,180,92}
};
int test(Box b,Params par){
 R x=b[0],y=b[1],C=b[2],t=b[3];
 R v=bias(x/2,y,t,1),m=bias(x/2,y,t,-1);
 R u=bias(v,1,t,1),s=bias(m,1,t,1),a=bias(m,1,t,-1);
 R r=bias(s,C,t,-1),h=bias(u,C,t,-1),R2=bias(a,C,t,-1);
 if(r.l>=x.h)return 0;
 R B=rational(par.B,1000),rmax=rational(par.rmax,1000);
 R cm=big(x,r/rmax),cmhi=par.B?cap(y,x/B):y;
 if(cm.l>cmhi.h)return 0;
 R lo=t*sq(left(cm)),hi=t*sq(right(cmhi));
 R d=prob(x/2,y,t,-1),den=(1-d)*prob(v,1,t,1)*prob(u,C,t,-1);
 R q=d*prob(m,1,t,1)*prob(s,C,t,-1);
 R q1=d*prob(m,1,t,-1)*prob(a,C,t,-1);
 if(q.h>(den*(par.p-par.p1*hi)/1000).l)return 1;
 if(q1.h>(den*(par.q-par.q1*hi)/1000).l)return 2;
 if(!par.B){
   if((R2-cmhi*(60+28*hi)/100).l<0)return 3;
   if((r*(100-83*hi)-45*cmhi).l<0)return 4;
 }
 R sr=sec(0-s,0-u,C,t)*sec(v,m,1,t)*sec(0-x/2,x/2,y,t);
 R G=big(r-h,x*sr);
 if(par.flat&&(1000*G).l<(par.flat*cmhi).h)return 5;
 auto ok=[&](R delta,int a,int rate){
   R target=(a-rate*lo)/1000;
   R cap0=(3*rate*lo).l>=a*S?left(cm):right(cmhi);
   return delta.l>=(cap0*right(target)).h;
 };
 if(!ok(G,par.gap,par.slope))return 6;
 R Rs=2*m*sec(0-m,m,1,t)*sec(0-s,0-a,C,t);
 if(par.dr&&!ok(big(R2-r,Rs),par.dr,par.B?170:160))return 7;
 return 0;
}
void rec(Box b,Params par,int depth=0){
 ++nodes;
 b[3].h=min(b[3].h,(1/sq(b[2])).h);
 b[0].h=min(b[0].h,b[1].h);
 b[1].l=max(b[1].l,b[0].l);
 for(auto p:b)if(p.l>p.h)return;
 int mode=test(b,par);
 if(!mode){++leaves;deep=max<I>(deep,depth);return;}
 if(nodes>5000000||depth>=75){
    std::printf("[FAIL] B%d r%d cond%d depth%d nodes%lld x%.6f y%.6f C%.6f t%.6f\n",par.B,par.rmax,mode,depth,nodes,double(b[0].l)/S,double(b[1].l)/S,double(b[2].l)/S,double(b[3].l)/S);
    std::exit(1);
 }
 int wt[]={5,4,4,8},j=0;
 for(int i=1;i<4;i++)if(wt[i]*(b[i].h-b[i].l)>wt[j]*(b[j].h-b[j].l))j=i;
 I mid=(b[j].h+b[j].l)/2;check(mid>b[j].l);
 Box right=b;b[j].h=right[j].l=mid;
 rec(b,par,depth+1);rec(right,par,depth+1);
}
int main(){
 for(auto par:cases){
   deep=nodes=leaves=0;
   rec({R(7*S/16,S),R(7*S/16,S),R(13*S/8,7*S/4),R(0,up(64*S,169))},par);
   std::printf("[PASS] B%d r%d %lld boxes depth %lld\n",par.B,par.rmax,leaves,deep);
 }
}

