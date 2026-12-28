#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main linked_main
#include "../low_b_below/tied.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif
bool compare(R b,R t,int depth){
 const I base=3*S/16;
 I minr=(rational(1,4)/(1-rational(21,8)*t)).l;
 if(b.h<=minr)return true;

 // The secondary tie satisfies R>=max(1-r,1/(2-3t)).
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
   R q=1,q1=1,gap=rational(1,256),dr=0;
   I minR=max((rational(1,2)/(1-rational(3,2)*t)).l,S-hi);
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
 I n=0,a=0,d=0,m=0;
 for(int i=25;i<69;i++){
  nodes=leaves=cells=deep=0;
  prove2(R(i*S/100,up((i+1)*S,100)),R(0,S/4));
  n+=nodes;a+=leaves;d=max(d,deep);m+=cells;
 }
 printf("[PASS] sorting visits %lld leaves %lld depth %lld cells %lld\n",n,a,d,m);
}
