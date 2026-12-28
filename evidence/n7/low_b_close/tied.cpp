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

bool compare(R b,R t,int depth){
 const I base=3*S/8;
 I minr=(rational(45,100)/(1-rational(83,100)*t)).l;
 if(b.h<=minr)return true;
 I minR=(rational(60,100)+rational(28,100)*t).l;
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
   R q=(67-45*t)/R(100),q1=(43-28*t)/R(100);
   R gap=big(rational(20,1000),(52-180*t)/R(1000));
   R dr=(78-160*t)/R(1000);
   if(100*b.l>=80*S){
      q=(62-50*t)/R(100);q1=(40-30*t)/R(100);
      gap=big(rational(25,1000),(71-180*t)/R(1000));
   }
   if(100*b.l>=83*S&&100*hi<=79*S){
      q=(60-50*t)/R(100);q1=(39-30*t)/R(100);
      gap=big(gap,(77-180*t)/R(1000));
      dr=(89-170*t)/R(1000);
   }
   if(100*b.l>=83*S&&100*hi<=76*S){
      q=(59-50*t)/R(100);q1=(39-30*t)/R(100);
      gap=big(gap,(81-180*t)/R(1000));
      dr=(92-170*t)/R(1000);
   }
   if(hi<base+gap.l)continue;
   int h=(hi-gap.l-base)/step,j=min<I>(n,(max(minR,lo+dr.l)-base)/step);
   if(H[h]*S+q.h*T[i]+q1.h*U[j]<=0){
     if(depth>=24)std::printf("[FAIL] depth %d B%.5f t%.5f r%.5f h%.5f R%.5f\n",depth,double(b.h)/S,double(t.h)/S,double(lo)/S,double(hi-gap.l)/S,double(max(minR,lo+dr.l))/S);
     return false;
   }
 }
 return true;
}
void prove2(R b,R t,int depth=0){
 ++nodes;
 if(compare(b,t,depth)){++leaves;deep=max<I>(deep,depth);return;}
 if(nodes>300000||depth>=24){std::puts("[FAIL] tied bounds");std::exit(1);}
 if(3*(b.h-b.l)>t.h-t.l){
   I m=(b.l+b.h)/2;prove2(R(b.l,m),t,depth+1);prove2(R(m,b.h),t,depth+1);
 }else{I m=(t.l+t.h)/2;prove2(b,R(t.l,m),depth+1);prove2(b,R(m,t.h),depth+1);}
}
int main(){
 I x[]={45,80,83,85};
 for(int i:{2,1,0}){
    prove2(R(down(x[i]*S,100),up(x[i+1]*S,100)),R(0,up(64*S,169)));
    std::printf("[PASS] low-b-close tied lower B %lld/100 cumulative %lld boxes, depth %lld, %lld cells\n",x[i],leaves,deep,cells);
 }
}

