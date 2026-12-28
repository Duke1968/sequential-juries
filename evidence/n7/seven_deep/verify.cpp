// Normalized x,1,z,w,c,d,a. The last pair is sorted so d >= a.
// The coordinate tuple below is x,z,w,c,d,a,t with t=M^2.
#include "../six_positions/bounds.cpp"

#ifdef N7_DEEP_EXTENSION
constexpr I pad=S/16;
#else
constexpr I pad=0;
#endif
using B=std::array<R,7>;
bool contract7(B&b){
 auto [x,z,w,c,d,a,t]=b;
 I r=kplus(up(x.h,2),S,t.l,true),s=kminus(up(x.h,2),S,t.l,false);
 if(pad){
    s=max(s,kplus(x.l/2,S,t.h,false));
    r+=pad;
 }
 if(z.h<s||z.l>r||a.l>d.h)return false;
 b[1]=R(max(z.l,s),min(z.h,r));
 b[5].h=min(a.h,d.h);b[4].l=max(d.l,a.l);
 I cap=5*S/6;int k=-1;
 for(int i:{0,2,3,4})if(b[i].h>=cap){
    if(k>=0)return true;
    k=i;
 }
 if(k<0)return false;
 b[k].l=max(b[k].l,cap);return true;
}
// Lower bound on value lost by stopping before ballot seven.
I loss(R v,int r,int l,const R*seq,R t){
 int n=r+l;
 if(r==4||l==4){I tail[3];for(int i=0;i<7-n;i++)tail[i]=seq[i].l;return missing(v.h,t.h,tail,7-n);}
 if(n==6)return 0;
 R w=seq[0],P=prob(v,w,t);
 I x=loss(plusK(v,w,t),r+1,l,seq+1,t);
 if(P.l==S)return x;
 I y=loss(km(v,w,t),l+1,r,seq+1,t);
 I a=x<y?P.h:P.l;
 return down(a*x+(S-a)*y,S);
}
inline I old7(B b){
 auto [x,z,w,c,d,a,t]=b;
 // Maximize the final ability within its box and a<=d.
 a.l=min(d.l,a.h);
 R seq[]={1,z,w,c,d,a};
 I u[]={S,z.h,w.h,c.h,d.h,a.h};
 return up(x.h,4)+future(x.h/2,t.l,u,6)-loss(half(x),1,0,seq,t);
}
B sorted7(B b){
 b[6]=1;
 for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
  if(b[i].l>b[j].l)std::swap(b[i].l,b[j].l);
  if(b[i].h>b[j].h)std::swap(b[i].h,b[j].h);
 }
 return b;
}
// Through five only the unanimous path loses a gain.
I lower5(A a,R t){
 R v=half(a[0]);I pmax=S;
 for(int i=1;i<4;i++){
  pmax=mulup(pmax,prob(v,a[i],t).h);
  v=plusK(v,a[i],t);
 }
 return lower(a,t,5)-mulup(pmax,gainup(a[4].h,v.l));
}
I decisions[5]={};
bool ok7(B b){
 B c=sorted7(b);
 R t=b[6];
 A best={c[3],c[4],c[5],1,c[2],c[1]};
 I val=old7(b);
 if(lower5(best,t)>val){++decisions[0];return true;}
 if(lower5({c[3],c[4],1,c[5],c[2],c[1]},t)>val){++decisions[1];return true;}
 if(lower(best,t)>val){++decisions[2];return true;}
 if(lower({c[2],c[4],c[5],1,c[3],c[1]},t)>val){++decisions[3];return true;}
 return false;
}
I calls=0,md=0;
void run(B b,int dep=0){
 if(!contract7(b)){++decisions[4];return;}
 if(++calls>2400000000LL||dep>90){
    printf("[FAIL] n%lld d%lld",calls,md);for(auto u:b)printf(" %.5f:%.5f",double(u.l)/S,double(u.h)/S);puts("");exit(1);
 }
 md=max<I>(md,dep);
 if(ok7(b))return;
 int w[]={5,3,8,3,3,1,2},k=0;
 for(int i=1;i<7;i++)if(w[i]*(b[i].h-b[i].l)>w[k]*(b[k].h-b[k].l))k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);
 B c=b;c[k].h=b[k].l=m;run(c,dep+1);run(b,dep+1);
}
#ifndef N7_DEEP_TEST
int main(){
 R r(0,S);
 B root={r,R(pad?S/2:S/4,3*S/4+pad),r,r,r,r,r};
 run(root);
 printf("[PASS] n7 strongest second %s, %lld nodes, depth %lld\n",pad?"extension":"agreement copying",calls,md);
 printf("[PASS] leaves %lld + %lld + %lld + %lld strict, %lld discarded\n",decisions[0],decisions[1],decisions[2],decisions[3],decisions[4]);
}
#endif
