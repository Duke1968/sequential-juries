#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main linked_main
#include "../low_b_below/tied.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

// Same scales as r4first. The suffix uses c as its unit, with B=b/c and T=t*c^2.
namespace frontier {
R ks(R p,R q,R b,R t){
 return (2-t*(b*b-b*(p+q)-p*q))/(D(p,b,t)*D(q,b,t));
}
using Box=std::array<R,5>;
I boxes=0,tries=0,maxdepth=0,bands=0;
constexpr I base=3*S/16;
struct Margins {
 R B,T;
 I n,w;
 std::vector<I>L,V;
 // Lower bounds divided by 1-B, aggregated over the suffix panel.
 // The leaves [n,2n) and their pairwise minima support range queries.
 void grid(I step) {
   w=step;n=1+(B.h-base)/w;
   L.assign(2*n,S);V.assign(2*n,0);
   for(I a=B.l;a<B.h;a+=step)for(I t=T.l;t<T.h;t+=3*step) {
     R b0(a,min(B.h,a+step)),theta(t,min(T.h,t+3*step));
     for(int i=0; i<n && base+i*w<=b0.h; i++) {
       R z(base+i*w,min(b0.h,base+(i+1)*w));
       R b(max(b0.l,z.l),b0.h);
       auto norm=[&](I v){return down(v*S,v>=0?S-b.l:S-b.h);};
       L[i+n]=min(L[i+n],norm(advantage(b,theta,z,false)));
       V[i+n]=min(V[i+n],norm(advantage(b,theta,z,true)));
       ++cells;
     }
   }
   for(int i=n-1;i>0;i--){
     L[i]=min(L[i*2],L[i*2+1]);
     V[i]=min(V[i*2],V[i*2+1]);
   }
 }
 I low(const std::vector<I>& table,I l,I h){
    if(&table==&V && l>=B.h)return 0;
    l=max(l,base);h=min(h,B.h);check(h>=l);
    I m=S;
    for(l=(l-base)/w+n,h=(h-base)/w+n+1;l<h;l/=2,h/=2){
       if(l%2)m=min(m,table[l++]);
       if(h%2)m=min(m,table[--h]);
    }
    return m;
 }
 // l,h bound r. Trailer input is at most r-dh, the other tie at least r+dR.
 bool valid(I l,I h,I dh,I dR,I h1,I h2,I R1,I R2,I q,I qp,int more){
    if(l>h||l+dR>R2||h<h1+dh||R1>R2)return true;
    I F=low(L,h1,min(h2,h-dh));

    I v=low(V,l,h);
    // Nonnegative ties suffice by strict two-ballot sorting at the trailer.
    if(v>=0&&(R1>=B.h||low(V,max(l+dR,R1),R2)>=0))return true;
    if(F*S+v*q>0&&(R1>=B.h||F*S+v*q+qp*low(V,max(l+dR,R1),R2)>0))return true;
    if(more==0||h-l<=w)return false;
    I m=(l+h)/2;
    return valid(l,m,dh,dR,h1,h2,R1,R2,q,qp,more-1)&&valid(m,h,dh,dR,h1,h2,R1,R2,q,qp,more-1);
 }
 I it=0;
 bool test(Box a,int dep=0){
    auto&[x,y,H,c,t]=a;
    y.h=min(y.h,H.h);H.l=max(H.l,y.l);
    x.h=min(x.h,c.h);c.l=max(c.l,x.l);
    if(x.l>x.h||c.l>c.h||y.h<y.l)return true;
    x.l=max(x.l,(B*c).l);c.h=min(c.h,(x/B).h);
    if(c.l>c.h)return true;
    t.l=max(t.l,(T/sq(c)).l);t.h=min(t.h,(T/sq(c)).h);
    for(R u:a)if(u.l>u.h)return true;
    R v=bias(x/2,y,t,1), m=bias(x/2,y,t,-1);
    R u=bias(v,H,t,1), s=bias(m,H,t,1), d=bias(m,H,t,-1);
    R r0=bias(s,1,t,-1);
    if(r0.l>=min(x.h,(B*c).h))return true;
    c.l=max(c.l,(r0/B).l);x.l=max(x.l,r0.l);
    if(c.h<c.l)return true;
    R h=bias(u,1,t,-1)/c,r=r0/c,g=bias(d,1,t,-1)/c;
    if(r.l>=B.h||h.l>=B.h)return true;
    R prob1=prob(x/2,y,t,1),ph=prob1*prob(v,H,t,1)*prob(u,1,t,-1);
    R pr=(1-prob1)*prob(m,H,t,1)*prob(s,1,t,-1);
    R pR=(1-prob1)*prob(m,H,t,-1)*prob(d,1,t,-1);
    I q=min(S,(pr/ph).h),qp=min(q,(pR/ph).h);
    I dh=max<I>(0,(big(x/c,B)*ks(x/2,0-x/2,y,t)*ks(v,m,H,t)*ks(0-u,0-s,1,t)).l);
    I dr=max<I>(0,(2*m/c*ks(m,0-m,H,t)*ks(0-s,0-d,1,t)).l);
    I L1=max(h.l,base),L2=min(h.h,B.h),R1=max(g.l,S-r.h);
    ++boxes;
    if(valid(max(r.l,L1+dh),min({r.h,B.h,g.h-dr}),dh,dr,L1,L2,R1,g.h,q,qp,4))return true;
    // Failure here triggers refinement of B,T. Only proof() can accept a panel.
    if(dep>=36||++it>50000)return false;
    int weight[]={5,5,7,4,2};int k=0;
    for(int i=1;i<5;i++)if(weight[i]*(a[i].h-a[i].l)>weight[k]*(a[k].h-a[k].l))k=i;
    I mid=(a[k].h+a[k].l)/2;
    check(mid>a[k].l);Box z=a;
    z[k].h=mid;a[k].l=mid;
    return test(z,dep+1)&&test(a,dep+1);
 }
};
bool suite(R B,R T,int mode,I w){
 Margins z{B,T};z.grid(w);
 R x(S/8,S/2),y(S/2,S),H(8*S/13,S),t(0,S);
 if(mode==1||mode==2){
    t.h=S/2;
    if(mode==1)y.h=up(S*4,5);else H.h=up(9*S,10);
 }else if(mode==3){t.h=S/4;H.h=3*S/4;}
 return z.test({x,y,H,x,t});
}
}
namespace frontier {
I deepest=0;
void proof(R b,R t,int m,int d=0){
    if(++tries>100000||cells>120000000||d>=7){
        printf("[FAIL] mode%d B %.6f:%.6f T %.6f:%.6f depths %d visits%lld cells%lld\n",m,double(b.l)/S,double(b.h)/S,double(t.l)/S,double(t.h)/S,d,boxes,cells);
        std::exit(1);
    }
    if(suite(b,t,m,S>>(9+d))){++bands; deepest=max(deepest,I(d));return;}
    I mid=(b.l+b.h)/2,cen=(t.l+t.h)/2;
    for(R v:{R(b.l,mid),R(mid,b.h)})for(R u:{R(t.l,cen),R(cen,t.h)})proof(v,u,m,d+1);
}
}
#ifndef SORT_PROBE
int main(int argc,char**argv){
 using namespace frontier;
 int first=69,last=87;
 if(argc==2){
    char* end;
    long v=std::strtol(argv[1],&end,10);
    if(*end||v<first||v>last)return 2;
    first=last=int(v);
 }else if(argc!=1)return 2;
 for(int b=first;b<=last;b++){
   int first=b<83?0:b<85?1:3,end=b<83?0:b<85?2:3;
   for(int m=first;m<=end;m++){
    cells=boxes=bands=tries=deepest=0;
    int last=m==0?8:m==3?2:4;
    for(int j=0;j<last;j++)
      proof(R(b*S/100,up((b+1)*S,100)),R(j*S/32,(j+1)*S/32),m);
    printf("[PASS] chart%d m%d cells%lld boxes%lld parts%lld depth%lld\n",b,m,cells,boxes,bands,deepest);fflush(stdout);
   }
 }
}
#endif
