#define main small_driver
#include "verify.cpp"
#undef main
int main(){
  long long raw[9]; long long w;
  while(scanf("%lld",&w)==1){
    R q[9];
    for(int i=0;i<9;i++){
      check(scanf("%lld",&raw[i])==1);
      q[i]=R(std::max<I>(0,raw[i]-w),std::min<I>(S,raw[i]+w+1));
    }
    R u=q[0],v=q[1],x=q[2],y=q[3],z=q[4],b=q[5],c=q[6],d=q[7],t=q[8];
    R seq[]={z,b,1,c,d};
    I a=value(u,seq,t)-loss(u,2,0,seq,t);
    I r=value(v,seq,t)-loss(v,1,1,seq,t);
    B s=sorted7({z,b,c,d,0,0,t}),B1=sorted7({x,y,z,b,c,d,t});
    I j=std::min<I>(S/2,B1[2].l);
    I target=lower5({s[3],s[4],s[5],1,s[2],0},t);
    I rank=lower({B1[3],B1[4],B1[5],1,R(j,j),0},t,5);
    printf("%lld %lld %lld %lld %d\n",a,r,target,rank,easy({z,b,c,d,t}));
  }
  return 0;
}
