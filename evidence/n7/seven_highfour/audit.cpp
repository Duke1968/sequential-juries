// Included by audit.py after instrumenting Adj and importing both production filters.
int main(){
 int side,s;I radius;
 while(scanf("%d%d%lld",&side,&s,&radius)==3){
   Cube b;
   for(R &q:b){I x;check(scanf("%lld",&x)==1);q=R(max<I>(x-radius,0),min<I>(x+radius+1,S));}
   b[0].l=max<I>(S/4,b[0].l);
   if(side==0){
     b[1].l=max<I>(b[1].l,9*S/16);b[1].h=min<I>(b[1].h,up(5*S,6));
     b[2].l=max<I>(b[2].l,5*S/6);
     check(!prepare(b,s));
   }else{
     b[1].l=max<I>(b[1].l,5*S/6);b[2].l=max<I>(b[2].l,5*S/8);
     check(!emptyHigh(b,s));
   }
   printf("%lld %d",Adj{}.audit(b),int(fast2(b)));
   for(R x:b)printf(" %lld %lld",x.l,x.h);
   puts("");
 }
}
