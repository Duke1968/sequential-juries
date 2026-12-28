#include "../six_positions/bounds.cpp"
using B=std::array<R,6>;
I m0(I t,I h){
 I a=mulup(t,mulup(h,h));
 return 3*S/4-up(a,4)+mul(a,a)/16;
}
// The opening lower bound D+I from six_highz.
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
// Old tail upper bound after raising its smallest ability to top.
I prev(R x,R z,R t,R H,R J,R L,I top){
 R one{S,S},v=half(x),u=plusK(v,one,t),a=km(v,one,t);
 R P=prob(v,one,t),Q=prob(u,z,t),R0=prob(a,z,t);
 I y=km(u,z,t).l,b=km(a,z,t).l,c=plusK(u,z,t).l,d=plusK(a,z,t).l;
 if(y>=H.h&&b>=H.h&&c>=H.h&&d>=H.h)return 0;
 I ma=mulup(P.h,S-Q.l),mb=mulup(S-P.l,S-R0.l),best=0;
 I seq[]={top,L.h,J.h,H.h};
 do{
  I U=future(y,t.l,seq,4),V=future(b,t.l,seq,4);
  I f=mulup(ma,U)+mulup(mb,V);
  if(c<H.h)f+=mulup(mulup(P.h,Q.h),future(c,t.l,seq,4));
  if(d<H.h)f+=mulup(mulup(S-P.l,R0.h),future(d,t.l,seq,4));
  best=max(best,f);
 }while(std::next_permutation(seq,seq+4));
 return best;
}
I lo(R p,I u,I v){I a=u>=v?p.l:p.h;return down(a*u+(S-a)*v,S);}
// Ballot seven acts after a 3-3 split. The last ability is at least bottom.
I sixth(R v,R t,R L,I bottom,int m){
 if(abs(m)==3)return 0;
 I f=g(L.l,v.h);
 if(bottom<=0)return f;
 if(m==1)return f+mul(S-prob(v,L,t).h,g(bottom,km(v,L,t).h));
 return f+mul(prob(v,L,t).l,g(bottom,plusK(v,L,t).h));
}
I last(R v,R t,R J,R L,int m,I bottom){
 I s=g(J.l,v.h);
 if(L.l==0)return s;
 I a=sixth(plusK(v,J,t),t,L,bottom,m+1),b=sixth(km(v,J,t),t,L,bottom,1-m);
 return s+lo(prob(v,J,t),a,b);
}
I tail(R x,R z,R t,R H,R J,R L,I bottom){
 R r{min(x.l,H.l),min(x.h,H.h)},q{min(max(x.l,H.l),z.l),min(max(x.h,H.h),z.h)},b{max(x.l,z.l),max(x.h,z.h)},one{S,S};
 R v=half(r),p=prob(v,q,t);
 I f[2];
 for(int i=0;i<2;i++){
   R u=i?km(v,q,t):plusK(v,q,t),P=prob(u,b,t);
   I e[2];
   for(int j=0;j<2;j++){
     R V=j?km(u,b,t):plusK(u,b,t);
     I F=last(km(V,one,t),t,J,L,i?0:(j?2:-2),bottom);
     if(J.l>S/2||L.l>S/2){
       I G=(!i&&!j)?0:last(plusK(V,one,t),t,J,L,(i?2:0),bottom);
       e[j]=lo(prob(V,one,t),G,F);
     }else e[j]=mul(S-prob(V,one,t).h,F);
   }
   f[i]=lo(P,e[0],e[1]);
 }
 return lo(p,f[0],f[1]);
}
I bycase=0;
int chart;
bool ok(B b){
 auto [x,z,t,H,J,L]=b;
 I d=minscore(x,z,t,H),e=prev(x,z,t,H,J,L,L.h);
 if(d>e)return true;
 I f=tail(x,z,t,H,J,L,0);
 if(d+f>e)return true;
 if(!chart||L.l<7*S/32||x.l<S/4||x.h>5*S/8||H.l<5*S/16)return false;
 I k=mul(L.l,7*S/8);
 if(d+tail(x,z,t,H,J,L,k)<=e)return false;
 if(d+f<=prev(x,z,t,H,J,L,k))return false;
 ++bycase;
 return true;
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
 const int A0[]={5,9,1,9,4,2},A1[]={5,9,1,6,4,3};
 const int* W=chart?A1:A0;
 int k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I l=b[k].l,h=b[k].h,m=(l+h)/2;check(l<m&&m<h);
 b[k].h=m;test(b,dep+1);
 b[k]=R(m,h);test(b,dep+1);
}
int main(){
 R u(0,S);
 for(chart=0;chart<=1;++chart){
   nodes=deep=bycase=0;
   R h(0,chart?3*S/8:5*S/16);
   test({u,R(5*S/6,S),u,R(chart?5*S/16:S/32,h.h),h,h});
   printf("[PASS] seven chart %d, %lld nodes, depth %lld, %lld by splitting the last ability\n",chart,nodes,deep,bycase);
   fflush(stdout);
 }
}
