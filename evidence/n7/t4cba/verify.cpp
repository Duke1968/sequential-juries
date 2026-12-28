// Use the same fixed swap as for the bca suffix, now testing cba.
#define T4BCA_PROBE
#include "../t4bca/swap.cpp"

namespace descending {
void visit(Cube box,int depth=0){
 auto &[x,y,w,b,c,a,t]=box;
 b.l=max(b.l,a.l);
 x.l=max(x.l,b.l);
 c.l=max(c.l,x.l);
 y.h=min(y.h,w.h);
 w.l=max(w.l,y.l);
 x.h=min(x.h,c.h);
 b.h=min(b.h,x.h);
 a.h=min(a.h,b.h);
 for(auto v:box)if(v.l>v.h)return;
 if(++visits>50000000||depth>=63){
    printf("[FAIL] cba visits %lld depth %d\n",visits,depth);
    std::exit(1);
 }
 if(compare(box,true)){
   ++accepted;
   maxdepth=max<I>(maxdepth,depth);
   return;
 }
 const int wt[]={2,4,6,8,7,1,4};
 int j=0;
 for(int i=1;i<7;i++)
   if(wt[i]*(box[i].h-box[i].l)>wt[j]*(box[j].h-box[j].l))j=i;
 I mid=(box[j].l+box[j].h)/2;
 check(mid>box[j].l);
 Cube half=box;
 half[j].h=box[j].l=mid;
 visit(half,depth+1);
 visit(box,depth+1);
}
}
int main(int argc,char**argv){
 int first=26,last=31;
 if(argc==2){
    char* end;
    long z=std::strtol(argv[1],&end,10);
    if(*end||z<first||z>last)return 2;
    first=last=int(z);
 }else if(argc!=1)return 2;
 for(int j=first;j<=last;j++){
   visits=maxdepth=accepted=0;
   R x(0,S/2),w(j*S/32,(j+1)*S/32),y(2*S/3,w.h),t(0,S);
   descending::visit({x,y,w,x,x,x,t});
   printf("[PASS] cba slab %d visits %lld leaves %lld depth %lld\n",j,visits,accepted,maxdepth);
   std::fflush(stdout);
 }
}
