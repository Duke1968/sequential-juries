#define Q4Y_TEST
#include "../q4y/verify.cpp"
// Direct replacement when ++-- is live and the largest remaining voter can dissent.
namespace rescue{
using namespace lone;
using W=std::array<R,7>;
I tt(R q,R y,R z,R c,R d,R t,bool hi,R e=0){
 R seq[]={c,d,e};
 I high[]={c.h,d.h,seq[2].h},low[]={c.l,d.l};
 I after2[2];R p2=prob(q,y,t);
 for(int i=0;i<2;i++){
   R v=i?km(q,y,t):plusK(q,y,t);
   I after3[2];R p3=prob(v,z,t);
   for(int j=0;j<2;j++){
    if(j&&p3.l==S){after3[j]=0;continue;}
    R u=j?km(v,z,t):plusK(v,z,t);
    int f=i?2:j?1:3;
    I A=0,B=0;
    if(hi&&f!=3){
     R a=plusK(u,1,t);
     if(a.l<max(c.h,d.h))A=future(a.l,t.l,high,3)-loss(a,f+1,3-f,seq,t);
    }
    R b=km(u,1,t);
    if(hi)B=future(b.l,t.l,high,3)-loss(b,4-f,f,seq,t);
    else if(b.h<c.l) B=max<I>(0,missing(b.h,t.h,low,2)-correction(b,4-f,f,seq,t,true));
    after3[j]=mix(prob(u,1,t),A,B,hi);
   }
   after2[i]=mix(p3,after3[0],after3[1],hi);
 }
 return mix(p2,after2[0],after2[1],hi);
}
bool repair(W b,int sector){
 auto [x,y,z,w,l,t,a]=b;
 bool sw=sector<2;

 R C(max(z.l,l.l),max(z.h,l.h)),D(min(z.l,l.l),min(z.h,l.h));
 R q=half(x);
 I base=lead(x,y,z,w,t,sw);
 I upper=tt(q,y,z,a,w,t,true,l);
 if(base>4*upper)return true;
 R Y=sw?w:y,Z=sw?y:w;
 I lower=tt(q,Y,Z,C,D,t,false);
 if(base>4*(upper-lower))return true;
 if(!sw)return false;
 I old[]={y.h,z.h,S},fresh[]={Y.l,Z.l,S};
 I now=x.l/4+missing(q.l+(x.l%2),t.h,fresh,3);
 I prev=up(x.h,4)+future(x.h/2,t.l,old,3);
 return now+lower>prev+upper;
}
I visits,wins,depth;
void visit(W b,int sector,int dep=0){
 auto &[x,y,z,w,l,t,a]=b;
 R &H=sector<2?y:w,&h=sector<2?w:y;
 H.l=max(H.l,h.l);h.h=min(h.h,H.h);
 if(H.l>H.h||h.l>h.h)return;
 R v=plusK(half(x),y,t);
 z.l=max(z.l,v.l);
 if(z.l>z.h)return;
 R m=km(half(x),y,t),rs=km(plusK(m,z,t),1,t),D=km(v,z,t);
 R J=plusK(D,1,t);
 w.l=max(w.l,J.l);
 a.l=max(a.l,rs.l);a.h=min(a.h,l.h);l.l=max(l.l,a.l);
 for(auto u:b)if(u.l>u.h)return;
 if(++visits>65000000||dep>65){
    printf("[FAIL] sector%d nodes%lld depth%d",sector,visits,dep);
    for(auto a:b)printf(" %lld:%lld",a.l,a.h);puts("");exit(1);
 }
 if(repair(b,sector)){++wins;depth=max<I>(depth,dep);return;}
 int wt[]={3,5,6,5,3,2,3},k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 I mid=(b[k].l+b[k].h)/2;check(b[k].l<mid);
 W r=b;b[k].l=r[k].h=mid;
 visit(b,sector,dep+1); visit(r,sector,dep+1);
}

}
#ifndef T4Y_PROBE
int main(){
 using namespace rescue;
 R u(0,S/2),s(S/2,S),h(8*S/13,S),t(0,S),z(S/4,S/2);
 for(int j:{1,3}){
    visits=wins=depth=0;
    visit({u,j<2?h:s,z,j<2?s:h,z,t,z},j);
    printf("[PASS] strong second, sector %d visits %lld leaves %lld depth %lld\n",j,visits,wins,depth);
    fflush(stdout);
 }
}
#endif
