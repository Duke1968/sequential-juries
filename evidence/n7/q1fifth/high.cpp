#define Q2SIXHIGH_PROBE
#include "../q2sixhigh/verify.cpp"
namespace fifth{
void visit(B b,int d=0){
 auto &[x,y,w,a,c,e,t]=b;
 if(15*e.l>=7*a.h+8*c.h)return;
 e.h=min(e.h,up(7*a.h+8*c.h,15));
 c.l=max(c.l,(15*e.l-7*a.h)/8);
 a.l=max(a.l,(15*e.l-8*c.h)/7);
 if(e.l>e.h||c.l>c.h||!mix2::trim(b))return;
 if(++mix2::nodes>14000000||d>60){
  printf("[FAIL] guard %lld d%d",mix2::nodes,d);for(auto q:b)printf(" %.5f..%.5f",q.l/double(S),q.h/double(S));puts("");exit(1);
 }
 mix2::depth=max<I>(mix2::depth,d);
 if(mix2::tests(b))return;
 int wt[]={5,6,7,4,5,2,3},k=0;
 for(int i=1;i<7;i++)if(wt[i]*(b[i].h-b[i].l)>wt[k]*(b[k].h-b[k].l))k=i;
 if(mix2::dim>=0)k=mix2::dim;
 I m=(b[k].l+b[k].h)/2;check(m>b[k].l&&m<b[k].h);
 B p=b;p[k].h=b[k].l=m;
 visit(p,d+1);visit(b,d+1);
}
void panel(int i){
 check(i>=8&&i<16);
 mix2::nodes=mix2::depth=0;
 R h(S/2,S);
 visit({R(i*S/16,(i+1)*S/16),h,R(7*S/8,S),R(S/16,S/2),h,h,R(0,S)});
 printf("[PASS] %d visits %lld depth %lld\n",i,mix2::nodes,mix2::depth);fflush(stdout);
}
}
int main(int argc,char**argv){
 if(argc==1)for(int i=8;i<16;i++)fifth::panel(i);
 else for(int j=1;j<argc;j++)fifth::panel(atoi(argv[j]));
}
