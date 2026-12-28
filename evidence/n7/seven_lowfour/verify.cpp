#define ADJACENT_CHECKS
#include "../seven_adjacent/verify.cpp"
#include <ctime>
namespace bounds{
struct New{
 R t;
 I mix(R p,I U,I D,bool high){
    I a=(U>=D)==high?p.h:p.l;
    return high?up(a*U+(S-a)*D,S):down(a*U+(S-a)*D,S);
 }
 I incumbent(R x,R z,R w,R c,R d,R e){
    R V=half(x),U=plusK(V,1,t),R1=km(V,1,t);
    I seq[]={w.h,c.h,d.h,e.h};
    I A=future(km(U,z,t).l,t.l,seq,4);
    I B=future(km(R1,z,t).l,t.l,seq,4);
    I C=future(plusK(R1,z,t).l,t.l,seq,4);
    return mix(prob(V,1,t),mulup(S-prob(U,z,t).l,A),mix(prob(R1,z,t),C,B,true),true);
 }
 I stopped(R v,int k,int m,R*seq,bool upper){
    if(k>6||k+abs(m)>=8)return 0;
    R h=seq[k];
    if(v.l>=h.h)return stopped(v,k+1,m+1,seq,upper);
    I G=upper?gainup(h.h,v.l):g(h.l,v.h);
    if(k==6)return G;
    R p=prob(v,h,t);
    I A=stopped(plusK(v,h,t),k+1,m+1,seq,upper),B=stopped(km(v,h,t),k+1,1-m,seq,upper);
    return G+mix(p,A,B,upper);
 }
 I oldcap(R x,R z,R w,R c,R d,R e){
    R V=half(x),U=plusK(V,1,t),U1=km(V,1,t);
    R seq[]={0,0,0,w,c,R(d.h,d.h),R(e.h,e.h)};
    if(c.l>=d.h)seq[4]=R(c.h,c.h);
    I A=stopped(km(U,z,t),3,-1,seq,true);
    I B=stopped(km(U1,z,t),3,1,seq,true);
    I C=stopped(plusK(U1,z,t),3,1,seq,true);
    return mix(prob(V,1,t),mulup(S-prob(U,z,t).l,A),mix(prob(U1,z,t),C,B,true),true);
 }
 I newer(R v,int k,int m,R*seq){
    if(k>=4)return stopped(v,k,m,seq,false);
    R h=seq[k];
    I U=m==3?0:newer(plusK(v,h,t),k+1,m+1,seq);
    I D=newer(km(v,h,t),k+1,1-m,seq);
    return mix(prob(v,h,t),U,D,false);
 }
 I m0(R a){
    I u=mulup(t.h,mulup(a.h,a.h));
    return 3*S/4-up(u,4)+mul(u,u)/16;
 }
 bool test(B b){
    auto [x,z,w,c,d,e,T]=b;t=T;
    auto lt=[](R p,R q){return R(min(p.l,q.l),min(p.h,q.h));};
    auto gt=[](R p,R q){return R(max(p.l,q.l),max(p.h,q.h));};
    R H=gt(gt(w,c),d),J=gt(e,gt(lt(w,gt(c,d)),lt(c,d))),L;
    // L third largest of w,c,d,e
    L=gt(gt(lt(w,lt(c,d)),lt(e,c)),lt(e,w));
    R r=lt(x,z),s=gt(x,z),a=lt(r,H),q=gt(r,H),h=gt(s,H),u=lt(q,s);
    I X=up(mulup(x.h,x.h),4);
    I slope=S-mul(t.l,mul(x.l,x.l)/4)/2;
    I M=X+up(mulup(S-X,slope),4);
    I debt=max(up(M*S,z.l)+up(mulup(S+z.l,slope),4),up(M*S,z.h)+up(mulup(S+z.h,slope),4));
    I B0=mul(S-z.h,max<I>(0,S-debt))/4;
    I I1=S,I2=S;
    if(H.l<=s.h){
        I increase=mul(H.l,H.l)-mulup(S-m0(q),mulup(a.h,a.h));
        increase=max(increase,mul(m0(q),mul(H.l,H.l)));
        I1=mul(m0(s),increase)/16;
    }
    if(H.h>=s.l){
        I Y=up(4*mulup(s.h,s.h)+3*mulup(r.h,r.h),16);
        I2=mul(max<I>(0,mul(H.l,H.l)-Y),S-mulup(t.h,Y))/16;
    }
    I base=B0+min(I1,I2);
    I old=incumbent(x,z,w,c,d,e);
    #ifndef LOWFOUR_CHECK
    if(base>old)return true;
#endif
    R O=lt(lt(w,c),e);
    R seq[]={a,u,h,1,R(J.l,J.l),R(L.l,L.l),R(O.l,O.l)};
    I n=base+newer(half(a),1,1,seq);
    #ifdef LOWFOUR_CHECK
    printf("%lld %lld %lld %lld\n",base,old,oldcap(x,z,w,c,d,e),n-base);
    return true;
#else
    if(n>old)return true;
    old=min(old,oldcap(x,z,w,c,d,e));
    return n>old;
#endif
 }
};
}
bool newmethod(Cube b){
    bounds::B r;for(int i=0;i<7;i++)r[i]=bounds::R(4*b[i].l,4*b[i].h);
    return bounds::New{}.test(r);
}
#ifdef LOWFOUR_CHECK
int main(){
    Cube b;
    int j;
    while(scanf("%d",&j)==1){
        for(R& u:b)if(scanf("%lld %lld",&u.l,&u.h)!=2)return 1;
        if(reduce2(b,j))puts("skip");else newmethod(b);
    }
}
#else
I calls=0,old1=0,depth1=0;
bool upperAux=false;
int weights[]={6,8,6,6,3,1,2};
bool method(Cube b){
    if(newmethod(b)){old1++;return true;}
    if((upperAux||b[3].h>=3*S/4||b[4].h>=3*S/4||b[6].h>=S/4||b[0].h-b[0].l<S/1024)&&fast2(b))return true;
    
    return false;
}
void visit1(Cube b,int seq,int dep=0){
    if(reduce2(b,seq))return;
    if(++calls>350000000||dep>75){
        printf("[FAIL] exhausted %lld d%d time %.3g at",calls,dep,double(clock())/CLOCKS_PER_SEC);for(auto h:b)printf(" %.4f..%.4f",double(h.l)/S,double(h.h)/S);puts("");exit(1);
    }
    depth1=max(depth1,I(dep));
    if(method(b))return;
    int k=0;
    for(int j=1;j<7;j++)if(weights[j]*(b[j].h-b[j].l)>weights[k]*(b[k].h-b[k].l))k=j;
    I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l);
    Cube a=b;a[k].h=b[k].l=mid;
    visit1(a,seq,dep+1);visit1(b,seq,dep+1);
}
int main(){
 R unit(0,S);
 for(int j=0;j<2;j++)for(int seq=0;seq<3;seq++){
  upperAux=(j==1 && seq!=0);
  calls=old1=depth1=0;
  visit1({R(S/4,S),R(5*S/6,S),R(j*S/4,(j+1)*S/4),unit,unit,unit,unit},seq);
  printf("[PASS] %d,%d visits %lld direct %lld depth %lld cpu %.3g\n",seq,j,calls,old1,depth1,double(clock())/CLOCKS_PER_SEC);fflush(stdout);
 }
}
#endif
