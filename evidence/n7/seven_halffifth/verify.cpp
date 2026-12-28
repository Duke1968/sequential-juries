#define SECANT
#include "../seven_latest/verify.cpp"

I H;
struct Low:Cmp{
 R Kplus(R v,R h){return big(v,bias(cap(v,h),h,t,1));}
 R Kminus(R v,R h){return v.l>=h.h?R(0):bias(cap(v,h),h,t,-1);}
 R confirm(R v,R h){return v.l>=h.h?R(1):prob(cap(v,h),h,t,1);}

 // Continuation after the strongest, from its input and the pre-vote margin.
 I afterM(R w,int m,R*seq,bool high){
   int k=high?5:4;
   I A=run(bias(w,1,t,1),k,m+1,seq,high);
   I B=run(bias(w,1,t,-1),k,1-m,seq,high);
   R p=prob(w,1,t,1);
   return high?mixhi(p,A,B):mixlo(p,A,B);
 }
 // The incumbent stops before the strongest on unanimous opening votes.
 I incumbent(R w,int m,R b,R*seq){
   I B=afterM(Kminus(w,b),1-m,seq,true);
   I A=m==3?0:afterM(Kplus(w,b),m+1,seq,true);
   return mixhi(confirm(w,b),A,B);
 }
 bool ok(Box a,int m){
   auto [u,z,b,c,d,T]=a;t=T;
   R g=cap(z,b),h=big(z,b);
   R old[]={0,0,c,d},now[]={0,big(g,c),cap(big(g,d),c),cap(g,d)};
   R r=Kplus(u,z),s=Kminus(u,z),p=confirm(u,z);
   I A=incumbent(r,1+m,b,old),B=incumbent(s,1-m,b,old);
   // Upper bound the score gained by retaining both z and b through the strongest.
   I loss=u.l>=z.h?0:up(3*g.h*g.h,32*S);
   if(z.l>=b.h){
     I X=up(max<I>(0,b.h*b.h-r.l*r.l),8*S);
     I Y=up(max<I>(0,b.h*b.h-s.l*s.l),8*S);
     loss=min(loss,mixhi(p,X,Y));
   }
   I stop=0;
   if(m==2){
     I E=gt(Kplus(r,b).h,S,false);
     stop=down(down(p.l*confirm(r,b).l,S)*E,S);
   }
   I D=stop-loss-mixhi(p,A,B);
   I P=max(S/2,u.l);
   I threshold=m?up(H*(S-P),P):-H;
   if(D>threshold)return true;
   I U=afterM(Kplus(u,h),m+1,now,false);
   I V=afterM(Kminus(u,h),1-m,now,false);
   return D+mixlo(confirm(u,h),U,V)>threshold;
 }
};
I calls,depmax;
void test(Box a,int m,int dep=0){
 if(a[4].l>a[3].h)return;
 a[4].h=min(a[4].h,a[3].h);a[3].l=max(a[4].l,a[3].l);
 depmax=max<I>(depmax,dep); if(++calls>2000000||dep>65){printf("[FAIL] m%d visits%lld dep%d\n",m,calls,dep);exit(1);}
 if(Low{}.ok(a,m))return;
 int W[]={3,3,2,6,3,1},k=0;
 for(int i=1;i<6;i++)if((a[i].h-a[i].l)*W[i]>(a[k].h-a[k].l)*W[k])k=i;
 I mid=(a[k].l+a[k].h)/2;check(mid>a[k].l&&mid<a[k].h);
 Box b=a;b[k].h=a[k].l=mid;
 test(b,m,dep+1);test(a,m,dep+1);
}

int main(){
 const I F=9*S/16;
 const R Z[]={{0,F},{F,3*S/4},{3*S/4,S},{3*S/4,S},{0,3*S/8}};
 const R B[]={{0,F},{0,F},{0,S/2},{S/2,F},{F,3*S/4}};
 const I T[]={S/32,63*S/2048,S/56,S/48,S/40};
 for(int j=0;j<5;j++)for(int m:{2,0}){
    calls=depmax=0;
    R u(0,S);H=T[j];
    test({R(0,m?3*S/4:S/2),Z[j],B[j],u,u,u},m);
    printf("[PASS] chart%d margin%d calls%lld depth%lld\n",j,m,calls,depmax);
    fflush(stdout);
 }
 return 0;
}
