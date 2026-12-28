#include "../six_positions/bounds.cpp"
using CopyBox=std::array<R,5>;
// Enclose all necessary copying constraints after eliminating w.
bool red(CopyBox&b){
 auto [x,y,c,d,t]=b;
 b[3].h=min(d.h,min(c.h,x.h));
 b[0].l=max(d.l,x.l);b[0].h=min(x.h,y.h);b[1].l=max(y.l,x.l);
 if(b[0].l>b[0].h||b[3].l>b[3].h)return false;
 R u=plusK(half(b[0]),b[1],t),q=plusK(u,1,t),s=km(u,1,t);
 b[2].l=max(c.l,max(s.l,d.l));b[2].h=min(c.h,q.h);
 if(b[2].l>b[2].h)return false;
 b[3].l=max(d.l,km(s,b[2],t).l);
 return b[3].l<=b[3].h;
}

R low(R u,R v){return R(min(u.l,v.l),min(u.h,v.h));}
R high(R u,R v){return R(max(u.l,v.l),max(u.h,v.h));}
I m0(I t,I h){
 I a=mulup(t,mulup(h,h));
 return 3*S/4-up(a,4)+mul(a,a)/16;
}
// Insertion lower bound, as in six_thirdw/gains.md.
I I0(R x,R y,R t,R H){
 I A=min(min(x.h,y.h),H.h),q=max(min(x.h,y.h),H.h),b=max(x.h,y.h);
 I v=mul(H.l,H.l)-mulup(S-m0(t.h,q),mulup(A,A));
 v=max(v,mul(m0(t.h,q),mul(H.l,H.l)));
 return mul(m0(t.h,b),v)/16;
}
I lo(R p,I u,I v){I a=u>=v?p.l:p.h;return down(a*u+(S-a)*v,S);}
I hi(R p,I u,I v){I a=u>=v?p.h:p.l;return up(a*u+(S-a)*v,S);}

// Lower expected gain of the final voter after insertion of h.
I plusd(R h,R x,R y,R t,R d){
 R a=low(h,x),b=low(high(h,x),y),z=high(y,h),v=half(a),P=prob(v,b,t);
 I f[2];
 for(int i=0;i<2;i++){
    R u=i?km(v,b,t):plusK(v,b,t),Q=prob(u,z,t);
    I e[2];
    for(int j=0;j<2;j++){
       R m=j?km(u,z,t):plusK(u,z,t);
       e[j]=lo(prob(m,1,t),(i||j)?g(d.l,plusK(m,1,t).h):0,g(d.l,km(m,1,t).h));
    }
    f[i]=lo(Q,e[0],e[1]);
 }
 return lo(P,f[0],f[1]);
}
bool bonus(R x,R y,R c,R d,R t){
 R v=half(x),P=prob(v,y,t);
 I f[2],cd[]={c.h,d.h};
 for(int i=0;i<2;i++){
    R u=i?km(v,y,t):plusK(v,y,t);
    f[i]=hi(prob(u,1,t),i?future(plusK(u,1,t).l,t.l,cd,2):0,future(km(u,1,t).l,t.l,cd,2));
 }
 I need=hi(P,f[0],f[1]);
 I insert=I0(x,y,t,c);
 if(insert>need||insert+plusd(c,x,y,t,d)>need)return true;
 return I0(x,y,t,d)+plusd(d,x,y,t,c)>need;
}
bool compare(CopyBox b){
 auto [x,y,c,d,t]=b;
 if(bonus(x,y,c,d,t))return true;
 // With ability zero appended, the shared score bounds stop after five votes.
 I arr[]={y.h,S,c.h,d.h};
 I old=up(x.h,4)+future(x.h/2,t.l,arr,4);
 A f{x,y,c,1,d,0};
 for(int i=0;i<2;i++)for(int j=i+1;j<3;j++){
    if(f[i].l>f[j].l)std::swap(f[i].l,f[j].l);
    if(f[i].h>f[j].h)std::swap(f[i].h,f[j].h);
 }
 return lower(f,t,4)>old||lower(f,t)>old||
 lower({d,f[1],f[2],1,f[0],0},t)>old||lower({d,f[0],f[2],1,f[1],0},t)>old;
}
I visits_copy=0, maxdepth=0;
void visit(CopyBox b,int dep=0){
 if(!red(b))return;
 if(++visits_copy>300000000||dep>65){
   printf("[FAIL] copy depth%d nodes%lld",dep,(long long)visits_copy);
   for(auto v:b)printf(" %.7g",double(v.l)/S);puts("");exit(1);
 }
 maxdepth=max<I>(maxdepth,dep);
 if(compare(b))return;
 int W[]={4,5,6,3,1},k=0;
 for(int i=1;i<5;i++)if(W[i]*(b[i].h-b[i].l)>W[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
 CopyBox r=b;r[k].l=b[k].h=mid;
 visit(b,dep+1);visit(r,dep+1);
}
int main(){
 R u(0,S);
 visit({u,R(2*S/3,S),R(S/8,7*S/8),u,u});
 printf("[PASS] copy visits%lld depth%lld\n",(long long)visits_copy,(long long)maxdepth);
}
