#define ASCENDING_FRONT
#include "../six_front/verify.cpp"

struct Cmp{
 R t;
 I run(R v,int k,int m,R* seq,bool high){
    if(k==7||k+abs(m)>=8)return 0;
    R a=seq[k-3];I g=high?gt(v.l,a.h,true):gt(v.h,a.l,false);
    if(k==6)return g;
    if(v.l>=a.h)return run(v,k+1,m+1,seq,high);
    R u=cap(v,a),p=prob(u,a,t,1),r=big(v,bias(u,a,t,1)),s=bias(u,a,t,-1);
    I A=run(r,k+1,m+1,seq,high),B=run(s,k+1,1-m,seq,high);
    return g+(high?mixhi(p,A,B):mixlo(p,A,B));
 }
 I delta(int m,R v,R b,R c,R d){
    R old[4]={b,c,1,d},now[4]={1,c,big(b,d),cap(b,d)};
    return run(v,3,m,now,false)-run(v,3,m,old,true);
 }
 bool test(Box a,int mode,I H){
    auto [u,z,b,c,d,T]=a;t=T;
    if(mode==0)return delta(1,u,b,c,d)>-H;
    if(mode==1)return delta(3,u,b,c,d)>H;
    if(u.l>z.h)return true;
    R x=cap(u,z),r=bias(x,z,t,1),s=bias(x,z,t,-1),p=prob(x,z,t,1);
    I A=delta(3,r,b,c,d);
    I B=delta(-1,s,b,c,d);
    return mixlo(p,A,B)>H;
 }
};
#ifndef SECANT
I calls,maxdepth;
void visit(Box a,int mode,I H,int dep=0){
  if(++calls>350000000||dep>64){printf("[FAIL] unresolved mode%d depth%d",mode,dep);for(R x:a)printf(" %.8g..%.8g",double(x.l)/S,double(x.h)/S);puts("");exit(1);}
  maxdepth=max<I>(maxdepth,dep);
  if(Cmp{}.test(a,mode,H))return;
  int w[]={6,5,4,4,3,1},k=0;
  for(int i=1;i<6;i++)if((a[i].h-a[i].l)*w[i]>(a[k].h-a[k].l)*w[k])k=i;
  I mid=(a[k].h+a[k].l)/2;check(mid>a[k].l);
  Box b=a;b[k].h=a[k].l=mid;
  visit(b,mode,H,dep+1);visit(a,mode,H,dep+1);
}
int main(int argc,char**argv){
  R u(0,S),m(0,3*S/4);
  I L[]={0,S/4,S/2,5*S/8,3*S/4},T[]={4,8,10,10};
  int j0=argc>1?atoi(argv[1]):0;
  int stop=argc>1?j0+1:4;
  check(j0>=0&&j0<4);
  for(int j=j0;j<stop;j++){
    R b(L[j],L[j+1]);
    for(int k=0;k<3;k++){
     calls=maxdepth=0;
     visit({m,k==2?u:R(0),b,u,u,u},k,T[j]*S/1024);
     printf("[PASS] chart%d mode%d %lld visits depth%lld\n",j,k,calls,maxdepth);
     fflush(stdout);
    }
  }
}
#endif
