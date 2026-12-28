#define SECANT
#include "../seven_latest/verify.cpp"
using Cell=std::array<R,5>;
struct Compare:Cmp{
 // Additional incumbent gains after the strongest ballot, conditional on four votes.
 I after(R v,int m,R c,R d,bool high){
   R seq[]={0,0,c,d},p=prob(v,1,t,1);
   I U=run(bias(v,1,t,1),5,m+1,seq,high);
   I D=run(bias(v,1,t,-1),5,1-m,seq,high);
   return high?mixhi(p,U,D):mixlo(p,U,D);
 }
 bool ok(Cell a,int m,I bound){
   auto [v,b,c,d,T]=a;t=T;
   // Rival tail is the decreasing rearrangement of b,c,d with c>=d.
   R now[]={1,big(b,c),cap(big(b,d),c),cap(b,d)};
   if(m==3){
      R old[]={b,1,c,d};
      return run(v,3,m,now,false)-run(v,3,m,old,true)>bound;
   }
   R p=prob(v,b,t,1);
   I U=after(bias(v,b,t,1),1+m,c,d,true);
   I D=after(bias(v,b,t,-1),1-m,c,d,true);
   // Bound the old advantage through ballot five by the second moment.
   I loss=up(b.h*b.h-v.l*v.l,8*S);
   R q=prob(v,1,t,1);
   I A=run(bias(v,1,t,1),4,m+1,now,false);
   I B=run(bias(v,1,t,-1),4,1-m,now,false);
   return mixlo(q,A,B)-mixhi(p,U,D)-loss>bound;
 }
};
#ifndef FIFTH_CONDITIONAL
I visits,maxDep;
void test(Cell a,int m,I bound,int dep=0){
 if(a[0].l>a[1].h||a[3].l>a[2].h)return;
 a[0].h=min(a[0].h,a[1].h);a[1].l=max(a[1].l,a[0].l);
 a[3].h=min(a[3].h,a[2].h);a[2].l=max(a[2].l,a[3].l);
 if(++visits>3500000||dep>68){printf("[FAIL] unresolved m%d at %lld dep%d",m,visits,dep);for(auto h:a)printf(" %.5f..%.5f",double(h.l)/S,double(h.h)/S);puts("");exit(1);}
 maxDep=max<I>(maxDep,dep);
 if(Compare{}.ok(a,m,bound))return;
 int W[]={4,3,6,4,1},k=0;
 for(int i=1;i<5;++i)if((a[i].h-a[i].l)*W[i]>(a[k].h-a[k].l)*W[k])k=i;
 I mid=(a[k].l+a[k].h)/2;check(a[k].l<mid&&mid<a[k].h);
 Cell b=a;b[k].h=a[k].l=mid;
 test(b,m,bound,dep+1);test(a,m,bound,dep+1);
}
int main(){
 R u(0,S); I T=up(9*S,20),L[]={0,S/8,S/4,3*S/8,T},B[]={-36,-27,-18,-9};
 for(int m:{3,1,-1}){
   for(int j=0;j<(m==1?4:1);j++){
     visits=maxDep=0;
     test({R(L[j],m!=1?T:L[j+1]),R(0,T),u,u,u},m,m==3?7*S/64:B[j]*S/1000);
     printf("[PASS] m%d chart%d %lld nodes depth %lld\n",m,j,visits,maxDep);fflush(stdout);
   }
 }
 R h(0,S/2);
 for(int m:{3,1,-1}){
   visits=maxDep=0;
   test({h,h,u,u,u},m,m==3?S/12:-43*S/1000);
   printf("[PASS] widened m%d %lld nodes depth %lld\n",m,visits,maxDep);fflush(stdout);
 }
 // Additional charts for z >= 3/4 at the widened cutoff.
I C[]={S/8,3*S/16,S/4,5*S/16,3*S/8,7*S/16,S/2};
 I E[]={-320,-275,-225,-188,-125,-75};
 for(int j=0;j<8;j++){
   visits=maxDep=0;
   R v=j<6?R(C[j],C[j+1]):R(j==6?11*S/100:3*S/16,S/2);
   test({v,h,u,u,u},j<6?1:(j==6?-1:3),j<6?E[j]*S/10000:(j==6?-35*S/1000:110*S/1000));
   printf("[PASS] extra %d %lld nodes depth %lld\n",j,visits,maxDep);fflush(stdout);
 }
 return 0;
}
#endif
