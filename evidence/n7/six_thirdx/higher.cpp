#define ABOVE_FIRST
#include "verify.cpp"

// Additional region with d <= x <= c. The first-last comparison is disabled.
void cover(Box b,int dep=0){
 b[0].l=max(b[0].l,b[4].l);b[0].h=min(b[0].h,min(b[1].h,b[3].h));
 if(b[0].l>b[0].h)return;
 b[4].h=min(b[0].h,b[4].h);
 for(int i:{1,3})b[i].l=max(b[0].l,b[i].l);
 if(++nodes>300000000||dep>80){printf("[FAIL] %lld d%d\n",nodes,dep);exit(1);}
 deep=max(deep,I(dep));
 if(fast(b)||exchange(b))return;
 int W[]={3,3,5,3,1,2},k=0;
 for(int i=1;i<6;i++)if((b[i].h-b[i].l)*W[i]>(b[k].h-b[k].l)*W[k])k=i;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l);Box a=b;a[k].h=b[k].l=m;
 cover(a,dep+1);cover(b,dep+1);
}
int main(int argc,char**argv){
 R u(0,S);
 int first=argc>1?atoi(argv[1]):0,last=argc>1?first:3;
 check(first>=0&&last<=3);
 for(int l=first;l<=last;l++){
  nodes=deep=0;
  cover({R(l*S/4,(l+1)*S/4),R(2*S/3,S),R(S/2,S),u,u,u});
  printf("[PASS] tail-c %d nodes %lld max %lld\n",l,nodes,deep);fflush(stdout);
 }
}
