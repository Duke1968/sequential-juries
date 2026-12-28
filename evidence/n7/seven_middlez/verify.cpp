#define ADJACENT_CHECKS
#include "../seven_adjacent/verify.cpp"
bool prepare(Cube&b,int seq){
 if(reduce2(b,seq))return true;
 if(b[0].l>=up(5*S,6)&&max({b[2].h,b[3].h,b[4].h})<=7*S/8)return true;
 return false;
}
int cut(Cube b){
 const int W[]={5,4,5,4,2,1,2};
 int k=0;for(int j=1;j<7;j++)if(W[j]*(b[j].h-b[j].l)>W[k]*(b[k].h-b[k].l))k=j;
 return k;
}
int method(Cube b){
 if(fast2(b))return 1;
 if(Adj{}.better(b))return 2;
 return 0;
}
Cube chartBox(int x,int c){
 I L[]={S/4,S/2,3*S/4,5*S/6,S};
 R u(0,S);
 return {R(L[x],L[x+1]),R(9*S/16,up(5*S,6)),R(5*S/6,S),R(c*S/4,(c+1)*S/4),u,u,u};
}
I visits=0,swapped=0,directWins=0,deepest=0;
void traverse(Cube b,int seq,int dep=0){
 if(prepare(b,seq))return;
 if(++visits>150000000||dep>68){
   printf("[FAIL] unresolved at %lld dep%d",visits,dep);
   for(R r:b)printf(" %lld..%lld",r.l,r.h);
   puts("");exit(1);
 }
 deepest=max<I>(deepest,dep);
 int result=method(b);
 if(result){if(result==1)++directWins;else ++swapped;return;}
 int k=cut(b);I mid=(b[k].l+b[k].h)/2;check(mid>b[k].l&&mid<b[k].h);
 Cube a=b;a[k].h=b[k].l=mid;
 traverse(a,seq,dep+1);traverse(b,seq,dep+1);
}
int main(int argc,char**argv){
 check(argc==1||argc==2);
 if(argc==2)check(atoi(argv[1])>=0&&atoi(argv[1])<48);
 for(int j=0;j<48;j++)if(argc==1||j==atoi(argv[1])){
   visits=swapped=directWins=deepest=0;
   traverse(chartBox(j/4%4,j%4),j/16);
   printf("[PASS] chart%d visits%lld exchange%lld direct%lld depth%lld\n",j,visits,swapped,directWins,deepest);
   fflush(stdout);
 }
 return 0;
}
