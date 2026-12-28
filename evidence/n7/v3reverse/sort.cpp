#define V3LATE_PROBE
#include "../v3late/verify.cpp"
namespace vs {
// Same tables and stopping rules, with a different opening domain.
struct Near:Panel{
 bool go(A p,int d=0){
 auto&[x,y,z,c,b,t]=p;
 y.l=max(y.l,z.l);z.h=min(z.h,y.h);
 I bound=B.l>=7*S/8?S/8:S/16;
 y.h=min(y.h,z.h+bound);z.l=max(z.l,y.l-bound);
 c.h=min(c.h,(pt(S/2)/b).h);
 t.l=max(t.l,(V/(c*c)).l);t.h=min(t.h,(V/(c*c)).h);
 if(max({y.h,z.h,c.h})*13<8*S)return true;
 for(R v:p)if(v.l>v.h)return true;
 if(n++>=lim){printf("[FAIL] cap %lld panels %lld cells %lld\n",n,pan,cells);exit(1);}
 Paths q{x,y,z,c,t};q.init();
 if(q.r.l>=b.h||pass(q)){ok++;dep=max(dep,d);return true;}
 if(d>42||visits++>cap)return false;
 I w=0;int k=0,weights[]={3,4,5,6,0,2};
 for(int i=0;i<6;i++){I v=weights[i]*(p[i].h-p[i].l);if(v>w)w=v,k=i;}
 I f=p[k].h,m=(p[k].l+f)/2;p[k].h=m;if(!go(p,d+1))return false;p[k]={m,f};return go(p,d+1);
 }
};
void nearSolve(R B,R V,int d=0){
 if((B*B*V).l>S/4)return;
 Near p;p.B=B;p.V=V;p.grid(7+d);pan++;
 if(p.go({R(S/4,S/2),R(S/2,S),R(S/2,S),R(S/2,S),B,R(0,S)}))return;
 if(d>=4){
  printf("[FAIL] %lld %lld %lld %d B %.6f V %.6f\n",n,pan,cells,d,double(B.l)/S,double(V.l)/S);exit(1);}
 I m=(B.l+B.h)/2,k=(V.l+V.h)/2;
 for(R b:{R(B.l,m),R(m,B.h)})for(R v:{R(V.l,k),R(k,V.h)})nearSolve(b,v,d+1);
}
}
int main(int argc,char**argv){
 using namespace vs;
 check(argc<=2);
 int l=argc>1?atoi(argv[1]):2,h=argc>1?l:15;
 check(l>=2&&h<=15);
 I np=0,cnt=0,tables=0;
 for(int j=l;j<=h;j++){
  n=ok=pan=cells=0;
  for(int i=0;i<16;i++)nearSolve(R(j*S/16,(j+1)*S/16),R(i*S/16,(i+1)*S/16));
  np+=n;cnt+=cells;tables+=pan;
 }
 printf("[PASS] v3reverse sorting %d..%d histories %lld panels %lld cells %lld depth %d\n",l,h,np,tables,cnt,dep);
}
