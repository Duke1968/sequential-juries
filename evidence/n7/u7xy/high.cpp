#define U7XY_PROBE
#include "verify.cpp"
namespace ex {
bool highTrim(Arr &p){
 auto &[x,y,z,t,c,d,e]=p;
 for(int rep=0;rep<2;++rep){
    auto sort=[](R &x,R &y){x.h=min(x.h,y.h);y.l=max(y.l,x.l);};
    sort(p[5-bca],p[4+bca]);sort(p[order[0]],p[order[1]]);sort(p[order[1]],p[order[2]]);
    p[order[2]].l=max(p[order[2]].l,8*S/13);
    for(auto a:p)if(a.l>a.h)return false;
 }
 z.l=max(z.l,km(half(x),y,t).l);
 return z.l<=z.h;
}
void highVisit(Arr p,int dep=0){
 if(!highTrim(p))return;
 auto [x,y,z,t,c,d,e]=p;
 if(++n>50000000||dep>=75){
   printf("[FAIL] n%lld dep%d",n,dep);
   for(auto a:p)printf(" %.5f:%.5f",double(a.l)/S,double(a.h)/S);puts("");exit(1);
 }
 maxdep=max(maxdep,I(dep));
 A a{x,y,z,1,c,d};e=p[5-bca];
 Ind rot{2,int((mode&2)!=0),int((mode&2)==0),3,4+bca,5-bca};
 Ind sorted{order[0],order[1],order[2],3,5-bca,2};
 if(uw::direct(a,place(a,sorted),e,t)||uw::direct(a,place(a,rot),e,t)){++dirs;return;}
 dim=-1;
 if(dep>6&&z.l>=S/1024){
    if(centeredTest(a,t,sorted)||centeredTest(a,t,rot)){++centered;return;}
 }
 int k=dim;
 if(k<0){
   const int wt[]={6,7,6,2,5,5,1};
   k=0;for(int j=1;j<7;j++)if(wt[j]*(p[j].h-p[j].l)>wt[k]*(p[k].h-p[k].l))k=j;
 }
 I mid=(p[k].l+p[k].h)/2;check(mid>p[k].l);
 Arr b=p;p[k].h=b[k].l=mid;
 highVisit(p,dep+1);highVisit(b,dep+1);
}
void upperPanel(int m){
 init(m);
 R lo(0,S/2),hi(S/2,S),u(0,S);
 Arr p{hi,hi,lo,u,hi,hi,0};
 n=dirs=centered=maxdep=0;
 highVisit(p);
 printf("[PASS] mode%d visits %lld centered %lld direct %lld depth %lld\n",m,n,centered,dirs,maxdep);fflush(stdout);
}
}
#ifndef U7XY_HIGH_PROBE
int main(int argc,char**argv){
 if(argc==1){for(int m=0;m<12;m++)ex::upperPanel(m);return 0;}
 for(int i=1;i<argc;i++){
   char *end;
   long v=strtol(argv[i],&end,10);
   if(end==argv[i]||*end||v<0||v>11)return 2;
   ex::upperPanel(v);
 }
}
#endif
