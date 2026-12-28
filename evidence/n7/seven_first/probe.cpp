#define OPENING_TESTS
#include "high.cpp"

int main(){
 for(I z:{2*S/5,17*S/20}){
    I x=19*S/20,w=23*S/25;
    Cube b{R(x,x+1),R(z,z+1),R(w,w+1),R(S/2-1,S/2),R(S-1,S),R(23*S/30-1,S),point(S/4)};
    bounds::B a;
    for(int i=0;i<7;i++)a[i]=bounds::R(4*b[i].l,4*b[i].h);
    check(!reduce(b,2)&&30*b[5].h>=23*S);
    check(!bounds::trim(a,2)&&30*a[5].h>=23*bounds::S);
 }
 for(;;){
    I n[7],radius;
    if(scanf("%lld",&radius)!=1)break;
    Cube b;
    for(int i=0;i<7;i++){
        check(scanf("%lld",&n[i])==1);
        b[i]={max<I>(0,n[i]-radius),min(S,n[i]+radius+1)};
    }
    b[0].l=max(b[0].l,S/2);
    b[5].h=min(b[5].h,b[4].h);
    b[4].l=max(b[4].l,b[5].l);
    I three=0,four=0;
    int swapped=0;
    if(b[1].l>=3*S/4){
       Weighted test;
       swapped=test.yes7(b);
       R x=b[0],t=b[6],m=point(S/2);
       R V=bias(m,x,t,1),U=bias(x/2,1,t,1),d=bias(m,x,t,-1),a=bias(x/2,1,t,-1);
       R P=prob(x/2,1,t,1),Q=prob(m,x,t,1);
       R DD=2*(24-t*(2*sq(x)+7*x+2))/((8-t*x*(2+x))*(8-t*(2*x+1)));
       R DV=2*(8-t*(2*sq(x)+x+2))/((8+t*(1-sq(1-x)))*(8+t*(2*x-1)));
       R old=test.d3(x,b[1]);three=old.l;
       if(b[2].l>=5*S/8)four=test.d4(b[1],U,V,a,d,P,Q,DV,DD,old).l;
    }
    printf("%d %d %lld %lld\n",int(direct(b)),swapped,three,four);
 }
}
