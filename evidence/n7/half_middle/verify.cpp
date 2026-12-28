#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main old_main
#include "../low_b_below/tied.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif


// Each row proves bounds on masses and posterior separations.
// All tabulated constants have denominator 1000.
// Apply where beta >= low/1000 and r <= rmax/1000.
struct Param{
 int low,rmax,q,qt,Q,Qt,g,gt,d,dt;
};
Param params[]={
 {400,801,750,800,750,800,12,0,12,0},
 {640,801,720,940,720,1200,70,280,90,365},
 {740,801,800,0,800,0,77,295,0,0},
 {740,560,645,1300,645,1300,0,0,0,0},
 {740,650,683,1200,683,1200,0,0,0,0},
 {770,570,640,1300,640,1300,0,0,0,0},
 {770,650,675,1185,675,1185,0,0,0,0},
};
using Box=std::array<R,4>;
bool evaluate(Box B,Param p,int dep){
 R x=B[0], y=B[1], z=B[2], T=B[3];
 if(y.h<x.l)return true;
 x=upper(x,y.h);y=lower(y,x.l);
 R v=bias(x/2,y,T,1), m=bias(x/2,y,T,-1);
 R u=bias(v,z,T,1), s=bias(m,z,T,1), d=bias(m,z,T,-1);
 R h=bias(u,1,T,-1),r=bias(s,1,T,-1),rr=bias(d,1,T,-1);
 if(r.l>=x.h)return true;
 I cl=max(x.l,(r/rational(p.rmax,1000)).l),ch=min(y.h,(x/rational(p.low,1000)).h);
 if(ch<cl)return true;
 R c(cl,ch),t=T*sq(c);
 R P0=prob(x/2,y,T,1)*prob(v,z,T,1)*prob(u,1,T,-1);
 R Q0=prob(x/2,y,T,-1)*prob(m,z,T,1)*prob(s,1,T,-1);
 R Q1=prob(x/2,y,T,-1)*prob(m,z,T,-1)*prob(d,1,T,-1);
 R q=Q0/P0,q1=Q1/P0;
 auto target=[&](int f,int g){
   R a=f-3*g*t;
   R w=a.h<=0?left(c):(a.l>=0?right(c):c);
   return w*(f-g*left(T)*sq(w))/1000;
 };
 bool ok=q.h<=((p.q-p.qt*t)/1000).l&&q1.h<=((p.Q-p.Qt*t)/1000).l
     &&(r-h).l>=target(p.g,p.gt).h&&(rr-r).l>=target(p.d,p.dt).h
     &&rr.l>=(c*(550+700*t)/1000).h;
 if(!ok&&dep>=60)
 printf("[FAIL] %.6f %.6f %.6f %.6f c %.6f %.6f t%.6f q%.6f %.6f g%.6f d%.6f rr%.6f r%.6f\n",double(x.l)/S,double(y.l)/S,double(z.l)/S,double(T.l)/S,double(cl)/S,double(ch)/S,double(t.h)/S,double(q.h)/S,double(q1.h)/S,double((r-h).l)/ch,double((rr-r).l)/ch,double(rr.l)/ch,double(r.l)/ch);
 return ok;
}
void visit(Box B, Param p,int dep=0){
 ++nodes;
 if(evaluate(B,p,dep)){++leaves;deep=max<I>(deep,dep);return;}
 if(dep>=60||nodes>9000000){printf("[FAIL] opening %lld\n",nodes); std::exit(1);}
 I wt[]={6,6,3,1};int j=0;
 for(int k=1;k<4;k++)if((B[k].h-B[k].l)*wt[k]>(B[j].h-B[j].l)*wt[j])j=k;
 I m=(B[j].l+B[j].h)/2;
 Box C=B; B[j].h=C[j].l=m;
 visit(B,p,dep+1);visit(C,p,dep+1);
}
// Evaluate the worst compatible history bounds for each possible r cell.
bool compare(R b,R t,int depth){
 const I base=5*S/16;
 I minr=(rational(40,100)/(1-rational(7,4)*t)).l;
 if(b.h<=minr)return true;
 I minR=(rational(55,100)+rational(70,100)*t).l;
 I step=max<I>(S/100000,min<I>(S/16,min(b.h-b.l,(t.h-t.l)/2)));
 int n=1+(b.h-base)/step;
 std::vector<I> H(n),T(n),U(n+1);
 I floor=S;
 for(int i=0;i<n;i++){
   R w(base+step*i,min(b.h,base+step*(i+1)));
   R B(max(w.l,b.l),b.h);
   floor=min(floor,advantage(B,t,w,false));
   H[i]=floor;
   T[i]=w.h<minr?0:min<I>(0,advantage(B,t,w,true));
   ++cells;
 }
 for(int i=n-1;i>=0;i--)U[i]=min(T[i],U[i+1]);
 for(int i=0;i<n;i++){
   I lo=max(base+i*step,minr),hi=min(b.h,base+(i+1)*step);
   if(hi<lo)continue;
   R q=1,q1=1,gap=0,dr=0;
   for(Param p:params){
     if(b.l<down(p.low*S,1000)||hi>down(p.rmax*S,1000))continue;
     q=cap(q,(p.q-p.qt*t)/1000);q1=cap(q1,(p.Q-p.Qt*t)/1000);
     gap=big(gap,(p.g-p.gt*t)/1000);dr=big(dr,(p.d-p.dt*t)/1000);
   }
   check(gap.l>0 && dr.l>0);
   if(hi<base+gap.l)continue;
   int h=(hi-gap.l-base)/step,j=min<I>(n,(max(minR,lo+dr.l)-base)/step);
   if(H[h]*S+q.h*T[i]+q1.h*U[j]<=0){
     if(depth>=21)std::printf("[FAIL] depth %d B%.5f t%.5f r%.5f h%.5f R%.5f\n",depth,double(b.h)/S,double(t.h)/S,double(lo)/S,double(hi-gap.l)/S,double(max(minR,lo+dr.l))/S);
     return false;
   }
 }
 return true;
}
void prove2(R b,R t,int depth=0){
 ++nodes;
 if(compare(b,t,depth)){++leaves;deep=max<I>(deep,depth);return;}
 if(nodes>300000||depth>=21){std::puts("[FAIL] tied bounds");std::exit(1);}
 if(3*(b.h-b.l)>t.h-t.l){
   I m=(b.l+b.h)/2;prove2(R(b.l,m),t,depth+1);prove2(R(m,b.h),t,depth+1);
 }else{I m=(t.l+t.h)/2;prove2(b,R(t.l,m),depth+1);prove2(b,R(m,t.h),depth+1);}
}
int main(){
 R x(down(S,5),S/2);
 for(Param p:params)visit({x,x,R(down(8*S,13),S),R(0,S)},p);
 printf("[PASS] half middle opening %lld boxes, depth %lld\n",leaves,deep);
 nodes=leaves=deep=0;
 const int beta[]={40,64,70,74,75,79,80};
 for(int i=0;i<6;i++)prove2(R(down(beta[i]*S,100),up(beta[i+1]*S,100)),R(0,S/4));
 printf("[PASS] half middle conditional %lld boxes, depth %lld, %lld cells\n",leaves,deep,cells);
}
