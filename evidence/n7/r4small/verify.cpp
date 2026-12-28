#define N7_DEEP_TEST
#include "../seven_deep/verify.cpp"
// p=0: short second. p=1,2: small x,d. p=3,4: small y with small d or x.
namespace decline {
I calls,depth;
bool compare(B b,bool shortOnly){
 auto [x,y,z,c,d,e,t]=b;
 R seq[]={y,z,1,R(c.h,c.h),R(d.h,d.h),R(e.h,e.h)};
 I u[]={y.h,z.h,S,c.h,d.h,e.h};
 I val=up(x.h,4)+future(x.h/2,t.l,u,6);
 R h(max(c.l,z.l),max(c.h,z.h)),w(min(c.l,z.l),min(c.h,z.h));
 A first={y,w,h,1,R(max(x.l,d.l),max(x.h,d.h)),R(min(x.l,d.l),min(x.h,d.h))};
 I lo=lower(first,t,4);
 if(lo>val)return true;
 if(shortOnly)return lo>val-loss(half(x),1,0,seq,t);
 R m(max(y.l,d.l),max(y.h,d.h)),n(min(y.l,d.l),min(y.h,d.h));
 A l={x,w,h,1,m,n},r={d,w,h,1,R(max(x.l,y.l),max(x.h,y.h)),R(min(x.l,y.l),min(x.h,y.h))};
 if(lower(l,t,4)>val||lower(r,t,4)>val)return true;
 val-=loss(half(x),1,0,seq,t);
 return lo>val||lower(l,t)>val||lower(r,t)>val||lower(first,t)>val;
}
void rec(B b,int sec,bool shortOnly,int dep=0){
 auto &[x,y,z,c,d,e,t]=b;
 x.h=min(x.h,y.h*2); y.l=max(y.l,x.l/2);

 e=d;
 if(sec==0){z.l=max(z.l,c.l);c.h=min(c.h,z.h);}
 else{z.h=min(z.h,c.h);c.l=max(c.l,z.l);}
 for(R v:b)if(v.l>v.h)return;
 if(++calls>16000000||dep>=60){
   printf("[FAIL] visits%lld depth%d",calls,dep);for(auto v:b)printf(" %.5f:%.5f",double(v.l)/S,double(v.h)/S);puts("");exit(1);
 }
 if(compare(b,shortOnly)){depth=max<I>(depth,dep);return;}
 int wt[]={4,5,6,6,shortOnly?0:4,0,1};int k=0;I span=0;
 for(int i=0;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>span){span=wt[i]*(b[i].h-b[i].l);k=i;}
 I mid=(b[k].h+b[k].l)/2;
 check(mid>b[k].l);B r=b;
 b[k].h=mid;r[k].l=mid;
 rec(b,sec,shortOnly,dep+1);rec(r,sec,shortOnly,dep+1);
}
}
int main(){
 for(int p=0;p<5;p++)for(int sec=0;sec<=1;sec++){
   I a=9*S/64,b=3*S/16;
   I H=p<2?S:13*S/16;
   R x(0,p==0||p==3?S/2:p==1?a:b);
   R y(p==0?0:a,p==0?a:p>=3?b:S/2);
   R d(0,p==0||p==4?S/2:p==1?a:b);
   R high(S/2,H);
   decline::calls=decline::depth=0;
   decline::rec({x,y,high,high,d,d,R(0,S)},sec,p==1||p==2);
   printf("[PASS] p%d s%d visits%lld depth%lld\n",p,sec,decline::calls,decline::depth);
   fflush(stdout);
 }
}
