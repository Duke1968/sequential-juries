#include "../six_positions/bounds.cpp"
using B=std::array<R,6>;
// Lower bound for the derivative at squared input zero.
I m0(I t,I h){
 I a=mulup(t,mulup(h,h));
 return 3*S/4-up(a,4)+mul(a,a)/16;
}
// Gain through four votes of the inserted prefix over the old first three.
I minscore(R x,R z,R t,R H){
 I X=mulup(x.h,x.h),M=S/4+up(3*X,16);
 I a=x.l>z.h?down((x.l-z.h)*S,S-z.h):0;
 I cost=up((S-a)*up(S+max(x.h,z.h),4)+a*13*S/32,S);
 I D=mul(S-z.h,max<I>(0,S-cost-up(M*S,z.l)))/4;
 I A=min(x.h,H.h),q=min(max(x.h,H.h),z.h),b=max(x.h,z.h);
 I v=mul(H.l,H.l)-mulup(S-m0(t.h,q),mulup(A,A));
 v=max(v,mul(m0(t.h,q),mul(H.l,H.l)));
 return D+mul(m0(t.h,b),v)/16;
}
// Unstopped tail, all four third-round outcomes. Maximize over all suffix orders.
I prev(R x,R z,R t,R H,R J,R L){
 R one{S,S},v=half(x),u=plusK(v,one,t),a=km(v,one,t);
 R P=prob(v,one,t),Q=prob(u,z,t),R0=prob(a,z,t);
 I y=km(u,z,t).l,b=km(a,z,t).l,c=plusK(u,z,t).l,d=plusK(a,z,t).l;
 if(y>=H.h&&b>=H.h&&c>=H.h&&d>=H.h)return 0;
 I ma=mulup(P.h,S-Q.l),mb=mulup(S-P.l,S-R0.l),best=0;
 I seq[]={L.h,J.h,H.h};
 do{
  I U=future(y,t.l,seq,3),V=future(b,t.l,seq,3);
  I f=mulup(ma,U)+mulup(mb,V);
  if(c<H.h)f+=mulup(mulup(P.h,Q.h),future(c,t.l,seq,3));
  if(d<H.h)f+=mulup(mulup(S-P.l,R0.h),future(d,t.l,seq,3));
  best=max(best,f);
 }while(std::next_permutation(seq,seq+3));
 return best;
}
I lo(R p,I u,I v){I a=u>=v?p.l:p.h;return down(a*u+(S-a)*v,S);}
I last(R v,R t,R J,R L,int m){
 I s=g(J.l,v.h);
 if(L.l==0)return s;
 I a=m==2?0:g(L.l,plusK(v,J,t).h),b=m==-2?0:g(L.l,km(v,J,t).h);
 return s+lo(prob(v,J,t),a,b);
}
// Exact tally signs from ballot four. Count gains only on guaranteed live paths.
I tail(R x,R z,R t,R H,R J,R L){
 R r{min(x.l,H.l),min(x.h,H.h)},q{min(max(x.l,H.l),z.l),min(max(x.h,H.h),z.h)},b{max(x.l,z.l),max(x.h,z.h)},one{S,S};
 R v=half(r),p=prob(v,q,t);
 I f[2];
 for(int i=0;i<2;i++){
   R u=i?km(v,q,t):plusK(v,q,t),P=prob(u,b,t);
   I e[2];
   for(int j=0;j<2;j++){
     R V=j?km(u,b,t):plusK(u,b,t);
     I F=last(km(V,one,t),t,J,L,i?0:(j?2:-2));
     if(J.l>S/2||L.l>S/2){
       I G=(!i&&!j)?0:last(plusK(V,one,t),t,J,L,(i?2:0));
       e[j]=lo(prob(V,one,t),G,F);
     }else e[j]=mul(S-prob(V,one,t).h,F);
   }
   f[i]=lo(P,e[0],e[1]);
 }
 return lo(p,f[0],f[1]);
}
I direct=0;
bool ok(B b){
 auto [x,z,t,H,J,L]=b;
 I d=minscore(x,z,t,H),e=prev(x,z,t,H,J,L);
 if(d>e)return true;
 I f=tail(x,z,t,H,J,L);
 if(d+f>e)return true;
 // Fallback to canonical 345621 against the six unstopped permutations.
 if(t.l>=3*S/4&&J.l>S/2&&x.h-x.l<=S/16){
    R a=x;x=R(max(a.l,J.l),max(a.h,J.h));
    R k=J,u=L;
    J=R(min(max(a.l,L.l),k.l),min(max(a.h,L.h),k.h));L=R(min(a.l,L.l),min(a.h,L.h));
    R r{min(x.l,H.l),min(x.h,H.h)},q{min(max(x.l,H.l),z.l),min(max(x.h,H.h),z.h)},b{max(x.l,z.l),max(x.h,z.h)},one{S,S};
    I low=lower({r,q,b,one,J,L},t);
    I arr[]={S,z.h,u.h,k.h,H.h};
    do{
       I v=up(a.h,2);
       if(up(v,2)+future(v,t.l,arr,5)>=low)return false;
    }while(std::next_permutation(arr+2,arr+5));
    ++direct;
    return true;
 }
 return false;
}
void test(B b,int dep=0){
 for(int i=4;i<=5;i++){
    if(b[i].l>b[i-1].h)return;
    b[i].h=min(b[i].h,b[i-1].h);
 }
 for(int i=5;i>=4;i--)b[i-1].l=max(b[i].l,b[i-1].l);
 if(++nodes>200000000||dep>89){
   printf("[FAIL] unresolved at %lld depth %d",nodes,dep);for(R a:b)printf(" %.6g..%.6g",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 if(ok(b)){deep=max(deep,I(dep));return;}
 const int W[]={5,9,1,9,4,2};
 int k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;test(b,dep+1);
 b[k]=R(m,h);test(b,dep+1);
}
int main(){
 R u(0,S);
 for(int j=0;j<2;++j){
    nodes=deep=direct=0;
    R h(0,j?3*S/4:5*S/8);
    test({u,R(5*S/6,S),u,R(j?5*S/8:S/32,h.h),h,h});
    printf("[PASS] high chart %d, %lld nodes, depth %lld, %lld by direct comparison\n",j,nodes,deep,direct);
    fflush(stdout);
 }
}
